package mrgreat.modules.config.service;

import java.util.List;
import java.util.Map;

public interface ConfigService {
    /**
 * AmbilServerKonfigurasi
     *
 * @param isCache Cache
 * @return Konfigurasi
     */
    Map<String, Object> getConfig(Boolean isCache);

    /**
 * AmbilAgen AIKonfigurasi Model
     *
 * @param macAddress MACAlamat
 * @param selectedModule Klien
 * @return Konfigurasi Model
     */
    Map<String, Object> getAgentModels(String macAddress, Map<String, String> selectedModule);

    /**
 * AmbilAgen AI
     *
 * @param macAddress PerangkatMACAlamat
 * @return Daftar, Format ["Template1|Template01", "Template2|Template02"]
     */
    List<String> getCorrectWords(String macAddress);
}
