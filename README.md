# Course Project, Notes & Assignment Organizer

[![Python](https://img.shields.io/badge/Python-3.12%20%7C%203.13-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115.0-009688?style=flat-square&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-18.3.1-61DAFB?style=flat-square&logo=react&logoColor=black)](https://react.dev/)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.5-3178C6?style=flat-square&logo=typescript&logoColor=white)](https://www.typescriptlang.org/)
[![LangGraph](https://img.shields.io/badge/Orchestration-LangGraph-FF6F00?style=flat-square&logo=langchain&logoColor=white)](https://langchain-ai.github.io/langgraph/)
[![FastMCP](https://img.shields.io/badge/Protocol-FastMCP-8A2BE2?style=flat-square)](https://modelcontextprotocol.io/)
[![Google Gemini](https://img.shields.io/badge/AI-Google%20Gemini-4285F4?style=flat-square&logo=google&logoColor=white)](https://ai.google.dev/)
[![Tests](https://img.shields.io/badge/Tests-154%20passed-brightgreen?style=flat-square&logo=pytest&logoColor=white)]()

An autonomous, agentic system built to handle the chaotic parts of running university engineering courses: keeping lecture materials version-controlled, automating initial assignment grading against detailed rubrics, checking for code plagiarism, and keeping tabs on student capstone milestones.

Everything is orchestrated using **LangGraph** workflows, exposed through **FastMCP** tools, and built around a strict safety rule: **AI agents propose drafts and run sanity checks, but an actual human professor always has the final say before anything gets published.**

---

## Why We Built This

Anyone who has taken or taught an engineering course knows the drill:
- Syllabus notes and lecture slides get scattered across emails, chat groups, and shared drives, leaving students unsure which version is the real one.
- Grading dozens or hundreds of programming assignments by hand against multi-criterion rubrics takes days, and consistency starts slipping halfway through the pile.
- Simple LLM prompts hallucinate marks, give generic feedback, or fail at basic arithmetic (like making sure individual criteria add up to the total).
- Pairwise code similarity checks often get pushed aside because running them manually takes too long.
- Student project teams go dark for weeks until the deadline panic hits.

We wanted to solve this by building a dedicated multi-agent system where specialized agents handle specific tasks (intake, similarity scanning, rubric evaluation, document versioning), while keeping a hard human-in-the-loop checkpoint at every critical stage.

---

## Quick Tour (Screenshots)

Here is what the application looks like in action:

### 01. Faculty Dashboard
Central command for instructors: track active courses, review real-time submission numbers, and see which evaluations are waiting for faculty review.

![Faculty Dashboard](docs/faculty-dashboard.png)

### 02. Student Portal
The student view: clean access to enrolled courses, official course notes, upcoming assignment deadlines, and project milestones.

![Student Dashboard](docs/student-dashboard.png)

### 03. Assignment Submissions & Plagiarism Screening
Automated student intake with SHA-256 file integrity checks, deadline calculation, and automatic pairwise TF-IDF plagiarism scanning.

![Assignment Evaluation](docs/faculty-assignment-evaluation.png)

### 04. AI Grading with Human Approval Gate
The evaluation engine grades submissions criterion by criterion using Google Gemini, citing exact lines of evidence from the student's code. Faculty can inspect the reasoning, adjust any score, and approve or reject the draft.

![AI Grading and Approval](docs/ai-grading-and-approval.png)

### 05. AI Curriculum Assistant
A natural language assistant backed by vector retrieval (768-dimensional embeddings) so students and faculty can query official course materials, policies, and rubric requirements.

![AI Curriculum Assistant](docs/ai-curriculum-assistant.png)

### 06. Project Milestone Tracking & GitHub Integration
Keep semester-long group projects on schedule. Tracks linked GitHub repos, sprint checkpoints, and health indicators (green / amber / red).

![Project Milestone Tracking](docs/project-milestone-tracking.png)

### 07. Course Materials & Version Control
Organize course content unit by unit. Documents support full version history and rollback, so accidental overwrites never lose lecture content.

![Course Materials Management](docs/course-materials-management.png)

---

## How It Works (The Multi-Agent System)

Instead of relying on one massive prompt, the system breaks academic operations down into seven focused agents:

1. **Coordinator Agent:** Supervises incoming requests, handles session state, and routes work to the right specialist.
2. **Notes Repository Agent:** Ingests syllabus PDFs and notes, generates unit outlines, maintains version history, and runs vector semantic search.
3. **Assignment Distribution Agent:** Builds assignment briefs and validates that rubric criterion point values sum up correctly.
4. **Submission Collection Agent:** Verifies timestamps, computes late-submission deltas, and generates SHA-256 integrity checksums.
5. **Similarity & Plagiarism Agent:** Runs cross-submission tokenization and cosine similarity checks to flag matching code blocks for faculty review.
6. **Grading Assistance Agent:** Evaluates student code against each rubric criterion, calculates points, cites evidence, and stages draft feedback.
7. **Project Milestone Agent:** Integrates with team GitHub repositories to monitor commit pace and track project health.

### The Invariant We Never Break
> **Agents propose, calculate, and flag. A named faculty member approves.**  
> Autonomous agents cannot directly release grades or change published records without an explicit instructor sign-off.

---

## System Architecture

```mermaid
flowchart TD
    subgraph ClientLayer["Frontend (React 18 + TypeScript)"]
        WebPortal["Academic Web Portal"]
        Workbench["Curriculum Lab Workbench"]
    end

    subgraph GatewayLayer["API Gateway (FastAPI)"]
        Gateway["REST API Gateway :8000"]
        Auth["JWT Role-Based Access Control"]
    end

    subgraph AgenticLayer["Orchestration Engine"]
        Orchestrator["Workflow Coordinator"]
        LangGraph["LangGraph StateGraph Engine"]
        Swarm["Parallel Worker Swarm"]
    end

    subgraph SpecialistLayer["Specialized Agents"]
        NotesAgent["Notes Agent"]
        DistAgent["Assignment Agent"]
        IntakeAgent["Submission Agent"]
        SimAgent["Plagiarism Agent"]
        GradeAgent["Grading Agent"]
        ProjectAgent["Milestones Agent"]
    end

    subgraph MCPLayer["FastMCP Layer"]
        MCPServer["FastMCP Server :8001"]
        MCPConnector["MCP Client Connector"]
    end

    subgraph DataLayer["Storage Layer"]
        DB[("Relational DB (SQLite / Postgres)")]
        VectorStore[("Vector Embeddings (768-dim)")]
        FileStore[("File Storage")]
        AuditStore[("Audit Logs")]
    end

    subgraph Governance["Human-in-the-Loop"]
        ApprovalGate{"Faculty Approval Gate"}
        HumanReview(["Instructor Review & Sign-Off"])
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
    HumanReview -->|"Approved and Signed"| DB
```

---

## Engineering Details

- **Deterministic Math:** LLMs are notorious for adding scores incorrectly. In this system, arithmetic (penalties, sums, percentages) is computed purely in typed Python functions, never left to the language model.
- **Self-Healing Graph:** Built on a 9-node cyclic LangGraph. If a validation check fails (e.g. malformed submission or unparseable output), the graph executes a targeted retry back-edge with bounded attempts before escalating.
- **FastMCP Protocol:** Exposes internal course tools through the Model Context Protocol using custom URIs (`notes://`, `rubric://`, `assignment://`, `milestones://`).
- **Audit Trails:** Every agent run, input payload, and rubric change is logged with PII scrubbing for compliance and review.

---

## Tech Stack

- **Backend:** Python 3.12+, FastAPI, Uvicorn, Pydantic v2, SQLAlchemy
- **Agents & AI:** LangGraph, LangChain, Google Gemini API, FastMCP
- **Frontend:** React 18, TypeScript, Vite, Tailwind CSS, Lucide Icons
- **Database:** SQLite (local dev) / PostgreSQL (production ready)
- **Vector Search:** 768-dimensional NumPy embeddings, Scikit-Learn TF-IDF
- **Testing:** Pytest (154/154 tests passing)

---

## Getting Started

### Prerequisites
- Python 3.12 or newer
- Node.js 18+ and npm
- A Google Gemini API key ([free on Google AI Studio](https://aistudio.google.com/))

### 1. Clone the repository
```bash
git clone https://github.com/vaishzz-18/course-project-notes-assignment-organizer-app.git
cd course-project-notes-assignment-organizer-app
```

### 2. Configure environment
Copy the sample environment file:
```bash
cp .env.example .env
```
Open `.env` and paste your Gemini API key:
```env
LLM_PROVIDER=gemini
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-3.1-flash-lite
SECRET_KEY=pick-a-secure-random-string
```

### 3. Run the backend
```bash
# Windows
start_backend.bat

# Linux / macOS
export PYTHONPATH="backend"
python -m uvicorn api.main:app --app-dir backend --reload --port 8000
```
- API is live at `http://localhost:8000`
- Swagger docs at `http://localhost:8000/docs`

### 4. Run the frontend
In a separate terminal:
```bash
cd frontend
npm install
npm run dev
```
- Web interface is live at `http://localhost:5173`

---

## Testing

Run the full test suite with Pytest:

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

## Hands-On Labs Reference

The repository also includes the 14-lab progression implementing each concept step by step:

| Lab | Topic | Focus |
|:---:|:---|:---|
| [Lab 01](Assignments/Lab-01-Agent-vs-Chatbot/README.md) | Agent vs. Chatbot | Planning loop (Clarify -> Plan -> Revise -> Lock) |
| [Lab 02](Assignments/Lab-02-Tool-Using-Agent/README.md) | Tool-Using Agent | Deterministic Python calculation tools |
| [Lab 03](Assignments/Lab-03-Reusable-Skills/README.md) | Reusable Skills | Parameterized schemas for lesson planning |
| [Lab 04](Assignments/Lab-04-Memory-and-Retrieval/README.md) | Memory & Retrieval | Vector embeddings vs. short-term session state |
| [Lab 05](Assignments/Lab-05-MCP-Connector/README.md) | MCP Connector | FastMCP standard academic resource endpoints |
| [Lab 06](Assignments/Lab-06-Governed-Runtime/README.md) | Governed Runtime | Step budgets, spend ceilings, and audit checks |
| [Lab 07](Assignments/Lab-07-LangGraph-Orchestration/README.md) | LangGraph Workflow | Cyclic graph with retry edges and approval node |
| [Lab 08](Assignments/Lab-08-Parallel-Swarm/README.md) | Parallel Swarm | Batch submission grading with bounded concurrency |
| [Lab 09](Assignments/Lab-09-Deep-Research-and-Grounding/README.md) | Grounded Evaluation | Rubric evidence citations without hallucinations |
| [Lab 10](Assignments/Lab-10-Operational-Resilience/README.md) | Operational Resilience | Self-diagnosing errors, jittered backoff, circuit breaking |
| [Lab 11](Assignments/Lab-11-SDLC-Factory/README.md) | SDLC Factory | Multi-evaluator consensus scoring and reconciliation |
| [Lab 12](Assignments/Lab-12-Safety-and-Governance/README.md) | Safety & Governance | Hash-chained audit records and grade rollback |
| [Lab 13](Assignments/Lab-13-Domain-Specialists/README.md) | Domain Specialists | Theory, Programming, and Capstone evaluators |
| [Lab 14](Assignments/Lab-14-Integrated-Capstone/README.md) | Integrated Capstone | Full end-to-end multi-agent academic system |

---

## Team Members

- **Amrutavarshini B** (01FE23BCI024)
- **Pooja Pattar** (01FE23BCI058)
- **Vaishnavi Pagad** (01FE23BCI063)
- **Vaishnavi Kudlamath** (01FE23BCI012)

---

## License

This project is open-source under the [MIT License](LICENSE).
