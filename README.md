# 🌐 LinguaAI Translator

An AI-powered **Multilingual Language Translation Platform** built using **Python, Streamlit, Meta NLLB-200, Hugging Face Transformers, and PyTorch**.

LinguaAI Translator provides local AI-based text translation with multiple language support, automatic language detection, translation history, speech features, and downloadable translation output.

---

## 📌 Project Overview

LinguaAI Translator is an intelligent language translation application designed to make communication across different languages easier.

The application uses Meta's **NLLB-200 Distilled 600M model** to generate translations locally without depending on external translation services during translation.

Built with Streamlit, the platform combines translation, language detection, speech, history, and database functionality in an interactive interface.

---

## ✨ Features

- Modern Premium UI Design
- AI-Powered Translation Using NLLB-200
- Local Model-Based Translation
- Multiple Language Support
- English, Telugu, Hindi, Tamil, French, German, and Spanish
- Source Language Selection
- Target Language Selection
- Automatic Language Detection
- Instant Text Translation
- Translation History
- SQLite Database Integration
- Text-to-Speech Support
- Speech Recognition Support
- Downloadable Translation Output
- Responsive Streamlit Interface

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core Programming Language |
| Streamlit | Web Application Framework |
| Meta NLLB-200 | Multilingual Translation Model |
| Hugging Face Transformers | Model Loading and Inference |
| PyTorch | Deep Learning Framework |
| SentencePiece | Tokenization Support |
| SQLite | Translation History Database |
| SpeechRecognition | Speech Input |
| gTTS | Text-to-Speech |
| HTML/CSS | UI Styling |
| Langdetect | Language Detection |

---

## 🤖 AI Translation Model

This project uses:

**Model:** NLLB-200 Distilled 600M  
**Developer:** Meta AI  
**Framework:** Hugging Face Transformers  
**Inference:** PyTorch  
**Execution:** Local Model Inference

The model is stored locally inside the project:

`models/nllb-200-distilled-600M`

Translation is performed using the selected source and target language codes.

---

## 📂 Project Structure

```text
LinguaAI_Translator/
│
├── assets/
├── audio/
├── downloads/
├── history/
│
├── screenshots/
│   ├── another_language.png
│   ├── english_to_hindi.png
│   ├── english_to_telugu.png
│   ├── home_page.png
│   ├── telugu_to_english.png
│   └── translation_result.png
│
├── models/
│   └── nllb-200-distilled-600M/
│
├── app.py
├── config.py
├── database.py
├── history.py
├── language_detector.py
├── speech.py
├── translator.py
├── utils.py
│
├── README.md
└── requirements.txt
```

---

## 📸 Screenshots

### 🏠 Home Page

![Home Page](screenshots/home_page.png)

---

### 🌐 English → Telugu Translation

![English to Telugu](screenshots/english_to_telugu.png)

---

### 🇮🇳 Telugu → English Translation

![Telugu to English](screenshots/telugu_to_english.png)

---

### 🇮🇳 English → Hindi Translation

![English to Hindi](screenshots/english_to_hindi.png)

---

### 🌍 Another Language Translation

![Another Language](screenshots/another_language.png)

---

### 📱 Translation Result

![Translation Result](screenshots/translation_result.png)

---

## ⚙️ Installation & Setup

### 1. Clone Repository

```bash
git clone https://github.com/Abhigna13/LinguaAI_Translator.git
```

### 2. Navigate to Project Folder

```bash
cd LinguaAI_Translator
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Download the NLLB Model

Download the NLLB-200 Distilled 600M model from Hugging Face and place its files inside:

```text
models/nllb-200-distilled-600M/
```

The application expects the model to be available locally.

### 7. Run Application

```bash
python -m streamlit run app.py
```

### 8. Open Browser

```text
http://localhost:8501
```

---

## 🌍 Supported Languages

The current application configuration includes:

- English
- Telugu
- Hindi
- Tamil
- French
- German
- Spanish

The NLLB-200 model supports many additional languages, but the application currently exposes the languages configured in its language mapping.

---

## 🔄 How It Works

1. Enter the text to translate.
2. Select the source language or use automatic language detection.
3. Select the target language.
4. Click the **Translate** button.
5. The application loads the local NLLB-200 model.
6. The input text is tokenized using the model tokenizer.
7. PyTorch performs model inference.
8. The translated output is displayed.
9. Translation details can be saved in history and downloaded when required.

---

## 📊 Translation Capabilities

- Local AI Text Translation
- Multilingual Translation
- Automatic Language Detection
- Translation History
- Speech Input Support
- Text-to-Speech Output
- Downloadable Translation Results
- Database-Based History Management

---

## 🚀 Future Enhancements

- Voice-to-Text Translation Improvements
- Text-to-Speech Improvements
- Speech-to-Speech Translation
- Advanced Language Detection
- Document Translation
- PDF Translation
- Image Text Translation Using OCR
- Multi-Language Conversation Mode
- AI-Powered Translation Suggestions
- Cloud Deployment

---

## 👨‍💻 Author

**Abhigna Nadupalli**

AI & Data Science Student

Python Developer | AI Enthusiast

---

## ⭐ Support

If you like this project, please consider giving it a **⭐ Star** on GitHub.

