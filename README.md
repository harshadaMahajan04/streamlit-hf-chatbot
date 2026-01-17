# 🤖 Streamlit Chatbot using Hugging Face (Open-Source LLM)

This project is a **simple AI chatbot** built using:

* **Streamlit** for UI
* **Hugging Face open-source model**
* **Transformers pipeline**
* Runs fully **locally on CPU** (no OpenAI key required)

---

## 🚀 Features

* Chat-style UI using Streamlit
* Uses **google/flan-t5-small** open-source model
* Lightweight & beginner friendly
* Model caching for faster reloads
* Suitable for **GenAI learning & interviews**

---

## 🛠 Tech Stack

* Python 3.10+
* Streamlit
* Hugging Face Transformers
* Torch

---

## 📁 Project Structure

```
chatbot/
│── app.py
│── requirements.txt
│── README.md
```

---

## 📦 Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/<your-username>/streamlit-hf-chatbot.git
cd streamlit-hf-chatbot
```

### 2️⃣ Create virtual environment (optional but recommended)

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
python -m streamlit run app.py
```

Open in browser:

```
http://localhost:8501
```

---

## 🧠 Model Used

* **google/flan-t5-small**
* Open-source
* Runs on CPU
* Good for demos & learning

---

## ⚠️ Notes

* First run may be slow due to **model download**
* Subsequent runs will be faster (cached)
* No API keys required

---

## 📌 Future Improvements

* Add conversation memory
* Add PDF RAG support
* Use faster local LLMs (Ollama / GGUF)
* Deploy on Streamlit Cloud

---

## 👩‍💻 Author

**Harshada Mahajan**
AI & Data Science Student
Learning GenAI & Full-Stack Development
