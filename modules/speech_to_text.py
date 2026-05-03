# # import speech_recognition as sr

# # def speech_to_text(audio_file):
# #     recognizer = sr.Recognizer()
# #     with sr.AudioFile(audio_file) as source:
# #         audio = recognizer.record(source)
# #     try:
# #         return recognizer.recognize_google(audio)
# #     except:
# #         return "Speech recognition failed"
# import speech_recognition as sr

# def speech_to_text(audio_file):
#     recognizer = sr.Recognizer()
    
#     # Check if file exists
#     try:
#         with sr.AudioFile(audio_file) as source:
#             audio = recognizer.record(source)
#     except FileNotFoundError:
#         return f"Error: File '{audio_file}' not found."
#     except Exception as e:
#         return f"Error opening audio file: {e}"
    
#     # Try recognition
#     try:
#         text = recognizer.recognize_google(audio)
#         return text
#     except sr.UnknownValueError:
#         return "Google Speech Recognition could not understand audio"
#     except sr.RequestError as e:
#         return f"Could not request results from Google Speech Recognition service; {e}"
#     except Exception as e:
#         return f"Speech recognition failed: {e}"

# # Example usage
# audio_file = "your_audio_file.wav"
# print(speech_to_text(audio_file))
import speech_recognition as sr

def speech_to_text(audio_file):
    recognizer = sr.Recognizer()
    with sr.AudioFile(audio_file) as source:
        audio = recognizer.record(source)
    try:
        return recognizer.recognize_google(audio)
    except:
        return "Speech recognition failed"