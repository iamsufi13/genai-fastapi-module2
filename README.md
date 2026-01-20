# GenAI FastAPI Backend 🚀

A **production-style Generative AI backend** built using **FastAPI**, designed for learning, portfolio, and resume use.

This project acts as **Module-1 (AI Service)** in a microservice architecture, where:

- **Python / FastAPI** handles AI, RAG, Vector DB, image-to-text
- **Java Spring Boot (Module-2)** will orchestrate business logic and authentication

---

## ✨ Features

- 🤖 **Text Generation** (Hugging Face Router)
- 💬 **Support Chat Generation** (specialized prompt handling)
- 🧠 **Vector Database (FAISS)** for semantic search
- 🔎 **RAG (Retrieval Augmented Generation)**
- 🖼️ **Image → Text (Captioning)** using local BLIP model
- 🚦 **IP-based Rate Limiting**
- 🔁 **Retry with Exponential Backoff**
- 🛡️ **Risky Prompt Detection**
- 📊 **Token Usage Tracking**
- 🧾 **File + Console Logging**
- 🩺 **Health Check Endpoint**

---

## 🛠️ Tech Stack

- Python 3.10+
- FastAPI
- Uvicorn
- Hugging Face Router API
- FAISS (Vector DB)
- Sentence Transformers
- Transformers (BLIP Image Captioning)
- PyTorch
- Pillow

---

## 📁 Project Structure

```
Module-1/
│
├── app/
│   ├── main.py            # FastAPI entry point
│   ├── api.py             # API routes
│   │
│   ├── core/
│   │   ├── settings.py    # Environment config
│   │   ├── logger.py      # Logging setup
│   │   └── rate_limiter.py
│   │
│   ├── services/
│   │   ├── hf_client.py           # Text + Support chat + RAG logic
│   │   ├── vector_store.py        # FAISS vector DB
│   │   └── image_to_text_local.py # BLIP image captioning
│   │
│   ├── logs/
│   │   └── app.log
│   │
│   └── metrics/
│       └── token_usage.json
│
├── .env
├── requirements.txt
└── README.md
```

---

## ⚙️ How to Run the Application (Step-by-Step)

### 1️⃣ Clone the Repository

```bash
git clone <your-repo-url>
cd Module-1
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
```

---

### 3️⃣ Activate Virtual Environment

**Windows (PowerShell)**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

You should see:

```
(venv)
```

---

### 4️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 5️⃣ Environment Variables

Create a `.env` file in the root:

```env
HF_API_KEY=hf_your_token_here
MODEL_NAME=meta-llama/Meta-Llama-3-8B-Instruct
MAX_TOKENS=100000
```

---

### 6️⃣ Start the Application

⚠️ **Do NOT run `python main.py`**

Correct command:

```bash
uvicorn app.main:app --reload
```

If successful, you will see:

```
Uvicorn running on http://127.0.0.1:8000
```

---

## 🌐 Access API Documentation

Open in browser:

```
http://127.0.0.1:8000/docs
```

---

## 📡 API Endpoints

### 🔹 Generate Text (RAG Enabled)

**POST** `/generate`

```json
{
  "prompt": "Explain machine learning in simple words"
}
```

---

### 🔹 Generate Support Chat

**POST** `/generate-customer-support`

```json
{
  "prompt": "How can I reset my password?"
}
```

---

### 🔹 Add Text to Vector DB

**POST** `/vector/add`

```json
{
  "text": "FastAPI is a modern Python framework"
}
```

---

### 🔹 Search Vector DB

**POST** `/vector/search`

```json
{
  "query": "What is FastAPI?"
}
```

---

### 🔹 Image to Text (Local)

**POST** `/image-to-text`
Upload image file (PNG/JPG)

---

### 🔹 Token Usage

**GET** `/tokens`

---

### 🔹 Health Check

**GET** `/health`

{
"status": "ok",
"timestamp": "2026-01-07T08:30:00Z"
}

---

## 🧠 Vector DB + RAG Flow

1. User sends prompt
2. Vector DB searched for semantic context
3. Context injected into prompt
4. LLM generates response
5. New Q&A stored back into vector DB

This enables **self-learning behavior**.

---

## 🔗 Integration with Module-2 (Java)

This service is designed to be consumed by **Spring Boot** via REST:

- Java calls `/generate`
- Java calls `/generate-customer-support`
- Java does NOT handle AI logic

---
