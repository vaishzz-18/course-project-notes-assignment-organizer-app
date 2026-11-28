# apniLeap AURA — Autonomous Multi-Agent Academic Operations & Intelligence Platform

<p align="center">
  <img src="docs/faculty-dashboard.png" alt="AURA Platform Banner" width="100%" />
</p>

<p align="center">
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.12%20%7C%203.13-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" /></a>
  <a href="https://fastapi.tiangolo.com/"><img src="https://img.shields.io/badge/FastAPI-0.115.0-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI" /></a>
  <a href="https://react.dev/"><img src="https://img.shields.io/badge/React-18.3.1-61DAFB?style=for-the-badge&logo=react&logoColor=black" alt="React" /></a>
  <a href="https://www.typescriptlang.org/"><img src="https://img.shields.io/badge/TypeScript-5.5-3178C6?style=for-the-badge&logo=typescript&logoColor=white" alt="TypeScript" /></a>
  <a href="https://langchain-ai.github.io/langgraph/"><img src="https://img.shields.io/badge/Orchestration-LangGraph-FF6F00?style=for-the-badge&logo=langchain&logoColor=white" alt="LangGraph" /></a>
  <a href="https://modelcontextprotocol.io/"><img src="https://img.shields.io/badge/Protocol-FastMCP-8A2BE2?style=for-the-badge&logo=protocol&logoColor=white" alt="FastMCP" /></a>
  <a href="https://ai.google.dev/"><img src="https://img.shields.io/badge/AI-Google%20Gemini-4285F4?style=for-the-badge&logo=google&logoColor=white" alt="Google Gemini" /></a>
  <a href="#"><img src="https://img.shields.io/badge/Tests-154%20Passed%20(100%25)-brightgreen?style=for-the-badge&logo=pytest&logoColor=white" alt="Tests" /></a>
</p>

---

## 📌 Executive Summary

**apniLeap AURA (Academic Unified Resource Agent)** is a production-grade multi-agent autonomous platform designed to streamline course delivery, academic knowledge curation, and evaluation workflows in higher engineering education. Built with **FastAPI**, **React + TypeScript**, **LangGraph**, and the **Model Context Protocol (FastMCP)**, AURA coordinates seven specialized agents to automate assignment lifecycles, cross-document semantic search, pairwise plagiarism screening, and rubric-governed grading.

### The Governing Design Principle
> *"Agents explore, extract, calculate, and draft; a named human instructor inspects, overrides, and approves."*  
> No autonomous agent can publish a grade or modify student records without an authenticated faculty signature at the Human-in-the-Loop Approval Gate.

---

## 📸 Platform Visual Showcase

### 01. Faculty Command Dashboard
> **Centralized course oversight, student roster performance, real-time submission metrics, and pending grade approval queues.**

![Faculty Dashboard](docs/faculty-dashboard.png)

---

### 02. Student Academic Portal
> **Personalized student workspace for enrolled courses, lecture notes, deadlines, submission receipts, and continuous milestone tracking.**

![Student Dashboard](docs/student-dashboard.png)

---

### 03. AI-Powered Assignment Intake & Plagiarism Screening
> **Automated submission pipeline with SHA-256 tamper-evident integrity receipts, late-submission penalty delta computation, and pairwise TF-IDF plagiarism scanning.**

![AI-Powered Assignment Evaluation](docs/faculty-assignment-evaluation.png)

---

### 04. Rubric Grading & Human-in-the-Loop Faculty Approval
> **Criterion-by-criterion rubric scoring powered by Google Gemini, paired with strict score caps, traceable evidence citations, faculty overrides, and atomic rollbacks.**

![AI Grading & Approval](docs/ai-grading-and-approval.png)

---

### 05. AI Curriculum Assistant & RAG Knowledge Search
> **Context-grounded natural language query engine retrieving authoritative course notes, syllabus guidelines, and grading policies using 768-dimensional vector embeddings.**

![AI Curriculum Assistant](docs/ai-curriculum-assistant.png)

---

### 06. Capstone Project Tracking & GitHub Integration
> **Continuous team project monitoring linking GitHub repositories, sprint deliverables, health indicators (green/amber/red), and direct faculty code critique.**

![Project Milestone Tracking](docs/project-milestone-tracking.png)

---

### 07. Course Materials & Versioned Document Management
> **Hierarchical syllabus organization with parent-child version control, PDF/DOCX ingestion, and one-click rollback of published course materials.**

![Course Materials Management](docs/course-materials-management.png)

---

## 🏛️ System Architecture

AURA is architected with a decoupled multi-agent runtime governed by a centralized StateGraph orchestration engine:

```mermaid
flowchart TD
    subgraph ClientLayer["Client Layer (React 18 + TypeScript)"]
        WebPortal["Academic Web Portal"]
        Workbench["Curriculum Lab Workbench"]
    end

    subgraph GatewayLayer["API & Security Gateway"]
        Gateway["FastAPI REST Gateway :8000"]
        Auth["JWT Role-Based Access Control (Admin / Faculty / Student)"]
    end

    subgraph AgenticLayer["Agentic Orchestration Layer"]
        Orchestrator["AURA Coordinator & Supervisor"]
        LangGraph["LangGraph Cyclic StateGraph Engine"]
        Swarm["Parallel Worker Swarm (asyncio.Semaphore)"]
    end

    subgraph SpecialistLayer["Specialized Agent Collective"]
        NotesAgent["Notes & Knowledge Agent"]
        DistAgent["Assignment Distribution Agent"]
        IntakeAgent["Submission & Intake Agent"]
        SimAgent["Similarity & Plagiarism Agent"]
        GradeAgent["Grading & Feedback Agent"]
        ProjectAgent["Project & Milestone Agent"]
    end

    subgraph MCPLayer["FastMCP Protocol Layer"]
        MCPServer["FastMCP Standalone Server :8001"]
        MCPConnector["MCP Client Connector"]
    end

    subgraph DataLayer["Storage & Vector Infrastructure"]
        DB[("Relational DB (SQLite / PostgreSQL)")]
        VectorStore[("Document Chunk Embeddings (768-dim)")]
        FileStore[("Encrypted Local / S3 File Store")]
        AuditStore[("Tamper-Evident Audit Logs")]
    end

    subgraph Governance["Governance & Human-in-the-Loop"]
        ApprovalGate{"Faculty Approval Gate"}
        HumanReview(["Named Instructor Sign-Off"])
    end

    WebPortal <--> Gateway
    Workbench <--> Gateway
    Gateway --> Auth
    Auth --> Orchestrator
    Orchestrator <--> LangGraph
    Orchestrator <--> Swarm
    Orchestrator <--> NotesAgent
    Orchestrator <--> DistAgent
    Orchestrator <--> IntakeAgent
    Orchestrator <--> SimAgent
    Orchestrator <--> GradeAgent
    Orchestrator <--> ProjectAgent
    NotesAgent <--> MCPConnector
    DistAgent <--> MCPConnector
    IntakeAgent <--> MCPConnector
    SimAgent <--> MCPConnector
    GradeAgent <--> MCPConnector
    ProjectAgent <--> MCPConnector
    MCPConnector <--> MCPServer
    MCPServer <--> DB
    MCPServer <--> VectorStore
    MCPServer <--> FileStore
    MCPServer <--> AuditStore
    NotesAgent <--> DB
    GradeAgent <--> DB
    GradeAgent --> ApprovalGate
    ApprovalGate <--> HumanReview
    HumanReview -->|"Approved & Published"| DB
```

---

## 🤖 The Seven Autonomous Agents

| Agent Name | Primary Responsibility | Technical Mechanics & Tools |
|---|---|---|
| **1. Coordinator Agent** | Supervise workflow execution, route requests, enforce authorization | State router, session management, error boundary handlers |
| **2. Notes Repository Agent** | Document parsing, outline synthesis, parent-child version lineage | Text/PDF chunking, 768-dim vector embeddings, rollback service |
| **3. Assignment Distribution Agent** | Generate structured briefs, validate rubric consistency | Pydantic v2 schemas, mathematical constraint verification |
| **4. Submission Collection Agent** | Timestamp verification, late delta deduction, cryptographic receipting | SHA-256 file hashing, idempotent upload deduplication |
| **5. Plagiarism & Similarity Agent** | Cross-submission pairwise scanning, anomalous pattern detection | TF-IDF tokenization, cosine similarity, highlight mapping |
| **6. Grading Assistance Agent** | Rubric-criterion evaluation, score proposal, feedback synthesis | Google Gemini 3.1 LLM, bounded scoring, evidence citations |
| **7. Project Milestone Agent** | Team tracking, GitHub repo health inspection, sprint checkpoints | GitHub REST API integration, commit velocity, milestone metrics |

---

## ⚡ Core Technical Innovations

### 1. LangGraph Cyclic Orchestration Engine
Rather than relying on linear chains, AURA utilizes a 9-node cyclic StateGraph. When an evaluator agent encounters an ambiguous submission or a validation error, the graph dynamically executes a self-healing retry back-edge with bounded iterations before escalating to a human instructor.

### 2. FastMCP Standard Protocol Integration
All course operations are exposed through the **Model Context Protocol (FastMCP)** via standard academic URI schemes:
- `notes://courses/{id}/search?query={q}`
- `rubric://assignments/{id}`
- `assignment://submissions/{id}`
- `milestones://teams/{id}`

### 3. Dual-Tier Mathematical Determinism
To eliminate AI hallucination in arithmetic, all mark calculations, late penalty percentages, and grade aggregations are computed exclusively inside typed Python functions rather than through LLM prompt engineering.

### 4. Human-in-the-Loop Faculty Approval Gate
Draft evaluations produced by AI agents remain in an unreleased staging state (`DRAFT` $\to$ `PENDING`). Final marks cannot be viewed by students until a faculty member explicitly reviews, modifies (if desired), and signs off on the grade.

---

## 🛠️ Complete Tech Stack

| Domain | Technologies & Libraries |
|---|---|
| **Backend Framework** | Python 3.12+, FastAPI, Uvicorn, Pydantic v2 |
| **AI & Orchestration** | LangGraph, LangChain, Google Gemini API, FastMCP |
| **Frontend Framework** | React 18, TypeScript, Vite, Tailwind CSS, Lucide Icons |
| **Data & Storage** | SQLite (Development), PostgreSQL (Production-ready), SQLAlchemy |
| **Vector & Search** | NumPy vector embeddings (768-dim), Scikit-Learn TF-IDF |
| **Testing & Quality** | Pytest, Pytest-Asyncio (154/154 automated tests passed) |
| **Containerization** | Docker, Docker Compose |

---

## 🚀 Quickstart & Local Setup

### Prerequisites
- **Python 3.12+**
- **Node.js 18+ & npm**
- **Google Gemini API Key** ([Get a key here](https://aistudio.google.com/))

### 1. Clone the Repository
```bash
git clone https://github.com/vaishzz-18/course-project-notes-assignment-organizer-app.git
cd course-project-notes-assignment-organizer-app
```

### 2. Configure Environment Variables
Copy the example environment file and add your Gemini API key:
```bash
cp .env.example .env
```
Edit `.env`:
```env
LLM_PROVIDER=gemini
GEMINI_API_KEY=your_actual_gemini_api_key_here
GEMINI_MODEL=gemini-3.1-flash-lite
SECRET_KEY=generate-a-secure-random-secret
```

### 3. Start the Backend API Server
```bash
# Windows
start_backend.bat

# Linux / macOS
export PYTHONPATH="backend"
python -m uvicorn api.main:app --app-dir backend --reload --port 8000
```
- API Server: `http://localhost:8000`
- Interactive Swagger Docs: `http://localhost:8000/docs`

### 4. Start the Frontend React Portal
```bash
# In a new terminal
cd frontend
npm install
npm run dev
```
- Web Application: `http://localhost:5173`

---

## 🧪 Automated Test Suite (100% Pass Rate)

AURA contains a comprehensive automated test suite spanning unit tests, agent behavior validation, and end-to-end integration:

```bash
pytest backend/tests/ -v
```

```text
============================= test session starts =============================
platform win32 -- Python 3.12.x, pytest-8.x.x
collected 154 items

backend/tests/test_lab1.py .....                                         [  3%]
backend/tests/test_lab2.py .......                                       [  7%]
backend/tests/test_lab3.py .....                                         [ 11%]
backend/tests/test_lab4.py ......                                        [ 14%]
backend/tests/test_lab5.py ......                                        [ 18%]
backend/tests/test_lab6.py ........                                      [ 24%]
backend/tests/test_lab7.py ........                                      [ 29%]
backend/tests/test_lab8.py .......                                       [ 33%]
backend/tests/test_lab9.py .......                                       [ 38%]
backend/tests/test_lab10.py ........                                     [ 43%]
backend/tests/test_lab11.py ......                                       [ 47%]
backend/tests/test_lab12.py .........                                    [ 53%]
backend/tests/test_lab13.py ..........                                   [ 60%]
backend/tests/test_lab14.py ..........                                   [ 66%]
backend/tests/test_lab15.py ....................................         [100%]

============================= 154 passed in 17.37s =============================
```

---

## 📚 Curriculum & Hands-on Lab Progression

The repository includes the complete hands-on progression developed for Chapter 2 of the Agentic AI curriculum:

| Lab Directory | Topic & Key Concept | Core Architecture Reference |
|---|---|---|
| [Lab 01](Assignments/Lab-01-Agent-vs-Chatbot/README.md) | Agent vs. Chatbot Planning Loop | `Clarify -> Plan -> Revise -> Lock` State Machine |
| [Lab 02](Assignments/Lab-02-Tool-Using-Agent/README.md) | Deterministic Tool-Using Agent | Sandboxed Python Math & Statistics Tools |
| [Lab 03](Assignments/Lab-03-Reusable-Skills/README.md) | Reusable Agent Skills | Polymorphic Lesson & Assignment Skills |
| [Lab 04](Assignments/Lab-04-Memory-and-Retrieval/README.md) | Session Memory & Course-Isolated RAG | Vector Search & Ephemeral Session Store |
| [Lab 05](Assignments/Lab-05-MCP-Connector/README.md) | Model Context Protocol Connector | FastMCP URI Resource Provider |
| [Lab 06](Assignments/Lab-06-Governed-Runtime/README.md) | Governed Execution & Safety Budgets | Circuit Breakers & Token Spend Ceilings |
| [Lab 07](Assignments/Lab-07-LangGraph-Orchestration/README.md) | Cyclic StateGraph Orchestration | Self-Healing Retry Loop & Conditional Routing |
| [Lab 08](Assignments/Lab-08-Parallel-Swarm/README.md) | Parallel Worker Swarm | Bounded Concurrency (`asyncio.Semaphore(4)`) |
| [Lab 09](Assignments/Lab-09-Deep-Research-and-Grounding/README.md) | Grounded Evaluation & Citation | Rubric Evidence Citation & Anti-Hallucination |
| [Lab 10](Assignments/Lab-10-Operational-Resilience/README.md) | Fault Tolerance & Jittered Backoff | Autonomous Fault Triage & Resilient Recovery |
| [Lab 11](Assignments/Lab-11-SDLC-Factory/README.md) | SDLC Factory & Cohort Sharding | Dual-Evaluator Consensus & Discrepancy Resolution |
| [Lab 12](Assignments/Lab-12-Safety-and-Governance/README.md) | Enterprise Safety & Audit Immutability | SHA-256 Hash Chain & Rollback Pipeline |
| [Lab 13](Assignments/Lab-13-Domain-Specialists/README.md) | Tri-Specialist Evaluation Tiers | Theory, Programming & Capstone Specialist Agents |
| [Lab 14](Assignments/Lab-14-Integrated-Capstone/README.md) | Integrated Capstone Platform | Full-Stack Multi-Agent Academic OS |

---

## 👩‍💻 Author & Project Credits

Developed by **Vaishnavi Pagad** and the Team 14 engineering collective:

- **Vaishnavi Pagad** — Full-Stack UI/UX, React Portal, Dashboard Architecture & Agent Integration
  - GitHub: [@vaishzz-18](https://github.com/vaishzz-18)
- **Amrutavarshini B** — Multi-Agent Orchestration & LangGraph Pipelines
- **Pooja Pattar** — FastMCP Server, Connectors & API Gateways
- **Vaishnavi Kudlamath** — Governance, Anti-Plagiarism & Verification Testing

---

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
