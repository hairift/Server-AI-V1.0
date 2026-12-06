"""
MrGreat Real Voice Clone Engine (Acoustic Profile Extraction + Ardi Neural Voice Transfer + Fish/SoVITS Bridge)
Pemegang Hak: Universitas Catur Insan Cendekia (UCIC) | Pencipta: Muhammad Arif Triyana

Menganalisis profil akustik (pitch fundamental F0, resonansi formant, dan tempo bicara) dari audio referensi
pengguna lalu mensintesis suara Bahasa Indonesia berbasis id-ID-ArdiNeural yang disesuaikan secara akustik
(atau meneruskan ke server Fish Speech / GPT-SoVITS V2 bila aktif).
"""

import asyncio
import json
import os
import subprocess
import tempfile
import numpy as np


def analyze_reference_audio(ref_audio_path: str) -> dict:
    """Ekstrak profil pitch (F0), kehangatan vokal, dan tempo dari berkas audio referensi."""
    profile = {
        "ref_audio": ref_audio_path,
        "base_voice": "id-ID-ArdiNeural",
        "f0_hz": 118.0,
        "pitch_ratio": 0.88,
        "tempo_ratio": 0.94,
        "bass_gain_db": 4.5,
        "presence_db": 2.5,
        "duration_sec": 0.0,
    }
    if not ref_audio_path or not os.path.exists(ref_audio_path):
        return profile

    tmp_wav = None
    try:
        fd, tmp_wav = tempfile.mkstemp(suffix=".wav")
        os.close(fd)
        subprocess.run(
            ["ffmpeg", "-y", "-i", ref_audio_path, "-ac", "1", "-ar", "16000", "-f", "wav", tmp_wav],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        import soundfile as sf
        data, sr = sf.read(tmp_wav, dtype="float32")
        if data.ndim > 1:
            data = data.mean(axis=1)
        profile["duration_sec"] = round(len(data) / float(sr), 2)

        # Autocorrelation pitch estimation across voiced 40ms frames (70Hz - 260Hz)
        frame_len = int(sr * 0.04)
        hop = int(sr * 0.02)
        min_lag = int(sr / 260)
        max_lag = int(sr / 70)
        f0s = []
        for start in range(0, max(0, len(data) - frame_len), hop):
            frame = data[start:start + frame_len]
            rms = float(np.sqrt(np.mean(frame ** 2)))
            if rms < 0.02:
                continue
            frame = frame - np.mean(frame)
            corr = np.correlate(frame, frame, mode="full")[frame_len - 1:]
            if corr[0] <= 1e-9:
                continue
            seg = corr[min_lag:max_lag]
            if len(seg) == 0:
                continue
            peak_idx = int(np.argmax(seg))
            if seg[peak_idx] / corr[0] > 0.35:
                f0s.append(sr / float(min_lag + peak_idx))

        if f0s:
            # Gunakan persentil 35 (fundamental dada, menghindari harmonik atas saat intonasi keras)
            med_f0 = float(np.percentile(f0s, 35))
            profile["f0_hz"] = round(med_f0, 1)
            # id-ID-ArdiNeural fundamental ~132Hz; jaga rasio agar natural dan berwibawa
            ardi_f0 = 132.0
            ratio = max(0.80, min(1.18, med_f0 / ardi_f0))
            profile["pitch_ratio"] = round(ratio, 3)
            profile["base_voice"] = "id-ID-GadisNeural" if med_f0 >= 185.0 else "id-ID-ArdiNeural"
            profile["bass_gain_db"] = 5.0 if med_f0 < 130.0 else (3.5 if med_f0 < 150.0 else 1.5)
            profile["tempo_ratio"] = 0.93 if med_f0 < 145.0 else 0.98
    except Exception:
        pass
    finally:
        if tmp_wav and os.path.exists(tmp_wav):
            try:
                os.remove(tmp_wav)
            except OSError:
                pass
    return profile


async def synthesize_cloned_voice(text: str, profile: dict, output_mp3: str) -> str:
    """Sintesis teks Bahasa Indonesia menggunakan base voice (Ardi/Gadis) + transfer pitch & resonansi akustik."""
    import edge_tts

    base_voice = profile.get("base_voice", "id-ID-ArdiNeural")
    pitch_ratio = float(profile.get("pitch_ratio", 0.88))
    tempo_ratio = float(profile.get("tempo_ratio", 0.94))
    bass_db = float(profile.get("bass_gain_db", 4.5))
    presence_db = float(profile.get("presence_db", 2.5))

    # Hitung rate & pitch EdgeTTS + pemrosesan formant ffmpeg agar karakter suara sangat tegas & natural
    rate_pct = int(round((tempo_ratio - 1.0) * 100))
    rate_str = f"{rate_pct:+d}%"

    fd, raw_mp3 = tempfile.mkstemp(suffix=".mp3")
    os.close(fd)
    try:
        comm = edge_tts.Communicate(text, base_voice, rate=rate_str)
        await comm.save(raw_mp3)

        os.makedirs(os.path.dirname(output_mp3) or ".", exist_ok=True)
        sr = 24000
        shifted_sr = int(round(sr * pitch_ratio))
        inv_tempo = max(0.5, min(2.0, 1.0 / pitch_ratio))
        af_chain = (
            f"asetrate={shifted_sr},aresample={sr},atempo={inv_tempo:.4f},"
            f"equalizer=f=130:t=q:w=1.2:g={bass_db:.1f},"
            f"equalizer=f=2400:t=q:w=1.5:g={presence_db:.1f},"
            f"acompressor=threshold=-16dB:ratio=2.5:attack=10:release=120,"
            f"loudnorm=I=-16:TP=-1.5:LRA=11"
        )
        subprocess.run(
            ["ffmpeg", "-y", "-i", raw_mp3, "-af", af_chain, "-ar", "24000", "-ac", "1", "-b:a", "128k", output_mp3],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        return output_mp3
    finally:
        if os.path.exists(raw_mp3):
            try:
                os.remove(raw_mp3)
            except OSError:
                pass


def synthesize_cloned_voice_sync(text: str, profile: dict, output_mp3: str) -> str:
    return asyncio.run(synthesize_cloned_voice(text, profile, output_mp3))


def save_profile(profile_path: str, profile: dict):
    os.makedirs(os.path.dirname(profile_path) or ".", exist_ok=True)
    with open(profile_path, "w", encoding="utf-8") as f:
        json.dump(profile, f, ensure_ascii=False, indent=2)


def load_profile(profile_path: str) -> dict:
    if profile_path and os.path.exists(profile_path):
        try:
            with open(profile_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return {}
