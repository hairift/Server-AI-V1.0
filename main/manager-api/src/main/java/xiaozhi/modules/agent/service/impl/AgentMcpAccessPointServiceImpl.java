package xiaozhi.modules.agent.service.impl;

import java.net.URI;
import java.net.URISyntaxException;
import java.net.URLEncoder;
import java.nio.charset.StandardCharsets;
import java.util.List;
import java.util.Map;
import java.util.concurrent.TimeUnit;
import java.util.stream.Collectors;

import org.apache.commons.lang3.StringUtils;
import org.springframework.stereotype.Service;

import cn.hutool.crypto.digest.DigestUtil;
import lombok.AllArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import xiaozhi.common.constant.Constant;
import xiaozhi.common.utils.AESUtils;
import xiaozhi.common.utils.JsonUtils;
import xiaozhi.modules.agent.Enums.MrGreatMcpJsonRpcJson;
import xiaozhi.modules.agent.service.AgentMcpAccessPointService;
import xiaozhi.modules.sys.service.SysParamsService;
import xiaozhi.modules.sys.utils.WebSocketClientManager;

@AllArgsConstructor
@Service
@Slf4j
public class AgentMcpAccessPointServiceImpl implements AgentMcpAccessPointService {
    private SysParamsService sysParamsService;

    @Override
    public String getAgentMcpAccessAddress(String id) {
 // AmbilmcpAlamat
        String url = sysParamsService.getValue(Constant.SERVER_MCP_ENDPOINT, true);
        if (StringUtils.isBlank(url) || "null".equals(url)) {
            return null;
        }
        URI uri = getURI(url);
 // AmbilAgen AImcpurl
        String agentMcpUrl = getAgentMcpUrl(uri);
 // AmbilKunci API
        String key = getSecretKey(uri);
 // Ambiltoken
        String encryptToken = encryptToken(id, key);
 // tokenURL
        String encodedToken = URLEncoder.encode(encryptToken, StandardCharsets.UTF_8);
 // Agen AIMcpPathFormat
        agentMcpUrl = "%s/mcp/?token=%s".formatted(agentMcpUrl, encodedToken);
        return agentMcpUrl;
    }

    @Override
    public List<String> getAgentMcpToolsList(String id) {
        String wsUrl = getAgentMcpAccessAddress(id);
        if (StringUtils.isBlank(wsUrl)) {
            return List.of();
        }

 // /mcp /call
        wsUrl = wsUrl.replace("/mcp/", "/call/");

        try {
 // Buat WebSocket Koneksi, Habis waktuWaktu15
            try (WebSocketClientManager client = WebSocketClientManager.build(
                    new WebSocketClientManager.Builder()
                            .uri(wsUrl)
                            .bufferSize(1024 * 1024)
                            .connectTimeout(8, TimeUnit.SECONDS)
                            .maxSessionDuration(10, TimeUnit.SECONDS))) {

 // 1: KirimInisialisasiPesanRespons
 log.info("KirimMCPInisialisasiPesan, Agen AIID: {}", id);
                client.sendText(MrGreatMcpJsonRpcJson.getInitializeJson());

 // InisialisasiRespons (id=1) - , Respons
                List<String> initResponses = client.listenerWithoutClose(response -> {
                    try {
                        Map<String, Object> jsonMap = JsonUtils.parseMap(response);
                        if (jsonMap != null && Integer.valueOf(1).equals(jsonMap.get("id"))) {
 // result, Berhasil diinisialisasi
                            return jsonMap.containsKey("result") && !jsonMap.containsKey("error");
                        }
                        return false;
                    } catch (Exception e) {
 log.warn("UraiInisialisasiResponsGagal: {}", response, e);
                        return false;
                    }
                });

 // VerifikasiInisialisasiRespons
                boolean initSucceeded = false;
                for (String response : initResponses) {
                    try {
                        Map<String, Object> jsonMap = JsonUtils.parseMap(response);
                        if (jsonMap != null && Integer.valueOf(1).equals(jsonMap.get("id"))) {
                            if (jsonMap.containsKey("result")) {
 log.info("MCPBerhasil diinisialisasi, Agen AIID: {}", id);
                                initSucceeded = true;
                                break;
                            } else if (jsonMap.containsKey("error")) {
 log.error("MCPGagal diinisialisasi, Agen AIID: {}, Kesalahan: {}", id, jsonMap.get("error"));
                                return List.of();
                            }
                        }
                    } catch (Exception e) {
 log.warn("ProsesInisialisasiResponsGagal: {}", response, e);
                    }
                }

                if (!initSucceeded) {
 log.error("MCPInisialisasiRespons, Agen AIID: {}", id);
                    return List.of();
                }

 // 2: KirimInisialisasi - initializeResponsKirim
 log.info("KirimMCPInisialisasi, Agen AIID: {}", id);
                client.sendText(MrGreatMcpJsonRpcJson.getNotificationsInitializedJson());
 // 3: KirimDaftarPermintaan - Kirim, 
 log.info("KirimMCPDaftarPermintaan, Agen AIID: {}", id);
                client.sendText(MrGreatMcpJsonRpcJson.getToolsListJson());

 // DaftarRespons (id=2)
                List<String> toolsResponses = client.listener(response -> {
                    try {
                        Map<String, Object> jsonMap = JsonUtils.parseMap(response);
                        return jsonMap != null && Integer.valueOf(2).equals(jsonMap.get("id"));
                    } catch (Exception e) {
 log.warn("UraiDaftarResponsGagal: {}", response, e);
                        return false;
                    }
                });

 // ProsesDaftarRespons
                for (String response : toolsResponses) {
                    try {
                        Map<String, Object> jsonMap = JsonUtils.parseMap(response);
                        if (jsonMap != null && Integer.valueOf(2).equals(jsonMap.get("id"))) {
 // result
                            Object resultObj = jsonMap.get("result");
                            if (resultObj instanceof Map<?, ?>) {
                                Map<String, Object> resultMap = JsonUtils.toStringObjectMap(resultObj);
                                Object toolsObj = resultMap.get("tools");
                                if (toolsObj instanceof List<?>) {
                                    List<Map<String, Object>> toolsList = JsonUtils.toStringObjectMapList(toolsObj);
 // NamaDaftar
                                    List<String> result = toolsList.stream()
                                            .map(tool -> String.class.cast(tool.get("name")))
                                            .filter(name -> name != null)
                                            .sorted()
                                            .collect(Collectors.toList());
 log.info("BerhasilAmbilMCPDaftar, Agen AIID: {}, : {}", id, result.size());
                                    return result;
                                }
                            } else if (jsonMap.containsKey("error")) {
 log.error("AmbilDaftarGagal, Agen AIID: {}, Kesalahan: {}", id, jsonMap.get("error"));
                                return List.of();
                            }
                        }
                    } catch (Exception e) {
 log.warn("ProsesDaftarResponsGagal: {}", response, e);
                    }
                }

 log.warn("DaftarRespons, Agen AIID: {}", id);
                return List.of();

            }
        } catch (Exception e) {
 log.error("AmbilAgen AI MCP DaftarGagal, Agen AIID: {},Kesalahan: {}", id, e.getMessage());
            return List.of();
        }
    }

    /**
 * AmbilURI
     * 
 * @param url Path
 * @return URI
     */
    private static URI getURI(String url) {
        try {
            return new URI(url);
        } catch (URISyntaxException e) {
 log.error("PathFormatPath: {}, \nKesalahan:{}", url, e.getMessage());
 throw new RuntimeException("mcpAlamatKesalahan, Silakan ParameterUbahmcpAlamat");
        }
    }

    /**
 * AmbilKunci API
     *
 * @param uri mcpAlamat
 * @return Kunci API
     */
    private static String getSecretKey(URI uri) {
 // AmbilParameter
        String query = uri.getQuery();
 // AmbilaesKunci API
        String str = "key=";
        return query.substring(query.indexOf(str) + str.length());
    }

    /**
 * AmbilAgen AImcpurl
     *
 * @param uri mcpAlamat
 * @return Agen AImcpurl
     */
    private String getAgentMcpUrl(URI uri) {
 // Ambil
        String wsScheme = (uri.getScheme().equals("https")) ? "wss" : "ws";
 // Ambil, Port, Path
        String path = uri.getSchemeSpecificPart();
 // Ambil/path
        path = path.substring(0, path.lastIndexOf("/"));
        return wsScheme + ":" + path;
    }

    /**
 * AmbilAgen AIidtoken
     *
 * @param agentId Agen AIid
 * @param key Kunci API
 * @return token
     */
    private static String encryptToken(String agentId, String key) {
 // md5Agen AIid
        String md5 = DigestUtil.md5Hex(agentId);
 // aesTeks
        String json = "{\"agentId\": \"%s\"}".formatted(md5);
 // token
        return AESUtils.encrypt(key, json);
    }
}
