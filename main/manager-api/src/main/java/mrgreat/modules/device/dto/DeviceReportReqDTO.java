package mrgreat.modules.device.dto;

import com.fasterxml.jackson.annotation.JsonProperty;
import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Getter;
import lombok.Setter;

import java.io.Serializable;
import java.util.List;

@Setter
@Getter
@Schema(description = "PerangkatPermintaan")
public class DeviceReportReqDTO implements Serializable {
    private static final long serialVersionUID = 1L;
 // region 
 @Schema(description = "")
    private Integer version;

 @Schema(description = "(: )")
    @JsonProperty("flash_size")
    private Integer flashSize;

 @Schema(description = "()")
    @JsonProperty("minimum_free_heap_size")
    private Integer minimumFreeHeapSize;

 @Schema(description = "Perangkat MAC Alamat")
    @JsonProperty("mac_address")
    private String macAddress;

 @Schema(description = "Perangkat UUID")
    private String uuid;

 @Schema(description = "Nama")
    @JsonProperty("chip_model_name")
    private String chipModelName;

 @Schema(description = "")
    @JsonProperty("chip_info")
    private ChipInfo chipInfo;

 @Schema(description = "")
    private Application application;

 @Schema(description = "Daftar")
    @JsonProperty("partition_table")
    private List<Partition> partitionTable;

 @Schema(description = " OTA ")
    private OtaInfo ota;

 @Schema(description = "Konfigurasi")
    private BoardInfo board;

    // endregion

    @Getter
    @Setter
 @Schema(description = "")
    public static class ChipInfo {
 @Schema(description = "")
        private Integer model;

 @Schema(description = "")
        private Integer cores;

 @Schema(description = "")
        private Integer revision;

 @Schema(description = "")
        private Integer features;
    }

    @Getter
    @Setter
 @Schema(description = "")
    public static class Application {
 @Schema(description = "Nama")
        private String name;

 @Schema(description = "")
        private String version;

 @Schema(description = "Waktu(UTC ISOFormat)")
        @JsonProperty("compile_time")
        private String compileTime;

 @Schema(description = "ESP-IDF ")
        @JsonProperty("idf_version")
        private String idfVersion;

 @Schema(description = "ELF Berkas SHA256 Validasi")
        @JsonProperty("elf_sha256")
        private String elfSha256;
    }

    @Getter
    @Setter
 @Schema(description = "")
    public static class Partition {
 @Schema(description = "")
        private String label;

 @Schema(description = "Tipe")
        private Integer type;

 @Schema(description = "Tipe")
        private Integer subtype;

 @Schema(description = "Alamat")
        private Integer address;

 @Schema(description = "")
        private Integer size;
    }

    @Getter
    @Setter
 @Schema(description = "OTA")
    public static class OtaInfo {
 @Schema(description = "OTA")
        private String label;
    }

    @Getter
    @Setter
 @Schema(description = "Koneksi")
    public static class BoardInfo {
 @Schema(description = "Tipe")
        private String type;

 @Schema(description = "Koneksi Wi-Fi SSID")
        private String ssid;

 @Schema(description = "Wi-Fi (RSSI)")
        private Integer rssi;

 @Schema(description = "Wi-Fi ")
        private Integer channel;

 @Schema(description = "IP Alamat")
        private String ip;

 @Schema(description = "MAC Alamat")
        private String mac;
    }
}
