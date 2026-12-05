import asyncio
import logging
import os
import time
import threading
from typing import Dict
import yaml
from tabulate import tabulate

# core.utils.tts create_tts_instance
from core.utils.tts import create_instance as create_tts_instance
from config.settings import load_config

# WARNING
logging.basicConfig(level=logging.WARNING)

description = "Sintesis Suara (TTS)"


class TTSPerformanceTester:
    def __init__(self, config):
        self.config = config
        self.test_sentences = self.config.get("module_test", {}).get(
            "test_sentences",
            [
                ", , ; ",
                ", , , ; , . , , ",
                ", , , . , . ",
            ],
        )
        self.results = {}

    async def _test_tts(self, tts_name: str, config: Dict) -> Dict:
        """TTS"""
        try:
            token_fields = ["access_token", "api_key", "token"]
            if any(
                field in config
                and any(x in config[field] for x in ["", "placeholder"])
                for field in token_fields
            ):
                print(f"TTS {tts_name} belum dikonfigurasiaccess_token/api_key, ")
                return {"name": tts_name, "errors": 1}

            module_type = config.get("type", tts_name)
            tts = create_tts_instance(module_type, config, delete_audio_file=True)

            # mock conn , TTS self.conn.sample_rate None
            class MockConn:
                sample_rate = 16000
                audio_format = "pcm"
                stop_event = threading.Event()  # Event 
                client_abort = False
                headers = {}
            tts.conn = MockConn()

            # mock opus_encoder, TTS self.opus_encoder None
            class MockOpusEncoder:
                pass
            if not hasattr(tts, 'opus_encoder') or tts.opus_encoder is None:
                tts.opus_encoder = MockOpusEncoder()

            print(f" TTS: {tts_name}")

            # Koneksi
            tmp_file = tts.generate_filename()
            await tts.text_to_speak("Koneksi", tmp_file)

            if not tmp_file or not os.path.exists(tmp_file):
                print(f"{tts_name} Koneksi gagal")
                return {"name": tts_name, "errors": 1}

            total_time = 0
            test_count = len(self.test_sentences[:3])

            for i, sentence in enumerate(self.test_sentences[:2], 1):
                start = time.time()
                tmp_file = tts.generate_filename()
                await tts.text_to_speak(sentence, tmp_file)
                duration = time.time() - start
                total_time += duration

                if tmp_file and os.path.exists(tmp_file):
                    print(f"{tts_name} [{i}/{test_count}] Berhasil")
                else:
                    print(f"{tts_name} [{i}/{test_count}] Gagal")
                    return {"name": tts_name, "errors": 1}

            return {
                "name": tts_name,
                "avg_time": total_time / test_count,
                "errors": 0,
            }

        except Exception as e:
            print(f"{tts_name} Gagal: {str(e)}")
            return {"name": tts_name, "errors": 1}

    def _print_results(self):
        """Hasil"""
        if not self.results:
            print("TTSHasil")
            return

        headers = ["TTS", "Durasi()", "", "Status"]
        table_data = []

        # Data
        valid_results = []
        error_results = []

        for name, data in self.results.items():
            if data["errors"] == 0:
                # Hasil
                avg_time = f"{data['avg_time']:.3f}"
                test_count = len(self.test_sentences[:3])
                status = "✅ "
                
                # Simpan
                valid_results.append({
                    "name": name,
                    "avg_time": avg_time,
                    "test_count": test_count,
                    "status": status,
                    "sort_key": data['avg_time']
                })
            else:
                # KesalahanHasil
                avg_time = "-"
                test_count = "0/3"
                
                # DefaultKesalahanTipeKesalahan
                error_type = "Kesalahan"
                status = f"❌ {error_type}"
                
                error_results.append([name, avg_time, test_count, status])

        # Durasi
        valid_results.sort(key=lambda x: x["sort_key"])

        # HasilData
        for result in valid_results:
            table_data.append([
                result["name"],
                result["avg_time"],
                result["test_count"],
                result["status"]
            ])

        # KesalahanHasilData
        table_data.extend(error_results)

        print("\nTTSHasil:")
        print(
            tabulate(
                table_data,
                headers=headers,
                tablefmt="grid",
                colalign=("left", "right", "right", "left"),
            )
        )
        print("\n:")
        print("- Habis waktu: PermintaanWaktu10")
        print("- KesalahanProses: KoneksiHabis waktuKesalahan")
        print("- : Durasi")

    async def run(self):
        """"""
        print("TTS...")

        if not self.config.get("TTS"):
            print("File KonfigurasiTTSKonfigurasi")
            return

        # TTSKonfigurasi
        tasks = []
        for tts_name, config in self.config.get("TTS", {}).items():
            tasks.append(self._test_tts(tts_name, config))

        # 
        results = await asyncio.gather(*tasks)

        # SimpanHasil, Kesalahan
        for result in results:
            self.results[result["name"]] = result

        # Hasil
        self._print_results()


# performance_tester.py
async def main():
    config = await load_config()
    tester = TTSPerformanceTester(config)
    await tester.run()


if __name__ == "__main__":
    asyncio.run(main())
