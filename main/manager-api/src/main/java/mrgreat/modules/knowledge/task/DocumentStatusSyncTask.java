package mrgreat.modules.knowledge.task;

import org.springframework.scheduling.annotation.Scheduled;
import org.springframework.stereotype.Component;

import lombok.AllArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import mrgreat.modules.knowledge.service.KnowledgeFilesService;

/**
 * Basis PengetahuanDokumenStatusTugas
 * 
 * : 
 * 1. "RUNNING" (Urai) StatusDokumen
 * 2. RAGFlow AmbilStatus
 * 3. Status (RUNNING -> SUCCESS/FAIL) , PerbaruiData
 * 4. [] UraiBerhasil, PerbaruiBasis Pengetahuan (TokenCount)
 */
@Component
@AllArgsConstructor
@Slf4j
public class DocumentStatusSyncTask {

    private final KnowledgeFilesService knowledgeFilesService;

    /**
 * 30 
 * fixedDelay, 30 , 
     */
    @Scheduled(fixedDelay = 30000)
    public void syncRunningDocuments() {
        try {
 // log.debug("DokumenStatusTugas...");
            knowledgeFilesService.syncRunningDocuments();
        } catch (Exception e) {
 log.error("DokumenStatusTugasPengecualian", e);
        }
    }
}
