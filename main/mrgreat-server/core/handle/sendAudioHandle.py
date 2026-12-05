import json
import time
import asyncio
import opuslib_next
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from core.connection import ConnectionHandler
from core.utils import textUtils
from core.utils.util import audio_to_data
from core.providers.tts.dto.dto import SentenceType
from core.utils.audioRateController import AudioRateController

TAG = __name__
AUDIO_FRAME_DURATION = 60  # Audio(), Opus 60ms/
PRE_BUFFER_COUNT = 2  # Kirim, Waktu


async def sendAudioMessage(conn: "ConnectionHandler", sentenceType, audios, text, sentence_id=None):
    # Audio
    if sentence_id is not None and sentence_id != conn.sentence_id:
        return

    if conn.tts.tts_audio_first_sentence:
        conn.logger.bind(tag=TAG).info(f"Kirim: {text}")
        conn.tts.tts_audio_first_sentence = False

    if sentenceType == SentenceType.FIRST:
        # PesanAntrean, Kirim
        if (
            hasattr(conn, "audio_rate_controller")
            and conn.audio_rate_controller
            and getattr(conn, "audio_flow_control", {}).get("sentence_id")
            == conn.sentence_id
        ):
            conn.audio_rate_controller.add_message(
                lambda: send_tts_message(conn, "sentence_start", text)
            )
        else:
            # Inisialisasi, Kirim
            await send_tts_message(conn, "sentence_start", text)

    await sendAudio(conn, audios)
    # KirimPesan
    if sentenceType is not SentenceType.MIDDLE:
        conn.logger.bind(tag=TAG).info(f"KirimAudioPesan: {sentenceType}, {text}")

    # KirimPesan(Teks)
    # speakingStatus
    if not conn.calling and sentenceType == SentenceType.LAST:
        await send_tts_message(conn, "stop", None)
        if conn.close_after_chat:
            await conn.close()


async def _wait_for_audio_completion(conn: "ConnectionHandler"):
    """
 AudioAntrean

 Args:
 conn: Koneksi
 """
    if hasattr(conn, "audio_rate_controller") and conn.audio_rate_controller:
        rate_controller = conn.audio_rate_controller
        send_delay_ms = conn.config.get("tts_audio_send_delay", 0)
        conn.logger.bind(tag=TAG).debug(
            f"AudioKirim, Antrean {len(rate_controller.queue)} "
        )
        await rate_controller.queue_empty_event.wait()

        if send_delay_ms > 0:
            # : Klien
            playback_time = 2 * rate_controller.interval_ms / 1000.0
        else:
            # Default: N , 
            playback_time = (PRE_BUFFER_COUNT + 2) * rate_controller.interval_ms / 1000.0
        await asyncio.sleep(playback_time)

        conn.logger.bind(tag=TAG).debug("AudioKirim")


async def _send_to_mqtt_gateway(
    conn: "ConnectionHandler", opus_packet, timestamp, sequence
):
    """
 Kirim16opusDatamqtt_gateway, CacheAudioAECProses
 Args:
 conn: Koneksi
 opus_packet: opusData
 timestamp: Waktu
 sequence: 
 """
    # AktifAEC, CachePCMDataAECProses
    if conn.client_aec and timestamp > 0:
        if not hasattr(conn, "aec_audio_cache"):
            conn.aec_audio_cache = {}
            conn.aec_audio_cache_time = {}
            conn._send_opus_decoder = opuslib_next.Decoder(16000, 1)
        # opusPCMCache
        pcm_data = conn._send_opus_decoder.decode(bytes(opus_packet), 960)
        conn.aec_audio_cache[timestamp] = bytes(pcm_data)
        conn.aec_audio_cache_time[timestamp] = time.time()

    # opusData16
    header = bytearray(16)
    header[0] = 1  # type
    header[2:4] = len(opus_packet).to_bytes(2, "big")  # payload length
    header[4:8] = sequence.to_bytes(4, "big")  # sequence
    header[8:12] = timestamp.to_bytes(4, "big")  # Waktu
    header[12:16] = len(opus_packet).to_bytes(4, "big")  # opus

    # KirimData
    complete_packet = bytes(header) + opus_packet
    await conn.websocket.send(complete_packet)


async def sendAudio(
    conn: "ConnectionHandler", audios, frame_duration=AUDIO_FRAME_DURATION
):
    """
 KirimAudio, AudioRateController 

 Args:
 conn: Koneksi
 audios: opus(bytes) opusDaftar
 frame_duration: (), DefaultAUDIO_FRAME_DURATION
 """
    if audios is None or len(audios) == 0:
        return

    send_delay_ms = conn.config.get("tts_audio_send_delay", 0)
    is_single_packet = isinstance(audios, bytes)

    # InisialisasiAmbil RateController
    rate_controller, flow_control = _get_or_create_rate_controller(
        conn, frame_duration, is_single_packet, send_delay_ms
    )

    # DaftarProses
    audio_list = [audios] if is_single_packet else audios

    # KirimAudio
    await _send_audio_with_rate_control(
        conn, audio_list, rate_controller, flow_control, send_delay_ms
    )


def _get_or_create_rate_controller(
    conn: "ConnectionHandler", frame_duration, is_single_packet, send_delay_ms=0
):
    """
 AmbilBuat RateController flow_control

 Args:
 conn: Koneksi
 frame_duration: 
 is_single_packet: (True: TTS, False: )
 send_delay_ms: Kirim(). 

 Returns:
 (rate_controller, flow_control)
 """
    # 
    need_reset = False

    if not hasattr(conn, "audio_rate_controller"):
        # tidak ditemukan, Buat
        need_reset = True
    else:
        rate_controller = conn.audio_rate_controller

        # KirimTugasHentikan, 
        if (
            not rate_controller.pending_send_task
            or rate_controller.pending_send_task.done()
        ):
            need_reset = True
        # sentence_id , 
        elif (
            getattr(conn, "audio_flow_control", {}).get("sentence_id")
            != conn.sentence_id
        ):
            need_reset = True

    if need_reset:
        # BuatAmbil rate_controller
        if not hasattr(conn, "audio_rate_controller"):
            conn.audio_rate_controller = AudioRateController(
                frame_duration, send_delay=send_delay_ms
            )
        else:
            conn.audio_rate_controller.reset()

        # Inisialisasi flow_control
        conn.audio_flow_control = {
            "packet_count": 0,
            "sequence": 0,
            "sentence_id": conn.sentence_id,
        }

        # MulaiKirim
        _start_background_sender(
            conn, conn.audio_rate_controller, conn.audio_flow_control
        )

    return conn.audio_rate_controller, conn.audio_flow_control


def _start_background_sender(conn: "ConnectionHandler", rate_controller, flow_control):
    """
 MulaiKirimTugas

 Args:
 conn: Koneksi
 rate_controller: 
 flow_control: Status
 """

    async def send_callback(packet):
        # 
        if conn.client_abort:
            raise asyncio.CancelledError("Klien")

        conn.last_activity_time = time.time() * 1000
        await _do_send_audio(conn, packet, flow_control)

    # start_sending Mulai
    rate_controller.start_sending(send_callback)


async def _send_audio_with_rate_control(
    conn: "ConnectionHandler", audio_list, rate_controller, flow_control, send_delay_ms
):
    """
 rate_controller KirimAudio

 Args:
 conn: Koneksi
 audio_list: AudioDaftar
 rate_controller: 
 flow_control: Status
 send_delay_ms: Kirim(). 
 """
    for packet in audio_list:
        if conn.client_abort:
            return

        conn.last_activity_time = time.time() * 1000

        if send_delay_ms > 0:
            # : send_delay (Tutup)
            rate_controller.add_audio(packet)
        else:
            # Default(60ms/): N , Tugas interval_ms 
            if flow_control["packet_count"] < PRE_BUFFER_COUNT:
                await _do_send_audio(conn, packet, flow_control)
            else:
                rate_controller.add_audio(packet)


async def _do_send_audio(conn: "ConnectionHandler", opus_packet, flow_control):
    """
 AudioKirim
 """
    packet_index = flow_control.get("packet_count", 0)
    sequence = flow_control.get("sequence", 0)

    if conn.conn_from_mqtt_gateway:
        # Waktu()
        start_time = time.time()
        timestamp = int(start_time * 1000) % (2**32)
        await _send_to_mqtt_gateway(conn, opus_packet, timestamp, sequence)
    else:
        # KirimopusData
        await conn.websocket.send(opus_packet)

    # PerbaruiStatus
    flow_control["packet_count"] = packet_index + 1
    flow_control["sequence"] = sequence + 1


async def send_tts_message(conn: "ConnectionHandler", state, text=None):
    """Kirim TTS StatusPesan"""
    if text is None and state == "sentence_start":
        return
    message = {"type": "tts", "state": state, "session_id": conn.session_id}
    if text is not None:
        message["text"] = textUtils.check_emoji(text)

    # TTS
    if state == "stop":
        # Simpan sentence_id, 
        current_sentence_id = conn.sentence_id
        # 
        tts_notify = conn.config.get("enable_stop_tts_notify", False)
        if tts_notify:
            stop_tts_notify_voice = conn.config.get(
                "stop_tts_notify_voice", "config/assets/tts_notify.mp3"
            )
            audios = await audio_to_data(stop_tts_notify_voice, is_opus=True)
            await sendAudio(conn, audios)
        # AudioKirim
        await _wait_for_audio_completion(conn)

        # 
        if current_sentence_id != conn.sentence_id:
            return

        # HentikanAudioKirim(Inisialisasi)
        if hasattr(conn, "audio_rate_controller") and conn.audio_rate_controller:
            conn.audio_rate_controller.stop_sending()
        conn.clearSpeakStatus()

    # KirimPesanKlien
    await conn.websocket.send(json.dumps(message))


async def send_stt_message(conn: "ConnectionHandler", text):
    """Kirim STT StatusPesan"""
    end_prompt_str = conn.config.get("end_prompt", {}).get("prompt")
    if end_prompt_str and end_prompt_str == text:
        await send_tts_message(conn, "start")
        return

    # UraiJSONFormat, Pengguna
    display_text = text
    try:
        # UraiJSONFormat
        if text.strip().startswith("{") and text.strip().endswith("}"):
            parsed_data = json.loads(text)
            if isinstance(parsed_data, dict) and "content" in parsed_data:
                # JSONFormat, content
                display_text = parsed_data["content"]
                # Simpanconn
                if "speaker" in parsed_data:
                    conn.current_speaker = parsed_data["speaker"]
    except (json.JSONDecodeError, TypeError):
        # JSONFormat, Teks
        display_text = text
    stt_text = textUtils.get_string_no_punctuation_or_emoji(display_text)
    await conn.websocket.send(
        json.dumps({"type": "stt", "text": stt_text, "session_id": conn.session_id})
    )
    await send_tts_message(conn, "start")
    # KirimstartPesanKlienStatusStatus, Status
    conn.client_is_speaking = True


async def send_display_message(conn: "ConnectionHandler", text):
    """KirimPesan"""
    message = {
        "type": "stt",
        "text": text,
        "session_id": conn.session_id
    }
    await conn.websocket.send(json.dumps(message))
