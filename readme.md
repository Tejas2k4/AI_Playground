# 🤖 Multi-Modal AI Playground

A web app built with **Streamlit** and **Hugging Face Transformers** that lets you try four different AI tasks in one place: sentiment analysis, text generation, image classification and speech recognition. Pick a task from the sidebar, give it an input, and see the result instantly in your browser.

**Author:** Tejas ([@Tejas2k4](https://github.com/Tejas2k4))

---

## ✨ Features

| Task | What it does | Model used |
|---|---|---|
| 📝 Sentiment Analysis | Tells you if a text is positive or negative, with a confidence score | `distilbert-base-uncased-finetuned-sst-2-english` |
| ✍️ Text Generation | Continues a prompt with AI-written text | `distilgpt2` |
| 🖼️ Image Classification | Predicts what is in an image (top 5 guesses) | `google/vit-base-patch16-224` |
| 🎤 Speech Recognition | Converts an audio file into text | `openai/whisper-tiny` |

Other highlights:

- Clean sidebar navigation between tasks
- Models are cached with `st.cache_resource`, so each one loads only once per session
- Lightweight models chosen for faster performance on ordinary laptops
- Loading and processing spinners for clear feedback

---

## 📋 Requirements

- Python 3.9 or higher
- An internet connection on first run (models are downloaded automatically from Hugging Face)
- A few GB of free disk space for the downloaded models
- **ffmpeg** (needed for Speech Recognition with mp3/m4a files)

Python packages:

- `streamlit`
- `transformers`
- `torch`
- `pillow`

---

## 🚀 How to Run

1. **Clone the repository**

   ```bash
   git clone https://github.com/Tejas2k4/multi-modal-ai-playground.git
   cd multi-modal-ai-playground
   ```

2. **(Recommended) Create a virtual environment**

   ```bash
   python -m venv venv
   ```

   Activate it:

   ```bash
   # Windows
   venv\Scripts\activate

   # macOS / Linux
   source venv/bin/activate
   ```

3. **Install the dependencies**

   ```bash
   pip install streamlit transformers torch pillow
   ```

4. **Install ffmpeg** (only needed for audio files)

   ```bash
   # Windows (with Chocolatey)
   choco install ffmpeg

   # macOS (with Homebrew)
   brew install ffmpeg

   # Ubuntu / Debian
   sudo apt install ffmpeg
   ```

5. **Start the app**

   ```bash
   streamlit run app.py
   ```

   Your browser will open automatically at `http://localhost:8501`. If it doesn't, open that address manually.

> ⏳ **First run:** each model downloads the first time you select its task, so the initial load can take a minute or two. After that it is cached and much faster.

---

## 📖 User Guide

Use the **"Choose AI Task"** dropdown in the left sidebar to switch between tasks. The selected model loads automatically when you pick a task.

### 📝 Sentiment Analysis

1. Type or paste any text into the box (e.g. `I love Artificial Intelligence!`).
2. Click **Analyze**.
3. You'll see the sentiment (`POSITIVE` or `NEGATIVE`) and a confidence score between 0 and 1. The closer to 1, the more sure the model is.

### ✍️ Text Generation

1. Enter a starting prompt (e.g. `Once upon a time`).
2. Use the **Max Length** slider (20 to 150) to set how long the output can be. The length counts your prompt too.
3. Click **Generate** to see the continued text.
4. Click again for a different result, since the output varies each time.

### 🖼️ Image Classification

1. Click **Upload an image** and choose a `.png`, `.jpg` or `.jpeg` file.
2. A preview of the image appears.
3. Click **Classify Image**.
4. The app shows the **top 5 predictions** with confidence scores.

### 🎤 Speech Recognition

1. Click **Upload audio** and choose an `.mp3`, `.wav` or `.m4a` file.
2. Use the built-in player to check the audio.
3. Click **Transcribe Audio**.
4. The transcribed text appears below. Short, clear recordings work best.

---

## 🗂️ Project Structure

```
multi-modal-ai-playground/
├── app.py        # The Streamlit application
└── README.md     # Project documentation
```

---

## 🛠️ How It Works

1. `load_pipeline(task_name)` creates the right Hugging Face `pipeline` for the chosen task and caches it, so switching back to a task is instant.
2. The sidebar selection decides which section of the page is shown.
3. When you click a button, the input is passed to the pipeline and the result is displayed.
4. For audio, the uploaded file is saved to a temporary file, transcribed, and then deleted.

---

## ⚠️ Known Limitations

- **Speed:** runs on CPU by default, so larger inputs can be slow.
- **Quality:** `distilgpt2` and `whisper-tiny` are small models chosen for speed, so generated text may be repetitive and transcriptions may contain mistakes.
- **Language:** the sentiment and text generation models work best with English.
- **Sentiment output:** only `POSITIVE` and `NEGATIVE` labels are given (no neutral).
- **Audio formats:** mp3 and m4a need ffmpeg installed.
- **Memory:** a model for each task you visit stays cached in memory during the session.

---

## 🔮 Future Improvements

- Add GPU support for faster inference
- Add more tasks (translation, summarization, object detection)
- Let users choose between different models
- Show confidence scores as charts
- Record audio directly from the microphone
- Deploy to Streamlit Community Cloud or Hugging Face Spaces

---

## 🤝 Contributing

Contributions, issues and suggestions are welcome. Fork the repo, create a branch, and open a pull request.

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

⭐ If you found this project helpful, consider giving it a star on GitHub!
