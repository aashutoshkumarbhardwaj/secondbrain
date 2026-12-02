---
cssclasses: project-note
tags: [api, setup, tools]
---

# 🔥 Firecrwaler API Setup — Quick Deployment

## 🎯 Goal
Deploy Firecrwaler (AI content crawler) with API endpoint for Meta Ads intelligence gathering.

---

## 📋 Prerequisites

| Requirement | Value |
|-------------|-------|
| **HuggingFace Account** | ✅ Required (for Inference API token) |
| **HF Inference Token** | `hf_xxxxx` from https://huggingface.co/settings/tokens |
| **Python 3.10+** | Installed (venv recommended) |
| **Port** | 7860 (Gradio default) / 8000 (API) |

---

## 🚀 One-Command Setup

```bash
# 1. Clone & enter
git clone https://github.com/aashutoshkumarbhardwaj/firecrwaler.git
cd firecrwaler

# 2. Create venv & install
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# 3. Set env vars
export HF_TOKEN="hf_your_token_here"
export DEBUG=false
export MAX_PAGES=5

# 4. Run server
python app.py
```

---

## 🔌 API Endpoints

| Endpoint | Method | Sample Call |
|----------|--------|-------------|
| `/crawl` | POST | `curl -X POST http://localhost:8000/crawl -H "Content-Type: application/json" -d '{"url": "https://example.com"}'` |
| `/analyze` | POST | `curl -X POST http://localhost:8000/analyze -H "Content-Type: application/json" -d '{"text": "content..."}'` |
| `/health` | GET | `curl http://localhost:8000/health` |

---

## 🐳 Docker Deploy (Production)

```bash
# Build
docker build -t firecrwaler .

# Run
docker run -d -p 8000:8000 -e HF_TOKEN=hf_xxx firecrwaler
```

---

## ✅ Verification

1. **Health Check:** `curl http://localhost:8000/health` → `{"status": "ok"}`
2. **Test Crawl:** Open `http://localhost:7860` (Gradio UI)
3. **API Test:** `curl -X POST http://localhost:8000/crawl -d '{"url": "https://meta.com"}'`

---

## 🔐 Environment File (`.env`)

```env
HF_TOKEN=hf_your_token_here
DEBUG=false
MAX_PAGES=5
TIMEOUT=30
RATE_LIMIT=1.0
```

---

## 📊 Output Schema

```json
{
  "url": "https://example.com",
  "title": "Page Title",
  "meta_desc": "Description",
  "images": ["url1", "url2"],
  "links": ["url1", "url2"],
  "text_content": "extracted text...",
  "summary": "AI summary...",
  "keywords": ["tag1", "tag2"]
}
```

---

## 🛠️ Common Fixes

| Issue | Fix |
|-------|-----|
| 403 Error | Check HF_TOKEN validity |
| Timeout | Reduce MAX_PAGES, increase TIMEOUT |
| Memory | Set `MAX_PAGES=3` on free tier |

---

*Created for: Fyneshyt Meta Ads Intelligence Pipeline*