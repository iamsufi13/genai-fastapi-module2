# GenAI FastAPI Backend 🚀

A **production-style Generative AI backend** built using **FastAPI**, designed for learning, portfolio, and resume use.

This project integrates **text generation**, **image-to-text (captioning)**, **rate limiting**, **logging**, **retry mechanisms**, **health checks**, **token tracking**, and **basic safety filtering** with a clean, scalable backend architecture.

---

## ✨ Features

- 🤖 **Text Generation** using Hugging Face Router (chat models)
- 🖼️ **Image → Text (Image Captioning)** using local open-source BLIP model
- 🚦 **IP-based Rate Limiting**
- 🔁 **Retry with Exponential Backoff** for external API calls
- 🛡️ **Risky Prompt Detection** (basic safety guard)
- 📊 **Token Usage Tracking**
- 🧾 **File + Console Logging**
- 🩺 **Health Check Endpoint**
- ⚙️ **Environment-based Configuration**

---

## 🛠️ Tech Stack

- Python 3.10+
- FastAPI
- Uvicorn
- Hugging Face Router API
- Transformers (BLIP Image Captioning)
- PyTorch
- Pillow
- Pydantic
- Logging

---

## 📁 Project Structure

```
genai-fastapi-app/
│
├── app/
│   ├── main.py
│   ├── api.py
│   │
│   ├── core/
│   │   ├── settings.py
│   │   ├── logger.py
│   │   └── rate_limiter.py
│   │
│   ├── services/
│   │   ├── hf_client.py
│   │   └── image_to_text_local.py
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

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone <your-repository-url>
cd genai-fastapi-app
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
```

---

### 3️⃣ Activate Virtual Environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

---

### 4️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root:

```env
HF_API_KEY=hf_your_token_here
MODEL_NAME=meta-llama/Meta-Llama-3-8B-Instruct
MAX_TOKENS=100000
```

---

## ▶️ Run the Application

```bash
uvicorn app.main:app --reload
```

Open Swagger UI:

```
http://127.0.0.1:8000/docs
```

---

## 📡 API Endpoints

### 🔹 Generate Text

**POST** `/generate`

```json
{
  "prompt": "Explain machine learning in simple words"
}
```

---

### 🔹 Image to Text (Captioning)

**POST** `/image-to-text`  
Upload a JPG or PNG image.

```json
{
  "description": "a person standing on a beach holding a surfboard"
}
```

---

### 🔹 Token Usage

**GET** `/tokens`

```json
{
  "used_tokens": 1200,
  "remaining_tokens": 98800
}
```

---

### 🔹 Health Check

**GET** `/health`

```json
{
  "status": "ok",
  "service": "GenAI FastAPI Backend",
  "timestamp": "2025-12-20T10:45:32.123Z"
}
```

---

## 🛡️ Safety & Rate Limiting

- Basic keyword-based **risky prompt filtering**
- IP-based **rate limiting** to prevent abuse
- Graceful failure handling for external services

---

## 🖼️ Image-to-Text Note

Image captioning is implemented **locally using the BLIP model**  
due to current limitations in free Hugging Face Router vision support.

This ensures:

- ✅ 100% reliability
- ✅ No API rate limits
- ✅ Fully free usage

---

## 📜 License

This project is intended for **educational and portfolio purposes**.
