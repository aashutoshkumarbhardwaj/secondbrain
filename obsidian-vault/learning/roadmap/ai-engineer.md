---
cssclasses: learning-page, clean-ui
tags: [learning, roadmap, ai-engineer, llm, rag, mlops]
---

# ⟡ AI Engineer Roadmap (roadmap.sh) — Week-by-Week
> **Track:** `AI/ML Engineering` → LLMs, RAG, MLOps, Model Deployment
> <span class="date-badge">📅 Dec 2026 (4 weeks)</span>

---

> [!multi-column] **🗺️ ROADMAP OVERVIEW (roadmap.sh AI Engineer)**
>> [!abstract]+ **Core Competencies**
>> ```mermaid
>> mindmap
>>   root((AI Engineer))
>>     LLM Fundamentals
>>       Transformers
>>       Attention
>>       Scaling Laws
>>       Tokenization
>>     RAG Systems
>>       Retrieval
>>       Embeddings
>>       Vector DBs
>>       Generation
>>       Evaluation
>>     MLOps / LLMOps
>>       Experiment Tracking
>>       Model Registry
>>       CI/CD for ML
>>       Monitoring
>>     Fine-tuning
>>       LoRA/QLoRA
>>       PEFT
>>       RLHF/DPO
>>       Evaluation
>>     Deployment
>>       HF Spaces
>>       Docker/K8s
>>       APIs (FastAPI)
>>       Optimization
>>     Agentic Systems
>>       LangGraph
>>       Tools/Functions
>>       Memory
>>       Planning
>> ```

---

> [!multi-column] **📅 WEEK 1: LLM Fundamentals + RAG Architecture (Nov 30 - Dec 6)**
>> [!tip]+ **Day-by-Day**
>> | Day | Topic | Resource | Output |
>> |-----|-------|----------|--------|
>> | Mon | Transformers & Attention | "Attention Is All You Need" (sketch) | Architecture diagram |
>> | Tue | Tokenization, Embeddings, Scaling Laws | Andrej Karpathy "Let's build GPT" (watch 1h) | Notes + sketch |
>> | Wed | RAG: Retrieval + Embeddings + Vector DBs | Pinecone RAG Handbook Ch 1-3 | Comparison table |
>> | Thu | Vector DB Deep Dive: FAISS vs Chroma vs Qdrant | Benchmarks + local setup | Decision doc |
>> | Fri | Generation: Prompt Eng, Context Windows, RAG Eval | RAGAS paper + TruLens | Eval framework sketch |
>> | Sat | **Build:** Scaffold HF Space (FastAPI + LangChain + FAISS) | Repo + retrieval endpoint | Working `/retrieve` |
>> | Sun | **Build:** Generation endpoint + Gradio UI | Repo + `/generate` + UI | Working demo |
>>
>> [!example]+ **Deliverables**
>> - [ ] Sketch: Transformer architecture (Back of Napkin style)
>> - [ ] Sketch: RAG pipeline end-to-end
>> - [ ] Table: Vector DB comparison (FAISS, Chroma, Qdrant, Pinecone)
>> - [ ] Repo: `second-brain-rag` — FastAPI + LangChain + FAISS + Gradio
>> - [ ] Deployed: HF Space (private) with retrieval + generation
>> - [ ] Notes: `learning/roadmap/llm-fundamentals.md`, `rag-architecture.md`

---

> [!multi-column] **📅 WEEK 2: LangChain/LlamaIndex Deep Dive + Advanced RAG (Dec 7-13)**
>> [!abstract]+ **Focus Areas**
>> - [ ] LangChain: Chains, Agents, Memory, Callbacks, LCEL
>> - [ ] LlamaIndex: Indexes, Query Engines, Agents, Data Connectors
>> - [ ] Advanced Retrieval: Hybrid (BM25 + Dense), Re-ranking, Query Rewriting
>> - [ ] Multi-modal RAG: Images + Text (CLIP embeddings)
>> - [ ] **Build:** Add hybrid retrieval + re-ranking to HF Space
>> - [ ] **Build:** Add evaluation harness (RAGAS metrics: faithfulness, answer_relevancy, context_precision)

---

> [!multi-column] **📅 WEEK 3: Fine-tuning + Evaluation + MLOps (Dec 14-20)**
>> [!success]+ **Focus Areas**
>> - [ ] PEFT: LoRA, QLoRA, Adapters — theory + practice
>> - [ ] Training: SFT on instruct data, DPO/RLHF basics
>> - [ ] Evaluation: MMLU, GSM8K, custom eval sets, LLM-as-judge
>> - [ ] MLOps: MLflow/W&B tracking, model registry, artifact versioning
>> - [ ] **Build:** Fine-tune small model (1-3B) on synthetic QA → deploy
>> - [ ] **Build:** CI/CD pipeline for model training + deployment

---

> [!multi-column] **📅 WEEK 4: Production Deployment + Agentic Systems (Dec 21-27)**
>> [!tip]+ **Focus Areas**
>> - [ ] Docker: Multi-stage builds, GPU support, optimization
>> - [ ] K8s: KServe, KubeFlow, scaling inference
>> - [ ] APIs: FastAPI + Pydantic, auth, rate limiting, observability
>> - [ ] Agents: LangGraph, function calling, ReAct, planning
>> - [ ] **Build:** Multi-agent RAG (router → retriever → generator → critic)
>> - [ ] **Portfolio:** Polish all 3 projects, write blog posts, record demos

---

> [!multi-column] **📚 KEY RESOURCES (Curated)**
>> [!abstract]+ **Read/Watch Priority Order**
>> 1. **roadmap.sh → AI Engineer** — `https://roadmap.sh/ai-engineer` (follow the graph)
>> 2. **"Attention Is All You Need"** — original transformer paper (annotate + sketch)
>> 3. **Pinecone RAG Handbook** — `https://www.pinecone.io/learn/rag/` (Ch 1-5)
>> 4. **RAGAS Paper** — `https://arxiv.org/abs/2309.15217` (evaluation metrics)
>> 5. **LangChain Docs** — `https://python.langchain.com/` (LCEL, Agents, RAG)
>> 6. **Hugging Face Course** — `https://huggingface.co/learn` (Transformers, PEFT, Deployment)
>> 7. **Andrej Karpathy — "Let's build GPT"** — `https://youtu.be/kCc8FmEb1nY` (3h, watch in chunks)
>> 8. **Sebastian Raschka — "LLM Training"** — `https://github.com/rasbt/LLMs-from-scratch`

---

> [!multi-column] **🔗 LINKS**
>> - [[goals/monthly/2026-12|📅 Monthly Goal]]
>> - [[goals/weekly/2026-W48|📅 Week 48 Plan]]
>> - [[learning/dsa/two-pointers-plan|🧠 Two Pointers Plan]]
>> - [[learning/books/back-of-napkin|📖 Back of Napkin Notes]]
>> - [[Home|🏠 Command Center]]