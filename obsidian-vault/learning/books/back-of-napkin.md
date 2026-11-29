---
cssclasses: learning-page, clean-ui
tags: [learning, book, visual-thinking, dan-roam]
---

# ⟡ "The Back of the Napkin" — Dan Roam
> **Goal:** Master visual thinking for system design, communication, problem-solving
> **Method:** 1 chapter/day + 1 sketch/day → apply to AI architectures
> <span class="date-badge">📅 Week 48-49 (Dec 1-14)</span>

---

> [!multi-column] **📖 BOOK STRUCTURE & READING PLAN**
>> [!abstract]+ **Part 1: Look (Ch 1-3) — Seeing Better**
>> | Day | Chapter | Focus | Sketch Exercise |
>> |-----|---------|-------|-----------------|
>> | Dec 1 | Ch 1: **We Are All Visual Thinkers** | Innate ability, overcoming "I can't draw" | Draw your morning routine in 6 frames |
>> | Dec 2 | Ch 2: **The Visual Thinking Toolkit** | 6W questions (Who/What, How Much, Where, When, How, Why) | Map your AI Engineer roadmap using 6W |
>> | Dec 3 | Ch 3: **The Four Steps of Visual Thinking** | Look → See → Imagine → Show | Apply 4 steps to RAG pipeline design |
>>
>> [!tip]+ **Part 2: See (Ch 4-6) — The 6 Visual Frameworks**
>> | Day | Chapter | Framework | Sketch Exercise |
>> |-----|---------|-----------|-----------------|
>> | Dec 4 | Ch 4: **Who/What — Portraits** | Objects, roles, actors | Draw: User → API → Model → DB (portraits) |
>> | Dec 5 | Ch 5: **How Much — Charts** | Quantities, comparisons, trends | Chart: Model size vs Performance vs Cost |
>> | Dec 6 | Ch 6: **Where — Maps** | Position, relationships, flows | Map: Data flow in RAG (ingest → embed → index → retrieve → generate) |
>>
>> [!example]+ **Part 3: Imagine (Ch 7-9) — Seeing What Isn't There**
>> | Day | Chapter | Framework | Sketch Exercise |
>> |-----|---------|-----------|-----------------|
>> | Dec 7 | Ch 7: **When — Timelines** | Sequence, process, lifecycle | Timeline: Model training → eval → deploy → monitor |
>> | Dec 8 | Ch 8: **How — Flowcharts** | Logic, decisions, branching | Flowchart: Agent decision loop (ReAct pattern) |
>> | Dec 9 | Ch 9: **Why — Multi-variable Plots** | Cause-effect, trade-offs | Plot: Latency vs Accuracy vs Cost (3 axes) |
>>
>> [!success]+ **Part 4: Show (Ch 10-12) — Communicating Visually**
>> | Day | Chapter | Focus | Sketch Exercise |
>> |-----|---------|-------|-----------------|
>> | Dec 10 | Ch 10: **The Visual Thinking Codex** | Choosing right framework | Codex: Match your AI problems to frameworks |
>> | Dec 11 | Ch 11: **Presenting Visually** | Storytelling, persuasion | Design: 5-slide pitch for your RAG project |
>> | Dec 12 | Ch 12: **Visual Thinking in Practice** | Real-world cases | Case study: Sketch your Chrome Extension architecture |
>> | Dec 13 | **Review + Synthesis** | All frameworks | Create: Personal visual thinking cheat sheet |
>> | Dec 14 | **Apply to Portfolio** | All projects | Sketch: 3 project architectures for interviews |

---

> [!multi-column] **🎨 ACTIVE RECALL METHOD (Daily Protocol)**
>> [!abstract]+ **Morning (15 min) — Read + Sketch**
>> 1. Read 1 chapter (20-30 pages)
>> 2. **Without looking back**, sketch the core framework from memory
>> 3. Apply to **your current problem** (RAG, Extension, DSA pattern, etc.)
>> 4. Save sketch in Obsidian: `learning/books/back-of-napkin/sketches/`
>>
>> [!tip]+ **Evening (5 min) — Review + Connect**
>> 1. Look at morning sketch
>> 2. Add 1 connection to something you built/learned today
>> 3. Note: "This framework helps me see X differently because..."

---

> [!multi-column] **✏️ SKETCH TEMPLATES (Copy & Use)**
>> [!example]+ **Framework: SQVID (Quality, Vision, Individual, Detail, Change)**
>> > For any concept, draw 5 versions:
>> > - **S**imple vs **Q**ualitative (rough vs polished)
>> > - **V**ision vs **I**ndividual (big picture vs detail)
>> > - **D**elta vs **C**hange (static vs dynamic)
>> >
>> > Apply to: **RAG Pipeline** → 5 sketches in 10 min
>>
>> [!success]+ **Framework: 6W (Who, What, How Much, Where, When, How, Why)**
>> > | W | Question | Your AI Project Answer |
>> > |---|----------|------------------------|
>> > | **Who** | Actors? | User, API, Embedding Model, LLM, Vector DB |
>> > | **What** | Objects? | Query, Embeddings, Chunks, Context, Answer |
>> > | **How Much** | Quantities? | 10k docs, 768-dim, 4k tokens, <2s latency |
>> > | **Where** | Location? | Client → API → GPU → Vector DB → GPU → Client |
>> > | **When** | Sequence? | Ingest → Index → Query → Retrieve → Generate |
>> > | **How** | Process? | Embed → Search → Rank → Prompt → Generate |
>> > | **Why** | Purpose? | Accurate, grounded, citeable answers |
>>
>> [!abstract]+ **Framework: Visual Vocabulary (Basic Shapes → Complex Ideas)**
>> > ```mermaid
>> > mindmap
>> >   root((Visual Vocab))
>> >     Portraits
>> >       Circle = Person/Role
>> >       Box = System/Component
>> >       Cloud = External Service
>> >     Charts
>> >       Bar = Comparison
>> >       Line = Trend
>> >       Pie = Composition
>> >     Maps
>> >       Arrow = Flow
>> >       Cluster = Group
>> >       Path = Journey
>> >     Timelines
>> >       Dot = Event
>> >       Span = Duration
>> >       Gate = Decision
>> >     Flowcharts
>> >       Diamond = Decision
>> >       Rectangle = Process
>> >       Oval = Start/End
>> >     Plots
>> >       X/Y = Trade-off
>> >       Quadrant = Strategy
>> > ```

---

> [!multi-column] **📝 YOUR SKETCH LOG (Append Daily)**
>> [!example]+ **Dec 1 — Ch 1: We Are All Visual Thinkers**
>> - **Sketch:** Morning routine (6 frames)
>> - **Insight:** `Drawing forces clarity — if I can't sketch it, I don't understand it`
>> - **Application:** `Will sketch RAG pipeline before coding`
>>
>> [!example]+ **Dec 2 — Ch 2: The Visual Thinking Toolkit**
>> - **Sketch:** AI Engineer roadmap via 6W
>> - **Insight:** `6W exposes gaps — I had no "Where" for deployment`
>> - **Application:** `Added deployment target to roadmap`
>>
>> [!example]+ **Dec 3 — Ch 3: Four Steps (Look→See→Imagine→Show)**
>> - **Sketch:** RAG pipeline 4-step
>> - **Insight:** `Imagine step = "what if retrieval fails?" → add fallback`
>> - **Application:** `Added hybrid retrieval + re-ranking to Week 2 plan`
>>
>> *[Continue daily...]*

---

> [!multi-column] **🔗 APPLICATION TO YOUR PROJECTS**
>> [!tip]+ **Project 1: Chrome Extension (ATS Optimizer)**
>> - **Map:** User journey (LinkedIn → Extract → Fill → Verify → Submit)
>> - **Flowchart:** Content script logic (detect → map → fill → verify)
>> - **Portrait:** Components (Popup, Options, Background, Content Scripts)
>>
>> [!example]+ **Project 2: Second Brain RAG (HF Space)**
>> - **Map:** Data flow (Ingest → Chunk → Embed → Index → Query → Retrieve → Generate)
>> - **Chart:** Latency budget per stage (target <2s total)
>> - **Plot:** Accuracy vs Latency vs Cost (choose operating point)
>> - **Timeline:** Request lifecycle (ms resolution)
>>
>> [!success]+ **Project 3: Multi-Interest Recommender**
>> - **Portrait:** Towers (User → Interest Encoders → Item Encoders → Matcher)
>> - **Flowchart:** Training loop (Contrastive loss → Update → Eval)
>> - **Multi-variable Plot:** Diversity vs Relevance vs Coverage
>>
>> [!abstract]+ **System Design Interviews**
>> - **Use 6W** to structure answer: Who uses it? What data? How much? Where deployed? When consistent? How partitioned? Why this design?
>> - **Use Maps** for architecture diagrams
>> - **Use Flowcharts** for request flows
>> - **Use Plots** for trade-off discussions

---

> [!multi-column] **🔗 LINKS**
>> - [[goals/monthly/2026-12|📅 Monthly Goal]]
>> - [[goals/weekly/2026-W48|📅 Week 48 Plan]]
>> - [[learning/dsa/two-pointers-plan|🧠 Two Pointers Plan]]
>> - [[learning/roadmap/ai-engineer|🤖 AI Engineer Roadmap]]
>> - [[Home|🏠 Command Center]]