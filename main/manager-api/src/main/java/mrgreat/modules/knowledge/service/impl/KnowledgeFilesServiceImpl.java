package mrgreat.modules.knowledge.service.impl;

import java.util.ArrayList;
import java.util.Collection;
import java.util.Date;
import java.util.HashMap;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.stream.Collectors;

import org.apache.commons.lang3.StringUtils;
import org.springframework.beans.BeanUtils;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.context.annotation.Lazy;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Propagation;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.multipart.MultipartFile;

import com.baomidou.mybatisplus.core.conditions.query.QueryWrapper;
import com.baomidou.mybatisplus.core.conditions.update.UpdateWrapper;
import com.baomidou.mybatisplus.extension.plugins.pagination.Page;
import com.fasterxml.jackson.core.type.TypeReference;
import com.fasterxml.jackson.databind.ObjectMapper;

import lombok.extern.slf4j.Slf4j;
import mrgreat.common.exception.ErrorCode;
import org.springframework.util.CollectionUtils;
import mrgreat.common.exception.RenException;
import mrgreat.modules.knowledge.dto.KnowledgeBaseDTO;
import mrgreat.modules.knowledge.dto.KnowledgeFilesDTO;
import mrgreat.modules.knowledge.dto.document.ChunkDTO;
import mrgreat.modules.knowledge.dto.document.RetrievalDTO;
import mrgreat.modules.knowledge.dto.document.DocumentDTO;
import mrgreat.common.page.PageData;
import mrgreat.common.redis.RedisKeys;
import mrgreat.common.redis.RedisUtils;
import mrgreat.common.service.impl.BaseServiceImpl;
import mrgreat.modules.knowledge.dao.DocumentDao;
import mrgreat.modules.knowledge.entity.DocumentEntity;
import mrgreat.modules.knowledge.rag.KnowledgeBaseAdapter;
import mrgreat.modules.knowledge.rag.KnowledgeBaseAdapterFactory;
import mrgreat.modules.knowledge.service.KnowledgeBaseService;
import mrgreat.modules.knowledge.service.KnowledgeFilesService;
import mrgreat.modules.security.user.SecurityUser;

@Service
@Slf4j
public class KnowledgeFilesServiceImpl extends BaseServiceImpl<DocumentDao, DocumentEntity>
        implements KnowledgeFilesService {

    private final KnowledgeBaseService knowledgeBaseService;
    private final DocumentDao documentDao;
    private final ObjectMapper objectMapper;
    private final RedisUtils redisUtils;

    public KnowledgeFilesServiceImpl(KnowledgeBaseService knowledgeBaseService,
            DocumentDao documentDao,
            ObjectMapper objectMapper,
            RedisUtils redisUtils) {
        this.knowledgeBaseService = knowledgeBaseService;
        this.documentDao = documentDao;
        this.objectMapper = objectMapper;
        this.redisUtils = redisUtils;
    }

    @Lazy
    @Autowired
    private KnowledgeFilesService self;

    @Override
    public Map<String, Object> getRAGConfig(String ragModelId) {
        return knowledgeBaseService.getRAGConfig(ragModelId);
    }

    @Override
    public PageData<KnowledgeFilesDTO> getPageList(KnowledgeFilesDTO knowledgeFilesDTO, Integer page, Integer limit) {
 log.info("=== AmbilBasis PengetahuanDokumenDaftar (Local-First ) ===");
        String datasetId = knowledgeFilesDTO.getDatasetId();
        if (StringUtils.isBlank(datasetId)) {
            throw new RenException(ErrorCode.RAG_DATASET_ID_AND_MODEL_ID_NOT_NULL);
        }

 // : RAGFlowDokumen, 
        try {
            self.syncDocumentsFromRAG(datasetId);
        } catch (Exception e) {
 log.warn("RAGFlowDokumenGagal(Cari): datasetId={}, error={}", datasetId, e.getMessage());
        }

 // 1. AmbilData (MyBatis-Plus )
        Page<DocumentEntity> pageParams = new Page<>(page, limit);
        QueryWrapper<DocumentEntity> queryWrapper = new QueryWrapper<>();
        queryWrapper.eq("dataset_id", datasetId);
        if (StringUtils.isNotBlank(knowledgeFilesDTO.getName())) {
            queryWrapper.like("name", knowledgeFilesDTO.getName());
        }
        if (StringUtils.isNotBlank(knowledgeFilesDTO.getRun())) {
            queryWrapper.eq("run", knowledgeFilesDTO.getRun());
        }
        if (StringUtils.isNotBlank(knowledgeFilesDTO.getStatus())) {
            queryWrapper.eq("status", knowledgeFilesDTO.getStatus());
        }
        queryWrapper.orderByDesc("created_at");

 // 2. Cari
        Page<DocumentEntity> iPage = documentDao.selectPage(pageParams, queryWrapper);

 // 3. DTO
        List<KnowledgeFilesDTO> dtoList = new ArrayList<>();
        for (DocumentEntity entity : iPage.getRecords()) {
            dtoList.add(convertEntityToDTO(entity));
        }
        PageData<KnowledgeFilesDTO> pageData = new PageData<>(dtoList, iPage.getTotal());

 // 4. Status ()
 // [Bug Fix] P1: , CANCEL/FAIL 
        if (pageData.getList() != null && !pageData.getList().isEmpty()) {
            KnowledgeBaseAdapter adapter = null;
            for (KnowledgeFilesDTO dto : pageData.getList()) {
                String runStatus = dto.getRun();
 // : RUNNING/UNSTART (5)
                boolean isActiveSync = "RUNNING".equals(runStatus) || "UNSTART".equals(runStatus);
 // : CANCEL/FAIL (60), KesalahanStatus
                boolean isRecoverySync = "CANCEL".equals(runStatus) || "FAIL".equals(runStatus);
                boolean needSync = isActiveSync || isRecoverySync;

                if (needSync) {
 // : Status 5 , Status 60 
                    long cooldownMs = isActiveSync ? 5000 : 60000;
                    DocumentEntity localEntity = documentDao.selectOne(new QueryWrapper<DocumentEntity>()
                            .eq("document_id", dto.getDocumentId()));
                    if (localEntity != null && localEntity.getLastSyncAt() != null) {
                        long diff = System.currentTimeMillis() - localEntity.getLastSyncAt().getTime();
                        if (diff < cooldownMs) {
                            continue;
                        }
                    }

 // Inisialisasi, Buat
                    if (adapter == null) {
                        try {
                            Map<String, Object> ragConfig = knowledgeBaseService.getRAGConfigByDatasetId(datasetId);
                            adapter = KnowledgeBaseAdapterFactory.getAdapter(extractAdapterType(ragConfig), ragConfig);
                        } catch (Exception e) {
 log.warn(": Inisialisasi, {}", e.getMessage());
                            break;
                        }
                    }
 // [] Token , 
                    Long oldTokenCount = dto.getTokenCount() != null ? dto.getTokenCount() : 0L;

                    syncDocumentStatusWithRAG(dto, adapter);

 // PerbaruiBasis Pengetahuan (Tugas)
                    Long newTokenCount = dto.getTokenCount() != null ? dto.getTokenCount() : 0L;
                    Long tokenDelta = newTokenCount - oldTokenCount;
                    if (tokenDelta != 0) {
                        knowledgeBaseService.updateStatistics(datasetId, 0, 0L, tokenDelta);
 log.info("Muat: Basis Pengetahuan, docId={}, tokenDelta={}", dto.getDocumentId(), tokenDelta);
                    }
                }
            }
        }

 log.info("AmbilDokumenDaftarBerhasil, : {}", pageData.getTotal());
        return pageData;
    }

    /**
 * DTO, (size -> fileSize, type -> fileType)
     */
    private KnowledgeFilesDTO convertEntityToDTO(DocumentEntity entity) {
        if (entity == null) {
            return null;
        }
        KnowledgeFilesDTO dto = new KnowledgeFilesDTO();
 // 1. 
        BeanUtils.copyProperties(entity, dto);

 // Issue 2: ID . id . 
 // , documentId DTO id, Detail/Hapus ID . 
        dto.setId(entity.getDocumentId());

 // 2. DTO, (size -> fileSize, type -> fileType)
        dto.setFileSize(entity.getSize());
        dto.setFileType(entity.getType());
        dto.setRun(entity.getRun());
        dto.setChunkCount(entity.getChunkCount());
        dto.setTokenCount(entity.getTokenCount());
        dto.setError(entity.getError());

 // 3. Data JSON (Issue 3)
        if (StringUtils.isNotBlank(entity.getMetaFields())) {
            try {
                dto.setMetaFields(objectMapper.readValue(entity.getMetaFields(),
                        new TypeReference<Map<String, Object>>() {
                        }));
            } catch (Exception e) {
 log.warn(" MetaFields Gagal, entityId: {}, error: {}", entity.getId(), e.getMessage());
            }
        }

 // 4. UraiKonfigurasi JSON 
        if (StringUtils.isNotBlank(entity.getParserConfig())) {
            try {
                dto.setParserConfig(objectMapper.readValue(entity.getParserConfig(),
                        new com.fasterxml.jackson.core.type.TypeReference<Map<String, Object>>() {
                        }));
            } catch (Exception e) {
 log.warn(" ParserConfig Gagal, entityId: {}, error: {}", entity.getId(), e.getMessage());
            }
        }
        return dto;

    }

    /**
 * DokumenStatusRAGStatus
 * Status, UraiStatus
 * DokumenUraiWaktu30, PerbaruiStatus
     */
    /**
 * DokumenStatusRAGStatus (: )
     */
    private void syncDocumentStatusWithRAG(KnowledgeFilesDTO dto, KnowledgeBaseAdapter adapter) {
        if (dto == null || StringUtils.isBlank(dto.getDocumentId()) || adapter == null) {
            return;
        }

        String documentId = dto.getDocumentId();
        String datasetId = dto.getDatasetId();

        try {
 // Tipe ListReq ID AmbilStatus
            DocumentDTO.ListReq listReq = DocumentDTO.ListReq.builder()
                    .id(documentId)
                    .page(1)
                    .pageSize(1)
                    .build();

            PageData<KnowledgeFilesDTO> remoteList = adapter.getDocumentList(datasetId, listReq);

            if (remoteList != null && remoteList.getList() != null && !remoteList.getList().isEmpty()) {
                KnowledgeFilesDTO remoteDto = remoteList.getList().get(0);
                String remoteStatus = remoteDto.getStatus();

 // Status
                boolean statusChanged = remoteStatus != null && !remoteStatus.equals(dto.getStatus());
                boolean runChanged = remoteDto.getRun() != null && !remoteDto.getRun().equals(dto.getRun());
                boolean isProcessing = "RUNNING".equals(remoteDto.getRun()) || "UNSTART".equals(remoteDto.getRun());

 // Status, Status, BerkasUrai(), 
                if (statusChanged || runChanged || isProcessing) {
 log.info(": Status={}, Urai={}, Dokumen={}, Status={}, ={}",
                            statusChanged, isProcessing, documentId, remoteStatus, remoteDto.getProgress());

 // 1. DTO
                    dto.setStatus(remoteStatus);
                    dto.setRun(remoteDto.getRun());
                    dto.setProgress(remoteDto.getProgress());
                    dto.setChunkCount(remoteDto.getChunkCount());
                    dto.setTokenCount(remoteDto.getTokenCount());
                    dto.setError(remoteDto.getError());
                    dto.setProcessDuration(remoteDto.getProcessDuration());
                    dto.setThumbnail(remoteDto.getThumbnail());

 // 2. 
                    UpdateWrapper<DocumentEntity> updateWrapper = new UpdateWrapper<DocumentEntity>()
                            .set("status", remoteStatus)
                            .set("run", remoteDto.getRun())
                            .set("progress", remoteDto.getProgress())
                            .set("chunk_count", remoteDto.getChunkCount())
                            .set("token_count", remoteDto.getTokenCount())
                            .set("error", remoteDto.getError())
                            .set("process_duration", remoteDto.getProcessDuration())
                            .set("thumbnail", remoteDto.getThumbnail())
                            .eq("document_id", documentId)
                            .eq("dataset_id", datasetId);

 // Data
                    if (remoteDto.getMetaFields() != null) {
                        try {
                            updateWrapper.set("meta_fields",
                                    objectMapper.writeValueAsString(remoteDto.getMetaFields()));
                        } catch (Exception e) {
 log.warn("DataGagal: {}", e.getMessage());
                        }
                    }

 // RAG PerbaruiWaktu, UbahWaktu
                    Date lastUpdate = remoteDto.getUpdatedAt() != null ? remoteDto.getUpdatedAt() : new Date();
                    updateWrapper.set("updated_at", lastUpdate);
 updateWrapper.set("last_sync_at", new Date()); // Waktu

                    documentDao.update(null, updateWrapper);
                }
            } else {
 // Issue 6: Daftar, DokumenHapus, 
 // [Bug Fix] P2: Daftar CANCEL
 // Perbarui last_sync_at, P1 
 log.warn(": RAGFlow DokumenDaftar, docId={}, Status={}",
                        documentId, dto.getRun());
                dto.setRun("CANCEL");
 dto.setError("DokumenHapus");

                documentDao.update(null, new UpdateWrapper<DocumentEntity>()
                        .set("run", "CANCEL")
 .set("error", "DokumenHapus")
                        .set("updated_at", new Date())
                        .set("last_sync_at", new Date())
                        .eq("document_id", documentId));
            }
        } catch (Exception e) {
 // [Bug Fix] P2: Pengecualian CANCEL, /
 // , 
 log.warn("DokumenStatusGagal(CANCEL), documentId: {}, error: {}",
                    documentId, e.getMessage());
        }
    }

    @Override
    public DocumentDTO.InfoVO getByDocumentId(String documentId, String datasetId) {
        if (StringUtils.isBlank(documentId) || StringUtils.isBlank(datasetId)) {
            throw new RenException(ErrorCode.RAG_DATASET_ID_AND_MODEL_ID_NOT_NULL);
        }

 log.info("=== documentIdAmbilDokumen ===");
        log.info("documentId: {}, datasetId: {}", documentId, datasetId);

        try {
 // AmbilRAGKonfigurasi
            Map<String, Object> ragConfig = knowledgeBaseService.getRAGConfigByDatasetId(datasetId);

 // Tipe
            String adapterType = extractAdapterType(ragConfig);

 // Ambil
            KnowledgeBaseAdapter adapter = KnowledgeBaseAdapterFactory.getAdapter(adapterType, ragConfig);

 // AmbilDokumenDetail
            DocumentDTO.InfoVO info = adapter.getDocumentById(datasetId, documentId);

            if (info != null) {
 log.info("AmbilDokumenDetailBerhasil, documentId: {}", documentId);
                return info;
            } else {
                throw new RenException(ErrorCode.Knowledge_Base_RECORD_NOT_EXISTS);
            }

        } catch (Exception e) {
 log.error("documentIdAmbilDokumenGagal: {}", e.getMessage(), e);
            String errorMessage = e.getMessage() != null ? e.getMessage() : "null";
            if (e instanceof RenException) {
                throw (RenException) e;
            }
            throw new RenException(ErrorCode.RAG_API_ERROR, errorMessage);
        } finally {
 log.info("=== documentIdAmbilDokumen ===");
        }
    }

    @Override
    public KnowledgeFilesDTO uploadDocument(String datasetId, MultipartFile file, String name,
            Map<String, Object> metaFields, String chunkMethod,
            Map<String, Object> parserConfig) {
        if (StringUtils.isBlank(datasetId) || file == null || file.isEmpty()) {
            throw new RenException(ErrorCode.PARAMS_GET_ERROR);
        }

 log.info("=== DokumenUnggah () ===");

 // 1. ()
        String fileName = StringUtils.isNotBlank(name) ? name : file.getOriginalFilename();
        if (StringUtils.isBlank(fileName)) {
            throw new RenException(ErrorCode.RAG_FILE_NAME_NOT_NULL);
        }

 log.info("1. Unggah: datasetId={}, fileName={}", datasetId, fileName);

 // Ambil ()
        Map<String, Object> ragConfig = knowledgeBaseService.getRAGConfigByDatasetId(datasetId);
        KnowledgeBaseAdapter adapter = KnowledgeBaseAdapterFactory.getAdapter(extractAdapterType(ragConfig), ragConfig);

 // TipePermintaan DTO
        DocumentDTO.UploadReq uploadReq = DocumentDTO.UploadReq.builder()
                .datasetId(datasetId)
                .file(file)
                .name(fileName)
                .metaFields(metaFields)
                .build();

 // (String -> Enum)
        if (StringUtils.isNotBlank(chunkMethod)) {
            try {
                uploadReq.setChunkMethod(DocumentDTO.InfoVO.ChunkMethod.valueOf(chunkMethod.toUpperCase()));
            } catch (Exception e) {
 log.warn("tidak valid: {}, DefaultKonfigurasi", chunkMethod);
            }
        }

 // UraiKonfigurasi (Map -> DTO)
        if (parserConfig != null && !parserConfig.isEmpty()) {
            uploadReq.setParserConfig(objectMapper.convertValue(parserConfig, DocumentDTO.InfoVO.ParserConfig.class));
        }

 // Unggah (Durasi IO, )
        KnowledgeFilesDTO result = adapter.uploadDocument(uploadReq);

        if (result == null || StringUtils.isBlank(result.getDocumentId())) {
 throw new RenException(ErrorCode.RAG_API_ERROR, "UnggahBerhasil DocumentID");
        }

 // 2. ( self @Transactional )
 log.info("2. Simpan: documentId={}", result.getDocumentId());
        self.saveDocumentShadow(datasetId, result, fileName, chunkMethod, parserConfig);

 log.info("=== DokumenUnggahSimpanBerhasil ===");
        return result;
    }

    /**
 * Simpan(Upsert )
 * document_id Perbarui, tidak ditemukan, UNIQUE 
     *
 * @return true=, false=Perbarui
     */
    @Transactional(rollbackFor = Exception.class)
    public boolean saveDocumentShadow(String datasetId, KnowledgeFilesDTO result, String originalName, String chunkMethod,
            Map<String, Object> parserConfig) {
        DocumentEntity entity = new DocumentEntity();
        entity.setDatasetId(datasetId);
        entity.setDocumentId(result.getDocumentId());
        entity.setName(StringUtils.isNotBlank(result.getName()) ? result.getName() : originalName);
        entity.setSize(result.getFileSize());
        entity.setType(getFileType(entity.getName()));
        entity.setChunkMethod(chunkMethod);

        if (parserConfig != null) {
            try {
                entity.setParserConfig(objectMapper.writeValueAsString(parserConfig));
            } catch (Exception e) {
 log.warn("UraiKonfigurasiGagal: {}", e.getMessage());
            }
        }

        entity.setStatus(result.getStatus() != null ? result.getStatus() : "1");
        entity.setRun(result.getRun());
        entity.setProgress(result.getProgress());
        entity.setThumbnail(result.getThumbnail());
        entity.setProcessDuration(result.getProcessDuration());
        entity.setSourceType(result.getSourceType());
        entity.setError(result.getError());
        entity.setChunkCount(result.getChunkCount());
        entity.setTokenCount(result.getTokenCount());
        entity.setEnabled(1);

 // Data
        if (result.getMetaFields() != null) {
            try {
                entity.setMetaFields(objectMapper.writeValueAsString(result.getMetaFields()));
            } catch (Exception e) {
 log.warn("DataGagal: {}", e.getMessage());
            }
        }

 // RAG Waktu, Waktu
        entity.setCreatedAt(result.getCreatedAt() != null ? result.getCreatedAt() : new Date());
        entity.setUpdatedAt(result.getUpdatedAt() != null ? result.getUpdatedAt() : new Date());

 // Upsert: document_id , Perbarui, tidak ditemukan
        DocumentEntity existing = documentDao.selectOne(
                new QueryWrapper<DocumentEntity>().eq("document_id", entity.getDocumentId()));

        if (existing != null) {
            entity.setId(existing.getId());
 entity.setCreatedAt(existing.getCreatedAt()); // BuatWaktu
            documentDao.updateById(entity);
 log.info("Perbarui: documentId={}", entity.getDocumentId());
            return false;
        } else {
            documentDao.insert(entity);
 // TambahDataDokumen
            knowledgeBaseService.updateStatistics(datasetId, 1, 0L, 0L);
 log.info(": documentId={}, datasetId={}", entity.getDocumentId(), datasetId);
            return true;
        }
    }

    @Override
    @Transactional(propagation = Propagation.NOT_SUPPORTED)
    public void deleteDocuments(String datasetId, DocumentDTO.BatchIdReq req) {
        if (StringUtils.isBlank(datasetId) || req == null || req.getIds() == null || req.getIds().isEmpty()) {
            throw new RenException(ErrorCode.RAG_DATASET_ID_AND_MODEL_ID_NOT_NULL);
        }

 List<String> documentIds = dedupeIds(req.getIds(), "Dokumen");
        req.setIds(documentIds);
 log.info("=== HapusDokumen: datasetId={}, count={} ===", datasetId, documentIds.size());

 // 1. IzinStatus
        List<DocumentEntity> entities = documentDao.selectList(
                new QueryWrapper<DocumentEntity>()
                        .eq("dataset_id", datasetId)
                        .in("document_id", documentIds));

        if (entities.size() != documentIds.size()) {
 log.warn("Dokumentidak ditemukanPengecualian: ={}, ={}", documentIds.size(), entities.size());
            throw new RenException(ErrorCode.NO_PERMISSION);
        }

        long totalChunkDelta = 0;
        long totalTokenDelta = 0;

        for (DocumentEntity entity : entities) {
 // sedang UraiDokumenHapusPermintaan
 // [Bug Fix] Urai run (RUNNING), status 
 // status="1" "Aktif/", "Urai"
            if ("RUNNING".equals(entity.getRun())) {
 log.warn("UraiBerkasHapusPermintaan: docId={}", entity.getDocumentId());
                throw new RenException(ErrorCode.RAG_DOCUMENT_PARSING_DELETE_ERROR);
            }
            totalChunkDelta += entity.getChunkCount() != null ? entity.getChunkCount() : 0L;
            totalTokenDelta += entity.getTokenCount() != null ? entity.getTokenCount() : 0L;
        }

 // 2. Ambil ()
        Map<String, Object> ragConfig = knowledgeBaseService.getRAGConfigByDatasetId(datasetId);
        KnowledgeBaseAdapter adapter = KnowledgeBaseAdapterFactory.getAdapter(extractAdapterType(ragConfig), ragConfig);

 // 3. Hapus
        try {
            adapter.deleteDocument(datasetId, req);
 log.info("HapusPermintaanBerhasil");
        } catch (Exception e) {
 log.error("HapusPermintaan gagal, Data: {}", e.getMessage());
            throw new RenException(e.getMessage());
        }

 // 4. Data
        self.deleteDocumentShadows(documentIds, datasetId, totalChunkDelta, totalTokenDelta);

 // 5. Cache
        try {
            String cacheKey = RedisKeys.getKnowledgeBaseCacheKey(datasetId);
            redisUtils.delete(cacheKey);
 log.info("DataCache: {}", cacheKey);
        } catch (Exception e) {
 log.warn(" Redis CacheGagal: {}", e.getMessage());
        }

 log.info("=== Dokumen ===");
    }

    /**
 * Hapus
     */
    @Transactional(rollbackFor = Exception.class)
    public void deleteDocumentShadows(List<String> documentIds, String datasetId, Long chunkDelta, Long tokenDelta) {
 // 1. Hapus
        int deleted = documentDao.delete(
                new QueryWrapper<DocumentEntity>()
                        .eq("dataset_id", datasetId)
                        .in("document_id", documentIds));

        if (deleted > 0) {
 // 2. PerbaruiData
            knowledgeBaseService.updateStatistics(datasetId, -documentIds.size(), -chunkDelta, -tokenDelta);
 log.info("Data: datasetId={}, chunks={}, tokens={}", datasetId, chunkDelta, tokenDelta);
        }
    }

    /**
 * AmbilBerkasTipe - RAGDokumenFormatTipe
     */
    private String getFileType(String fileName) {
        if (StringUtils.isBlank(fileName)) {
 log.warn("Berkas, unknownTipe");
            return "unknown";
        }

        try {
            int lastDotIndex = fileName.lastIndexOf('.');
            if (lastDotIndex > 0 && lastDotIndex < fileName.length() - 1) {
                String extension = fileName.substring(lastDotIndex + 1).toLowerCase();

 // DokumenFormatTipe
                String[] documentTypes = { "pdf", "doc", "docx", "txt", "md", "mdx" };
                String[] spreadsheetTypes = { "csv", "xls", "xlsx" };
                String[] presentationTypes = { "ppt", "pptx" };

 // DokumenTipe
                for (String type : documentTypes) {
                    if (type.equals(extension)) {
                        return "document";
                    }
                }

 // Tipe
                for (String type : spreadsheetTypes) {
                    if (type.equals(extension)) {
                        return "spreadsheet";
                    }
                }
 // Tipe
                for (String type : presentationTypes) {
                    if (type.equals(extension)) {
                        return "presentation";
                    }
                }
 // BerkasTipe
                return extension;
            }
            return "unknown";
        } catch (Exception e) {
 log.error("AmbilBerkasTipeGagal: ", e);
            return "unknown";
        }
    }

    /**
 * RAGKonfigurasiTipe
     */
    private String extractAdapterType(Map<String, Object> config) {
        if (config == null) {
            throw new RenException(ErrorCode.RAG_CONFIG_NOT_FOUND);
        }

 // Konfigurasitype
        String adapterType = (String) config.get("type");
        if (StringUtils.isBlank(adapterType)) {
            throw new RenException(ErrorCode.RAG_ADAPTER_TYPE_NOT_FOUND);
        }

 // VerifikasiTipeDaftar
        if (!KnowledgeBaseAdapterFactory.isAdapterTypeRegistered(adapterType)) {
 throw new RenException(ErrorCode.RAG_ADAPTER_TYPE_NOT_SUPPORTED, "TipeDaftar: " + adapterType);
        }

        return adapterType;
    }

    @Override
    public boolean parseDocuments(String datasetId, List<String> documentIds) {
        if (StringUtils.isBlank(datasetId) || documentIds == null || documentIds.isEmpty()) {
            throw new RenException(ErrorCode.RAG_DATASET_ID_AND_MODEL_ID_NOT_NULL);
        }

 log.info("=== UraiDokumen() ===");
        log.info("datasetId: {}, documentIds: {}", datasetId, documentIds);

        try {
 // AmbilRAGKonfigurasi
            Map<String, Object> ragConfig = knowledgeBaseService.getRAGConfigByDatasetId(datasetId);

 // Tipe
            String adapterType = extractAdapterType(ragConfig);

 // AmbilBasis Pengetahuan
            KnowledgeBaseAdapter adapter = KnowledgeBaseAdapterFactory.getAdapter(adapterType, ragConfig);

 log.debug("UraiDokumenParameter: documentIds: {}", documentIds);

 // UraiDokumen
            boolean result = adapter.parseDocuments(datasetId, documentIds);

            if (result) {
 log.info("DokumenUraiKirimBerhasil, Status, datasetId: {}, documentIds: {}", datasetId, documentIds);
 // BerhasilPerbaruiStatus RUNNING Urai(1), Local-First Daftar
                documentDao.update(null, new UpdateWrapper<DocumentEntity>()
                        .set("run", "RUNNING")
                        .set("status", "1")
                        .set("updated_at", new Date())
                        .eq("dataset_id", datasetId)
                        .in("document_id", documentIds));

 log.info("DokumenStatusPerbarui RUNNING");
            } else {
 log.error("DokumenUraiGagal, datasetId: {}, documentIds: {}", datasetId, documentIds);
 throw new RenException(ErrorCode.RAG_API_ERROR, "DokumenUraiGagal");
            }

            return result;

        } catch (Exception e) {
 log.error("UraiDokumenGagal: {}", e.getMessage(), e);
            String errorMessage = e.getMessage() != null ? e.getMessage() : "null";
            if (e instanceof RenException) {
                throw (RenException) e;
            }
            throw new RenException(ErrorCode.RAG_API_ERROR, errorMessage);
        } finally {
 log.info("=== UraiDokumen ===");
        }
    }

    @Override
    public ChunkDTO.ListVO listChunks(String datasetId, String documentId, ChunkDTO.ListReq req) {
        if (StringUtils.isBlank(datasetId) || StringUtils.isBlank(documentId)) {
            throw new RenException(ErrorCode.RAG_DATASET_ID_AND_MODEL_ID_NOT_NULL);
        }

 log.info("=== : datasetId={}, documentId={}, req={} ===", datasetId, documentId, req);

        try {
            Map<String, Object> ragConfig = knowledgeBaseService.getRAGConfigByDatasetId(datasetId);
            KnowledgeBaseAdapter adapter = KnowledgeBaseAdapterFactory.getAdapter(extractAdapterType(ragConfig),
                    ragConfig);

            ChunkDTO.ListVO result = adapter.listChunks(datasetId, documentId, req);
 log.info("DaftarAmbilBerhasil: datasetId={}, total={}", datasetId, result.getTotal());
            return result;
        } catch (Exception e) {
 log.error("Gagal: {}", e.getMessage(), e);
            String errorMessage = e.getMessage() != null ? e.getMessage() : "null";
            if (e instanceof RenException) {
                throw (RenException) e;
            }
            throw new RenException(ErrorCode.RAG_API_ERROR, errorMessage);
        } finally {
 log.info("=== ===");
        }
    }

    /**
 * Permintaan ID , list IN Cari. 
     */
    private static final int MAX_BATCH_IDS = 100;

    /**
 * , . DokumenHapusDokumen. 
     */
    private List<String> dedupeIds(List<String> ids, String label) {
        if (CollectionUtils.isEmpty(ids)) {
            throw new RenException(ErrorCode.NOT_NULL, label);
        }
        List<String> distinct = ids.stream().filter(StringUtils::isNotBlank).distinct().toList();
        if (distinct.isEmpty()) {
            throw new RenException(ErrorCode.NOT_NULL, label);
        }
        return distinct;
    }

    /**
 * + , Kesalahan. 
     */
    private List<String> normalizeIds(List<String> ids, String label) {
        List<String> distinct = dedupeIds(ids, label);
        if (distinct.size() > MAX_BATCH_IDS) {
 throw new RenException(ErrorCode.PARAM_VALIDATE_FAILED, label + " " + MAX_BATCH_IDS);
        }
        return distinct;
    }

    /**
 * Validasi document_id . dataset_id RAG id, allowedDatasetIds . 
     */
    private void validateDocumentIds(List<String> documentIds, Collection<String> allowedDatasetIds) {
        if (CollectionUtils.isEmpty(documentIds)) {
            return;
        }
        Map<String, String> datasetByDocument = new HashMap<>();
        for (DocumentEntity entity : documentDao.selectList(
                new QueryWrapper<DocumentEntity>().in("document_id", documentIds))) {
            datasetByDocument.putIfAbsent(entity.getDocumentId(), entity.getDatasetId());
        }
        for (String documentId : documentIds) {
            String ownerDatasetId = datasetByDocument.get(documentId);
 // , 
            if (ownerDatasetId == null) {
 throw new RenException(ErrorCode.PARAM_VALIDATE_FAILED, "Dokumentidak ditemukan");
            }
            if (!allowedDatasetIds.contains(ownerDatasetId)) {
                throw new RenException(ErrorCode.NO_PERMISSION);
            }
        }
    }

    /**
 * : type + base_url + api_key. , Pengecualian. 
     */
    private String ragServerFingerprint(Map<String, Object> config) {
        String baseUrl = configValue(config, "base_url", "baseUrl");
        String apiKey = configValue(config, "api_key", "apiKey");
        if (StringUtils.isBlank(baseUrl)) {
            throw new RenException(ErrorCode.RAG_API_ERROR_URL_NULL);
        }
        if (StringUtils.isBlank(apiKey)) {
            throw new RenException(ErrorCode.RAG_API_ERROR_API_KEY_NULL);
        }
        String type = config.get("type") == null ? "" : String.valueOf(config.get("type"));
        return type + "\u0001" + baseUrl.trim() + "\u0001" + apiKey.trim();
    }

    /**
 * snake_case / camelCase . 
     */
    private String configValue(Map<String, Object> config, String snakeKey, String camelKey) {
        Object value = config.containsKey(snakeKey) ? config.get(snakeKey) : config.get(camelKey);
        return value == null ? "" : String.valueOf(value);
    }

    private Map<String, Object> getRetrievalConfig(List<String> requestedIds, RetrievalDTO.TestReq req) {
        Long userId = SecurityUser.getUserId();
 // Permintaan id dataset_id , CariValidasi
        Map<String, KnowledgeBaseDTO> byRequestId = new HashMap<>();
        for (KnowledgeBaseDTO dataset : knowledgeBaseService.getByDatasetIdList(requestedIds)) {
            if (dataset.getId() != null) {
                byRequestId.put(dataset.getId(), dataset);
            }
            if (dataset.getDatasetId() != null) {
                byRequestId.put(dataset.getDatasetId(), dataset);
            }
        }

        List<String> datasetIds = new ArrayList<>();
        Set<String> modelIds = new LinkedHashSet<>();
        for (String requestedId : requestedIds) {
            KnowledgeBaseDTO dataset = byRequestId.get(requestedId);
            if (userId == null || dataset == null || StringUtils.isBlank(dataset.getDatasetId())
                    || !userId.equals(dataset.getCreator())) {
                throw new RenException(ErrorCode.NO_PERMISSION);
            }
            if (StringUtils.isBlank(dataset.getRagModelId())) {
                throw new RenException(ErrorCode.RAG_CONFIG_NOT_FOUND);
            }
            if (!datasetIds.contains(dataset.getDatasetId())) {
                datasetIds.add(dataset.getDatasetId());
            }
            modelIds.add(dataset.getRagModelId());
        }

 // id, DokumenValidasi
        req.setDatasetIds(datasetIds);

 // Konfigurasi, Konfigurasi
        Map<String, Object> ragConfig = null;
        String fingerprint = null;
        for (String modelId : modelIds) {
            Map<String, Object> config = knowledgeBaseService.getRAGConfig(modelId);
            String current = ragServerFingerprint(config);
            if (ragConfig == null) {
                ragConfig = config;
                fingerprint = current;
            } else if (!fingerprint.equals(current)) {
                throw new RenException(ErrorCode.PARAMS_GET_ERROR);
            }
        }
        return ragConfig;
    }

    @Override
    public RetrievalDTO.ResultVO retrievalTest(RetrievalDTO.TestReq req) {
 // ParameterValidasi try , 4xx RAG Gagal
 List<String> requestedIds = normalizeIds(req.getDatasetIds(), "Basis Pengetahuan");
        if (!CollectionUtils.isEmpty(req.getDocumentIds())) {
 req.setDocumentIds(normalizeIds(req.getDocumentIds(), "Dokumen"));
        }

 log.info("=== : datasetIds={}, question={} ===", requestedIds, req.getQuestion());

        Map<String, Object> ragConfig = getRetrievalConfig(requestedIds, req);
        validateDocumentIds(req.getDocumentIds(), req.getDatasetIds());

        try {
            KnowledgeBaseAdapter adapter = KnowledgeBaseAdapterFactory.getAdapter(extractAdapterType(ragConfig),
                    ragConfig);

            RetrievalDTO.ResultVO result = adapter.retrievalTest(req);
 log.info("Berhasil: total={}", result != null ? result.getTotal() : 0);
            return result;
        } catch (Exception e) {
 log.error("Gagal: {}", e.getMessage(), e);
            String errorMessage = e.getMessage() != null ? e.getMessage() : "null";
            if (e instanceof RenException) {
                throw (RenException) e;
            }
            throw new RenException(ErrorCode.RAG_API_ERROR, errorMessage);
        } finally {
 log.info("=== ===");
        }
    }

    @Override
    @Transactional(rollbackFor = Exception.class)
    public void deleteDocumentsByDatasetId(String datasetId) {
 log.info("DataDokumen: datasetId={}", datasetId);
        List<DocumentEntity> list = documentDao
                .selectList(new QueryWrapper<DocumentEntity>().eq("dataset_id", datasetId));
        if (list == null || list.isEmpty())
            return;

        List<String> docIds = list.stream().map(DocumentEntity::getDocumentId).toList();

 // Hapus ( RAG Hapus)
        DocumentDTO.BatchIdReq req = DocumentDTO.BatchIdReq.builder().ids(docIds).build();
        this.deleteDocuments(datasetId, req);
    }

    @Override
    public int syncDocumentsFromRAG(String datasetId) {
 log.info("=== RAGFlowDokumen: datasetId={} ===", datasetId);

 // 1. Ambil
        Map<String, Object> ragConfig = knowledgeBaseService.getRAGConfigByDatasetId(datasetId);
        KnowledgeBaseAdapter adapter = KnowledgeBaseAdapterFactory.getAdapter(extractAdapterType(ragConfig), ragConfig);

 // 2. Dokumen
        List<KnowledgeFilesDTO> allRemoteDocs = new ArrayList<>();
        int pageNum = 1;
        int pageSize = 100;
        long totalRemote = Long.MAX_VALUE;

        while ((long) (pageNum - 1) * pageSize < totalRemote) {
            DocumentDTO.ListReq req = DocumentDTO.ListReq.builder()
                    .page(pageNum)
                    .pageSize(pageSize)
                    .build();
            PageData<KnowledgeFilesDTO> remotePage = adapter.getDocumentList(datasetId, req);
            if (remotePage == null || remotePage.getList() == null || remotePage.getList().isEmpty()) {
                break;
            }
            allRemoteDocs.addAll(remotePage.getList());
            totalRemote = remotePage.getTotal();
            pageNum++;
        }

 // 3. AmbilDokumen
        List<DocumentEntity> localDocs = documentDao.selectList(
                new QueryWrapper<DocumentEntity>().eq("dataset_id", datasetId));
        Set<String> localDocIds = localDocs.stream()
                .map(DocumentEntity::getDocumentId)
                .collect(Collectors.toSet());

 // 4. DokumenID
        Set<String> remoteDocIds = allRemoteDocs.stream()
                .map(KnowledgeFilesDTO::getDocumentId)
                .filter(id -> id != null)
                .collect(Collectors.toSet());

 // 5. : Dokumen
        List<KnowledgeFilesDTO> newDocs = allRemoteDocs.stream()
                .filter(doc -> doc.getDocumentId() != null && !localDocIds.contains(doc.getDocumentId()))
                .collect(Collectors.toList());

        int syncCount = 0;
        if (!newDocs.isEmpty()) {
            for (KnowledgeFilesDTO doc : newDocs) {
                try {
                    self.saveDocumentShadow(datasetId, doc, doc.getName(), doc.getChunkMethod(), doc.getParserConfig());
 // token/chunk 
                    Long tokenCount = doc.getTokenCount() != null ? doc.getTokenCount() : 0L;
                    long chunkCount = doc.getChunkCount() != null ? doc.getChunkCount().longValue() : 0L;
                    if (tokenCount > 0 || chunkCount > 0) {
                        knowledgeBaseService.updateStatistics(datasetId, 0, chunkCount, tokenCount);
                    }
                    syncCount++;
                } catch (Exception e) {
 log.warn("DokumenGagal: docId={}, error={}", doc.getDocumentId(), e.getMessage());
                }
            }
 log.info("RAGFlowTambah {} Dokumen, datasetId={}", syncCount, datasetId);
        }

 // 6. : Hapustidak ditemukan
        List<DocumentEntity> deletedDocs = localDocs.stream()
                .filter(entity -> !remoteDocIds.contains(entity.getDocumentId()))
                .collect(Collectors.toList());

        if (!deletedDocs.isEmpty()) {
            List<String> deletedDocIds = new ArrayList<>();
            long totalChunkDelta = 0;
            long totalTokenDelta = 0;

            for (DocumentEntity entity : deletedDocs) {
                deletedDocIds.add(entity.getDocumentId());
                totalChunkDelta += entity.getChunkCount() != null ? entity.getChunkCount() : 0L;
                totalTokenDelta += entity.getTokenCount() != null ? entity.getTokenCount() : 0L;
            }
            try {
                self.deleteDocumentShadows(deletedDocIds, datasetId, totalChunkDelta, totalTokenDelta);
 log.info("Hapus: {} , datasetId={}", deletedDocs.size(), datasetId);
            } catch (Exception e) {
 log.warn("HapusGagal: datasetId={}, error={}", datasetId, e.getMessage());
            }
        }

 // 7. Perbarui: Dokumen, 
 // Proses RAGFlow documentId , Data
        Map<String, KnowledgeFilesDTO> remoteDocMap = allRemoteDocs.stream()
                .filter(doc -> doc.getDocumentId() != null)
                .collect(Collectors.toMap(KnowledgeFilesDTO::getDocumentId, doc -> doc, (a, b) -> b));

        Map<String, DocumentEntity> localDocMap = localDocs.stream()
                .collect(Collectors.toMap(DocumentEntity::getDocumentId, e -> e, (a, b) -> b));

        int updateCount = 0;
        for (Map.Entry<String, KnowledgeFilesDTO> entry : remoteDocMap.entrySet()) {
            String docId = entry.getKey();
            DocumentEntity local = localDocMap.get(docId);
            if (local == null) {
 continue; // , 5Proses
            }
            KnowledgeFilesDTO remote = entry.getValue();

 // Perbarui(), RAGFlow 
            UpdateWrapper<DocumentEntity> updateWrapper = new UpdateWrapper<DocumentEntity>()
                    .set("run", remote.getRun())
                    .set("status", remote.getStatus() != null ? remote.getStatus() : local.getStatus())
                    .set("progress", remote.getProgress())
                    .set("chunk_count", remote.getChunkCount())
                    .set("token_count", remote.getTokenCount())
                    .set("size", remote.getFileSize())
                    .set("error", remote.getError())
                    .set("process_duration", remote.getProcessDuration())
                    .set("updated_at", new Date())
                    .set("last_sync_at", new Date())
                    .eq("document_id", docId)
                    .eq("dataset_id", datasetId);

            if (remote.getName() != null) {
                updateWrapper.set("name", remote.getName());
            }
            if (remote.getThumbnail() != null) {
                updateWrapper.set("thumbnail", remote.getThumbnail());
            }
            if (remote.getMetaFields() != null) {
                try {
                    updateWrapper.set("meta_fields", objectMapper.writeValueAsString(remote.getMetaFields()));
                } catch (Exception e) {
 log.warn("PerbaruiDataGagal: docId={}, error={}", docId, e.getMessage());
                }
            }

            documentDao.update(null, updateWrapper);

 // (chunk/token )
            Long remoteTokenCount = remote.getTokenCount() != null ? remote.getTokenCount() : 0L;
            Long localTokenCount = local.getTokenCount() != null ? local.getTokenCount() : 0L;
            long remoteChunkCount = remote.getChunkCount() != null ? remote.getChunkCount().longValue() : 0L;
            long localChunkCount = local.getChunkCount() != null ? local.getChunkCount().longValue() : 0L;
            long tokenDelta = remoteTokenCount - localTokenCount;
            long chunkDelta = remoteChunkCount - localChunkCount;
            if (tokenDelta != 0 || chunkDelta != 0) {
                knowledgeBaseService.updateStatistics(datasetId, 0, chunkDelta, tokenDelta);
 log.info("Perbarui: Basis Pengetahuan, docId={}, chunkDelta={}, tokenDelta={}", docId, chunkDelta, tokenDelta);
            }

            updateCount++;
        }

        if (syncCount == 0 && deletedDocs.isEmpty() && updateCount == 0) {
 log.info("RAGFlow, datasetId={}", datasetId);
        } else {
 log.info(": Tambah={}, ={}, Perbarui={}, datasetId={}", syncCount, deletedDocs.size(), updateCount, datasetId);
        }

        return syncCount;
    }

    @Override
    public void syncRunningDocuments() {
 // 1. Cari RUNNING StatusDokumen
        List<DocumentEntity> runningDocs = documentDao.selectList(
                new QueryWrapper<DocumentEntity>()
                        .eq("run", "RUNNING")
 .eq("status", "1") // AktifDokumen
        );

        if (runningDocs == null || runningDocs.isEmpty()) {
            return;
        }

 log.info("Tugas: {} Dokumensedang Urai, ...", runningDocs.size());

 // 2. DatasetID , Adapter
        Map<String, List<DocumentEntity>> groupedDocs = runningDocs.stream()
                .collect(Collectors.groupingBy(DocumentEntity::getDatasetId));

        groupedDocs.forEach((datasetId, docs) -> {
            KnowledgeBaseAdapter adapter = null;
            try {
 // Inisialisasi Adapter (DataInisialisasi)
                Map<String, Object> ragConfig = knowledgeBaseService.getRAGConfigByDatasetId(datasetId);
                adapter = KnowledgeBaseAdapterFactory.getAdapter(extractAdapterType(ragConfig), ragConfig);
            } catch (Exception e) {
 log.warn("Data {} Inisialisasi, : {}", datasetId, e.getMessage());
                return;
            }

            for (DocumentEntity doc : docs) {
                try {
 // DTO 
                    KnowledgeFilesDTO dto = convertEntityToDTO(doc);
 // Token 
                    Long oldTokenCount = dto.getTokenCount() != null ? dto.getTokenCount() : 0L;

                    syncDocumentStatusWithRAG(dto, adapter);

 // 3. [] PerbaruiBasis Pengetahuan
                    Long newTokenCount = dto.getTokenCount() != null ? dto.getTokenCount() : 0L;
                    Long tokenDelta = newTokenCount - oldTokenCount;

 // Status SUCCESS Token Perbarui
                    if (tokenDelta != 0) {
                        knowledgeBaseService.updateStatistics(datasetId, 0, 0L, tokenDelta);
 log.info("Tugas: Basis Pengetahuan, docId={}, tokenDelta={}", dto.getDocumentId(), tokenDelta);
                    }
                } catch (Exception e) {
 log.error("Dokumen {} Gagal: {}", doc.getDocumentId(), e.getMessage());
                }
            }
        });
    }
}
