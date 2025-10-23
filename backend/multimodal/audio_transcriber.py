import whisperx
def transcribe_audio(file_path):
    model = whisperx.load_model("base")
    result = model.transcribe(file_path)
    return result["text"]
