import time
import asyncio
from collections import deque
from config.logger import setup_logging

TAG = __name__
logger = setup_logging()


class AudioRateController:
    """
 Audio - 60msAudioKirim
 Waktu
 """

    def __init__(self, frame_duration=60, send_delay=0):
        """
 Args:
 frame_duration: Audio(), Default60ms
 send_delay: Kirim(). 
 0 = frame_duration ; 
 >0 = send_delay (Thread, )
 """
        # (): send_delay > 0 Konfigurasi, frame_duration
        self.interval_ms = send_delay if send_delay > 0 else frame_duration
        self.queue = deque()
        self.play_position = 0  # ()
        self.start_timestamp = None  # Waktu(, Ubah)
        self.pending_send_task = None
        self.logger = logger
        self.queue_empty_event = asyncio.Event()  # Antrean
        self.queue_empty_event.set()  # Status
        self.queue_has_data_event = asyncio.Event()  # AntreanData
        self._last_queue_empty_time = 0  # AntreanWaktu()

    def reset(self):
        """Status"""
        if self.pending_send_task and not self.pending_send_task.done():
            self.pending_send_task.cancel()
            # Tugas, Tugas, 

        self.queue.clear()
        self.play_position = 0
        self.start_timestamp = None  # Audio
        self._last_queue_empty_time = 0  # Waktu
        # Proses
        self.queue_empty_event.set()
        self.queue_has_data_event.clear()

    def add_audio(self, opus_packet):
        """AudioAntrean"""
        # Antrean, WaktuWaktu
        # , Audio
        # (<1), , 
        if len(self.queue) == 0 and self.play_position > 0:
            elapsed_since_empty = (time.monotonic() - self._last_queue_empty_time) * 1000
            # 1, ""
            if elapsed_since_empty >= self.interval_ms:
                self.start_timestamp = time.monotonic() - (self.play_position / 1000)
                self.logger.bind(tag=TAG).debug(
                    f"Antrean, Waktu, : {self.play_position}ms, : {elapsed_since_empty:.0f}ms"
                )

        self.queue.append(("audio", opus_packet))
        # Proses
        self.queue_empty_event.clear()
        self.queue_has_data_event.set()

    def add_message(self, message_callback):
        """
 PesanAntrean(Kirim, Waktu)

 Args:
 message_callback: PesanKirim async def()
 """
        if len(self.queue) == 0 and self.play_position > 0:
            elapsed_since_empty = (time.monotonic() - self._last_queue_empty_time) * 1000
            if elapsed_since_empty >= self.interval_ms:
                self.start_timestamp = time.monotonic() - (self.play_position / 1000)
                self.logger.bind(tag=TAG).debug(
                    f"Antrean, Waktu, : {self.play_position}ms, : {elapsed_since_empty:.0f}ms"
                )

        self.queue.append(("message", message_callback))
        # Proses
        self.queue_empty_event.clear()
        self.queue_has_data_event.set()

    def _get_elapsed_ms(self):
        """AmbilWaktu()"""
        if self.start_timestamp is None:
            return 0
        return (time.monotonic() - self.start_timestamp) * 1000

    async def check_queue(self, send_audio_callback):
        """
 AntreanKirimAudio/Pesan

 Args:
 send_audio_callback: KirimAudio async def(opus_packet)
 """
        while self.queue:
            item = self.queue[0]
            item_type = item[0]

            if item_type == "message":
                # PesanTipe: Kirim, Waktu
                _, message_callback = item
                self.queue.popleft()
                try:
                    await message_callback()
                except Exception as e:
                    self.logger.bind(tag=TAG).error(f"KirimPesanGagal: {e}")
                    raise

            elif item_type == "audio":
                if self.start_timestamp is None:
                    self.start_timestamp = time.monotonic()

                _, opus_packet = item

                # Waktu
                while True:
                    # Waktu
                    elapsed_ms = self._get_elapsed_ms()
                    output_ms = self.play_position

                    if elapsed_ms < output_ms:
                        # KirimWaktu, 
                        wait_ms = output_ms - elapsed_ms

                        # ()
                        try:
                            await asyncio.sleep(wait_ms / 1000)
                        except asyncio.CancelledError:
                            self.logger.bind(tag=TAG).debug("AudioKirimTugas")
                            raise
                        # Waktu( while True)
                    else:
                        # Waktu, 
                        break

                # Waktu, AntreanKirim
                self.queue.popleft()
                self.play_position += self.interval_ms
                try:
                    await send_audio_callback(opus_packet)
                except Exception as e:
                    self.logger.bind(tag=TAG).error(f"KirimAudioGagal: {e}")
                    raise

        # AntreanProses
        self.queue_empty_event.set()
        self.queue_has_data_event.clear()
        self._last_queue_empty_time = time.monotonic()  # AntreanWaktu

    def start_sending(self, send_audio_callback):
        """
 MulaiKirimTugas

 Args:
 send_audio_callback: KirimAudio

 Returns:
 asyncio.Task: KirimTugas
 """

        async def _send_loop():
            try:
                while True:
                    # AntreanData, CPU
                    await self.queue_has_data_event.wait()

                    await self.check_queue(send_audio_callback)
            except asyncio.CancelledError:
                self.logger.bind(tag=TAG).debug("AudioKirimHentikan")
            except Exception as e:
                self.logger.bind(tag=TAG).error(f"AudioKirimPengecualian: {e}")

        self.pending_send_task = asyncio.create_task(_send_loop())
        return self.pending_send_task

    def stop_sending(self):
        """HentikanKirimTugas"""
        if self.pending_send_task and not self.pending_send_task.done():
            self.pending_send_task.cancel()
            self.logger.bind(tag=TAG).debug("AudioKirimTugas")
