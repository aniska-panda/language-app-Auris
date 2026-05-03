import gradio as gr
from modules.detect_language import detect_language
from modules.translate_text import translate_text
from modules.sentiment_analysis import analyze_sentiment
from modules.speech_to_text import speech_to_text
from modules.text_to_speech import text_to_speech

# Text tools
def process_text(text, target_lang):
    lang = detect_language(text)
    translated = translate_text(text, target_lang)
    sentiment = analyze_sentiment(text)
    return lang, translated, sentiment

# STT wrapper
def process_speech(audio_file):
    return speech_to_text(audio_file)

# TTS wrapper
def process_tts(text):
    return text_to_speech(text)

# Gradio Interface
with gr.Blocks() as demo:
    gr.Markdown("## 🌍 Language App")

    with gr.Tab("Text Analysis"):
        inp = gr.Textbox(label="Enter text")
        lang_out = gr.Textbox(label="Detected Language")
        trans_out = gr.Textbox(label="Translated Text")
        sent_out = gr.Textbox(label="Sentiment")
        target = gr.Textbox(label="Target Language (e.g. en, hi, fr)", value="en")
        btn = gr.Button("Process")
        btn.click(process_text, [inp, target], [lang_out, trans_out, sent_out])

    with gr.Tab("Speech to Text"):
        audio_in = gr.Audio(sources=["microphone"], type="filepath")
        stt_out = gr.Textbox(label="Transcribed Text")
        btn2 = gr.Button("Convert Speech")
        btn2.click(process_speech, [audio_in], [stt_out])

    with gr.Tab("Text to Speech"):
        tts_in = gr.Textbox(label="Enter text to speak")
        audio_out = gr.Audio(label="Generated Speech")
        btn3 = gr.Button("Speak")
        btn3.click(process_tts, [tts_in], [audio_out])

demo.launch()