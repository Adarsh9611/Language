from faster_whisper import WhisperModel

# "small" is much more accurate than "tiny" for Indian languages.
# If you have more RAM, you can try "medium" for even better accuracy.
model = WhisperModel("tiny", device="cpu", compute_type="int8")

def transcribe(audio_path, language_code):
    segments, info = model.transcribe(
        audio_path,
        language=language_code,
        beam_size=5       # Better accuracy than the default greedy search
    )

    print(f"[WHISPER] Detected language : '{info.language}'")
    print(f"[WHISPER] Lang probability  : {info.language_probability:.2f}")
    print(f"[WHISPER] Forced language   : '{language_code}'")

    return " ".join([s.text.strip() for s in segments])