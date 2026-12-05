import time
import json
import asyncio
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from core.connection import ConnectionHandler
from core.utils.util import audio_to_data
from core.handle.abortHandle import handleAbortMessage
from core.handle.intentHandler import handle_user_intent
from core.utils.output_counter import check_device_output_limit
from core.handle.sendAudioHandle import send_stt_message, SentenceType

TAG = __name__


async def handleAudioMessage(conn: "ConnectionHandler", pcm_frame):
    # 
    have_voice = conn.vad.is_vad(conn, pcm_frame)
    # Perangkat, VAD
    if hasattr(conn, "just_woken_up") and conn.just_woken_up:
        have_voice = False
        # VAD
        if not hasattr(conn, "vad_resume_task") or conn.vad_resume_task.done():
            conn.vad_resume_task = asyncio.create_task(resume_vad_detection(conn))
        return
    # AEC
    if conn.client_aec and have_voice:
        if conn.client_is_speaking and conn.client_listen_mode != "manual":
            await handleAbortMessage(conn)
    # PerangkatWaktu, say goodbye
    await no_voice_close_connect(conn, have_voice)
    # TerimaAudio
    await conn.asr.receive_audio(conn, pcm_frame, have_voice)


async def resume_vad_detection(conn: "ConnectionHandler"):
    # 2VAD
    await asyncio.sleep(2)
    conn.just_woken_up = False


async def startToChat(conn: "ConnectionHandler", text, speaker=None):
    """speaker: , . """
    # JSONFormat()
    speaker_name = None
    actual_text = text

    try:
        # UraiJSONFormat
        if text.strip().startswith("{") and text.strip().endswith("}"):
            data = json.loads(text)
            if "speaker" in data and "content" in data:
                speaker_name = data["speaker"]
                actual_content = data["content"]
                conn.logger.bind(tag=TAG).info(f"Urai: {speaker_name}")

                # {"speaker":...} JSON, ; 
                # Teks, 
                if speaker_name not in conn.introduced_speakers:
                    conn.introduced_speakers.add(speaker_name)
                    actual_text = text
                else:
                    actual_text = actual_content
            elif "content" in data:
                # FunASR {"content","language","emotion"}: LLM, 
                # JSON 
                actual_text = data["content"]
    except (json.JSONDecodeError, KeyError):
        # UraiGagal, Teks
        pass

    # ; speaker , Koneksi
    conn.current_speaker = speaker_name

    if conn.need_bind:
        await check_bind_device(conn)
        return

    # 
    if conn.max_output_size > 0:
        if check_device_output_limit(
            conn.headers.get("device-id"), conn.max_output_size
        ):
            await max_out_size(conn)
            return

    # manual sedang 
    if conn.client_is_speaking and conn.client_listen_mode != "manual":
        await handleAbortMessage(conn)

    # , Teks
    intent_handled = await handle_user_intent(conn, actual_text, speaker=speaker)

    if intent_handled:
        # Proses, 
        return

    # Proses, , Teks
    await send_stt_message(conn, actual_text)

    # 
    conn.client_abort = False

    conn.executor.submit(conn.chat, actual_text, depth=0, speaker=speaker)


async def no_voice_close_connect(conn: "ConnectionHandler", have_voice):
    if have_voice:
        conn.last_activity_time = time.time() * 1000
        return
    # InisialisasiWaktuHabis waktu
    if conn.last_activity_time > 0.0:
        no_voice_time = time.time() * 1000 - conn.last_activity_time
        close_connection_no_voice_time = int(
            conn.config.get("close_connection_no_voice_time", 120)
        )
        if (
            not conn.close_after_chat
            and no_voice_time > 1000 * close_connection_no_voice_time
        ):
            conn.close_after_chat = True
            conn.client_abort = False
            end_prompt = conn.config.get("end_prompt", {})
            if end_prompt and end_prompt.get("enable", True) is False:
                conn.logger.bind(tag=TAG).info(", Kirim")
                await conn.close()
                return
            prompt = end_prompt.get("prompt")
            if not prompt:
                prompt = "Silakan ```Waktu```, , . !"
            await startToChat(conn, prompt)


async def max_out_size(conn: "ConnectionHandler"):
    # 
    conn.client_abort = False
    text = ", , , !, !"
    await send_stt_message(conn, text)
    file_path = "config/assets/max_output_size.wav"
    opus_packets = await audio_to_data(file_path)
    conn.tts.tts_audio_queue.put((SentenceType.LAST, opus_packets, text))
    conn.close_after_chat = True


async def check_bind_device(conn: "ConnectionHandler"):
    if conn.bind_code:
        # bind_code6
        if len(conn.bind_code) != 6:
            conn.logger.bind(tag=TAG).error(f"tidak validFormat: {conn.bind_code}")
            text = "FormatKesalahan, Silakan Konfigurasi. "
            await send_stt_message(conn, text)
            return

        text = f"Silakan Masuk, {conn.bind_code}, Perangkat. "
        await send_stt_message(conn, text)

        # 
        music_path = "config/assets/bind_code.wav"
        opus_packets = await audio_to_data(music_path)
        conn.tts.tts_audio_queue.put((SentenceType.FIRST, opus_packets, text))

        # 
        for i in range(6):  # 6
            try:
                digit = conn.bind_code[i]
                num_path = f"config/assets/bind_code/{digit}.wav"
                num_packets = await audio_to_data(num_path)
                conn.tts.tts_audio_queue.put((SentenceType.MIDDLE, num_packets, None))
            except Exception as e:
                conn.logger.bind(tag=TAG).error(f"AudioGagal: {e}")
                continue
        conn.tts.tts_audio_queue.put((SentenceType.LAST, [], None))
    else:
        # 
        conn.client_abort = False
        text = f"Perangkat, Silakan Konfigurasi OTAAlamat, . "
        await send_stt_message(conn, text)
        music_path = "config/assets/bind_not_found.wav"
        opus_packets = await audio_to_data(music_path)
        conn.tts.tts_audio_queue.put((SentenceType.LAST, opus_packets, text))
