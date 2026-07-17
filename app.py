import streamlit as st
from transformers import pipeline
from PIL import Image
import tempfile
import os

st.set_page_config(
    page_title="AI Playground",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Multi-Modal AI Playground")
st.markdown("Built using Streamlit + Hugging Face Transformers")

# CACHE MODEL LOADING
@st.cache_resource
def load_pipeline(task_name):

    if task_name == "Sentiment Analysis":
        return pipeline(
            "sentiment-analysis",
            model="distilbert-base-uncased-finetuned-sst-2-english"
        )

    elif task_name == "Text Generation":
        return pipeline(
            "text-generation",
            model="distilgpt2"   # lightweight and faster
        )

    elif task_name == "Image Classification":
        return pipeline(
            "image-classification",
            model="google/vit-base-patch16-224"
        )

    elif task_name == "Speech Recognition":
        return pipeline(
            "automatic-speech-recognition",
            model="openai/whisper-tiny"  # faster model
        )
# SIDEBAR
task = st.sidebar.selectbox(
    "Choose AI Task",
    [
        "Sentiment Analysis",
        "Text Generation",
        "Image Classification",
        "Speech Recognition"
    ]
)

st.sidebar.success(f"Selected: {task}")

# Load model
with st.spinner("Loading AI Model..."):
    current_pipeline = load_pipeline(task)

# SENTIMENT ANALYSIS
if task == "Sentiment Analysis":

    st.subheader("📝 Sentiment Analysis")

    text = st.text_area(
        "Enter text",
        "I love Artificial Intelligence!"
    )

    if st.button("Analyze"):

        with st.spinner("Analyzing..."):

            result = current_pipeline(text)[0]

            st.success("Analysis Complete")

            st.write("### Result")
            st.write(f"Sentiment: **{result['label']}**")
            st.write(f"Confidence: **{result['score']:.4f}**")

# TEXT GENERATION
elif task == "Text Generation":

    st.subheader("✍️ Text Generation")

    prompt = st.text_area(
        "Enter prompt",
        "Once upon a time"
    )

    max_tokens = st.slider(
        "Max Length",
        20,
        150,
        60
    )

    if st.button("Generate"):

        with st.spinner("Generating text..."):

            result = current_pipeline(
                prompt,
                max_length=max_tokens,
                num_return_sequences=1
            )

            generated_text = result[0]["generated_text"]

            st.success("Generation Complete")

            st.write("### Generated Text")
            st.write(generated_text)

# IMAGE CLASSIFICATION
elif task == "Image Classification":

    st.subheader("🖼️ Image Classification")

    uploaded_file = st.file_uploader(
        "Upload an image",
        type=["png", "jpg", "jpeg"]
    )

    if uploaded_file:

        image = Image.open(uploaded_file)

        st.image(image, caption="Uploaded Image", width=300)

        if st.button("Classify Image"):

            with st.spinner("Classifying..."):

                results = current_pipeline(image)

                st.success("Classification Complete")

                st.write("### Top Predictions")

                for result in results[:5]:
                    st.write(
                        f"**{result['label']}** : {result['score']:.4f}"
                    )

# SPEECH RECOGNITION
elif task == "Speech Recognition":

    st.subheader("🎤 Speech Recognition")

    uploaded_audio = st.file_uploader(
        "Upload audio",
        type=["mp3", "wav", "m4a"]
    )

    if uploaded_audio:

        st.audio(uploaded_audio)

        if st.button("Transcribe Audio"):

            with st.spinner("Transcribing audio..."):

                # Save temp audio file
                with tempfile.NamedTemporaryFile(delete=False) as tmp_file:
                    tmp_file.write(uploaded_audio.read())
                    temp_audio_path = tmp_file.name

                result = current_pipeline(temp_audio_path)

                st.success("Transcription Complete")

                st.write("### Transcribed Text")
                st.write(result["text"])

                os.remove(temp_audio_path)
# FOOTER
st.markdown("---
st.markdown("Made with ❤️ using Streamlit and Hugging Face")