# JobPilot AI

### AI-Powered Job Matching and Recommendation Agent

JobPilot AI is a full-stack AI-powered recruitment and career assistance
platform. It helps candidates discover relevant job opportunities
through resume analysis, semantic job retrieval, personalized job
ranking, skill-gap analysis, learning roadmaps, and a conversational AI
agent.

**Project status:** In progress\
**Development mode:** Local

------------------------------------------------------------------------

## Features

### Authentication and candidate profiles

-   User registration and login.
-   JWT-based authentication.
-   Argon2 password hashing.
-   Protected dashboard and authenticated API access.
-   Resume profile retrieval for the logged-in user.
-   Candidate-level data ownership checks.

### Resume processing

-   Resume upload and text extraction.
-   Structured profile extraction, including skills, education,
    experience, and preferences.
-   Saved candidate profile retrieval.

### Job discovery and recommendations

-   Semantic retrieval of relevant job opportunities.
-   Hybrid job ranking using multiple candidate/job matching signals.
-   Cross-encoder reranking.
-   Candidate-aware recommendations.

### Career development

-   Skill-gap analysis against job requirements.
-   Identification of missing skills.
-   Personalized learning roadmap generation.

### Conversational AI agent

-   LangGraph-based agent workflow.
-   Tool calling for candidate profile, job search, job-match
    explanation, skill-gap analysis, and learning-roadmap tasks.
-   Local LLM integration through Ollama.

### Evaluation and performance testing

-   Retrieval evaluation using Precision@K, Recall@K, and MRR.
-   Ranking evaluation using NDCG@K and MRR.
-   Resume extraction field accuracy.
-   Skill-gap agreement using Jaccard similarity.
-   Agent tool-selection accuracy.
-   FAISS retrieval latency benchmarking.

------------------------------------------------------------------------

## Technology Stack

  -----------------------------------------------------------------------
  Area                                Technologies
  ----------------------------------- -----------------------------------
  Languages                           Python 3.12, TypeScript

  Backend                             FastAPI, SQLAlchemy, Pydantic

  Frontend                            Next.js 16, React 19

  Styling and UI                      Tailwind CSS, reusable UI
                                      components

  Database                            SQLite

  Authentication                      JWT, Argon2

  Agent framework                     LangGraph

  Local LLM                           Ollama, Llama 3.1 8B

  Embeddings                          Sentence Transformers

  Vector search                       FAISS

  Retrieval and ranking               Semantic retrieval, hybrid ranking,
                                      cross-encoder reranking

  HTTP communication                  REST APIs, Axios

  Evaluation                          Custom Python evaluation scripts
                                      and JSON test datasets
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## System Architecture

``` text
                         JOBPILOT AI
                              |
                 +------------+------------+
                 |                         |
              FRONTEND                  BACKEND
             Next.js 16                 FastAPI
                 |                         |
          React Dashboard          +-------+--------+
                 |                 |                |
          Next.js API Routes    Authentication   Application APIs
                 |                 |                |
          Backend API Proxy     JWT / Users      Resume / Jobs
                                   |              Recommendations
                                   |              Skill Gap
                                   |              Learning Roadmap
                                   |              AI Agent
                                   |                   |
                                   |            +------+------+
                                   |            |             |
                                   |         LangGraph      Services
                                   |            |             |
                                   |          Ollama      Embeddings
                                   |         Llama 3.1    Retrieval
                                   |                      Ranking
                                   |                      Reranking
                                   |                          |
                                   +--------------------------+
                                                              |
                                                    SQLite / FAISS
```

------------------------------------------------------------------------

## Project Structure

``` text
ai-job-matching-agent/
│
├── backend/
│   ├── app/
│   │   ├── agents/
│   │   │   ├── graph.py
│   │   │   ├── prompts.py
│   │   │   ├── state.py
│   │   │   ├── tools.py
│   │   │   └── __init__.py
│   │   │
│   │   ├── api/
│   │   │   ├── agent.py
│   │   │   ├── auth.py
│   │   │   ├── jobs.py
│   │   │   ├── learning_roadmap.py
│   │   │   ├── recommendations.py
│   │   │   ├── resume.py
│   │   │   └── skill_gap.py
│   │   │
│   │   ├── core/
│   │   │   ├── security.py
│   │   │   └── __init__.py
│   │   │
│   │   ├── database/
│   │   │   ├── database.py
│   │   │   ├── models.py
│   │   │   └── __init__.py
│   │   │
│   │   ├── schemas/
│   │   │   ├── agent.py
│   │   │   ├── auth.py
│   │   │   ├── candidate.py
│   │   │   └── job.py
│   │   │
│   │   ├── services/
│   │   │   ├── embedding_service.py
│   │   │   ├── learning_roadmap_service.py
│   │   │   ├── profile_extractor.py
│   │   │   ├── ranking_service.py
│   │   │   ├── reranker_service.py
│   │   │   ├── resume_parser.py
│   │   │   ├── retrieval_service.py
│   │   │   └── skill_gap_service.py
│   │   │
│   │   ├── config.py
│   │   └── main.py
│   │
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   │   ├── api/
│   │   │   │   ├── auth/
│   │   │   │   │   ├── login/route.ts
│   │   │   │   │   ├── logout/route.ts
│   │   │   │   │   ├── me/route.ts
│   │   │   │   │   └── register/route.ts
│   │   │   │   └── backend/
│   │   │   │       └── [...path]/route.ts
│   │   │   ├── dashboard/
│   │   │   │   ├── DashboardClient.tsx
│   │   │   │   └── page.tsx
│   │   │   ├── login/page.tsx
│   │   │   ├── register/page.tsx
│   │   │   ├── favicon.ico
│   │   │   ├── globals.css
│   │   │   ├── layout.tsx
│   │   │   └── page.tsx
│   │   ├── components/
│   │   │   └── ui/
│   │   │       └── button.tsx
│   │   └── lib/
│   │       ├── api.ts
│   │       ├── auth.ts
│   │       └── utils.ts
│   └── package.json
│
├── data/
├── docs/
├── evaluation/
│   ├── datasets/
│   ├── metrics/
│   ├── evaluate_agent.py
│   ├── evaluate_performance.py
│   ├── evaluate_ranking.py
│   ├── evaluate_resume_parser.py
│   ├── evaluate_retrieval.py
│   ├── evaluate_skill_gaps.py
│   └── run_all_evaluations.py
│
├── evaluation_results/
│   ├── agent_tool_evaluation.json
│   ├── performance_evaluation.json
│   ├── ranking_evaluation.json
│   ├── resume_parser_evaluation.json
│   ├── retrieval_evaluation.json
│   └── skill_gap_evaluation.json
│
├── vector_store/
├── .env.example
├── .gitignore
└── README.md
```

### Backend module responsibilities

  -----------------------------------------------------------------------
  Directory                           Responsibility
  ----------------------------------- -----------------------------------
  `agents/`                           LangGraph workflow, prompts, agent
                                      state, and tool definitions

  `api/`                              FastAPI endpoints for
                                      authentication, resumes, jobs, and
                                      AI features

  `core/`                             Security and authentication
                                      utilities

  `database/`                         Database connection and SQLAlchemy
                                      models

  `schemas/`                          Pydantic request and response
                                      schemas

  `services/`                         Resume parsing, profile extraction,
                                      embeddings, retrieval, ranking,
                                      reranking, and career analysis
  -----------------------------------------------------------------------

### Frontend module responsibilities

  -----------------------------------------------------------------------
  Directory                           Responsibility
  ----------------------------------- -----------------------------------
  `app/`                              Next.js application pages and
                                      routing

  `app/api/auth/`                     Login, logout, registration, and
                                      current-user routes

  `app/api/backend/`                  Proxy for requests to the FastAPI
                                      backend

  `app/dashboard/`                    Authenticated dashboard

  `components/ui/`                    Reusable UI components

  `lib/`                              API client, authentication helpers,
                                      and utilities
  -----------------------------------------------------------------------

### Supporting directories

  -----------------------------------------------------------------------
  Directory                           Purpose
  ----------------------------------- -----------------------------------
  `data/`                             Local application data and database
                                      files

  `docs/`                             Project documentation

  `evaluation/`                       Evaluation scripts, datasets, and
                                      metric implementations

  `evaluation_results/`               JSON reports produced by evaluation
                                      scripts

  `vector_store/`                     Local vector index and retrieval
                                      data
  -----------------------------------------------------------------------

The tree lists the source files and evaluation report filenames
identified during development. Local caches, virtual environments,
generated files, and `__pycache__` directories are intentionally
omitted.

------------------------------------------------------------------------

## Prerequisites

Install the following tools:

-   Python 3.12
-   Node.js and npm
-   Git
-   Ollama

Pull the local language model:

``` powershell
ollama pull llama3.1:8b
```

Make sure Ollama is running and the model is available before using
AI-powered features.

------------------------------------------------------------------------

## Local Installation and Setup

### 1. Clone the repository

``` powershell
git clone https://github.com/Dhanush145/ai-job-matching-agent
cd ai-job-matching-agent
```

Replace the placeholder with your actual GitHub repository URL.

### 2. Set up the backend

Run these commands from the project root:

``` powershell
py -3.12 -m venv venv312

.\venv312\Scripts\Activate.ps1

python -m pip install --upgrade pip

pip install -r backend\requirements.txt
```

Create a `backend/.env` file containing the configuration required by
`backend/app/config.py`.

Configure a strong JWT signing secret using the environment variable
name expected by your application, such as `JWT_SECRET_KEY`.

Do not commit `.env` files or secret values.

Start the backend:

``` powershell
cd backend

uvicorn app.main:app --reload
```

Backend base URL:

``` text
http://127.0.0.1:8000
```

Interactive API documentation:

``` text
http://127.0.0.1:8000/docs
```

### 3. Set up the frontend

Open a second terminal and navigate to the frontend:

``` powershell
cd frontend

npm install
```

Create `frontend/.env.local`:

``` env
BACKEND_URL=http://127.0.0.1:8000
```

Start the frontend:

``` powershell
npm run dev
```

Open the application:

``` text
http://localhost:3000
```

------------------------------------------------------------------------

## Main Backend API Modules

  Module                  Responsibility
  ----------------------- ----------------------------------------------
  `auth.py`               User registration, login, and authentication
  `resume.py`             Resume upload and candidate profile
  `jobs.py`               Job discovery and search
  `recommendations.py`    Personalized job recommendations
  `skill_gap.py`          Candidate skill-gap analysis
  `learning_roadmap.py`   Personalized learning roadmap
  `agent.py`              Conversational AI job assistant

For exact endpoint paths, HTTP methods, request schemas, and response
examples, use the live Swagger documentation at
`http://127.0.0.1:8000/docs`.

------------------------------------------------------------------------

## Job Recommendation Approach

The current hybrid ranking implementation combines four matching
signals:

  Matching component             Weight
  -------------------------- ----------
  Semantic similarity               45%
  Skill matching                    25%
  Experience compatibility          20%
  Location matching                 10%
  **Total**                    **100%**

The ranking service combines these signals to score and order retrieved
jobs. The retrieval workflow also includes cross-encoder reranking.

------------------------------------------------------------------------

## Evaluation and Performance Testing

JobPilot AI includes a separate evaluation package. The evaluation
scripts measure the existing application; they do not modify backend
logic or ranking weights.

### Evaluation modules

  -----------------------------------------------------------------------------
  Module                  Script                        Metrics
  ----------------------- ----------------------------- -----------------------
  10.1 Retrieval          `evaluate_retrieval.py`       Precision@K, Recall@K,
                                                        MRR

  10.2 Hybrid ranking     `evaluate_ranking.py`         NDCG@K, MRR

  10.3 Resume parsing     `evaluate_resume_parser.py`   Field-level extraction
                                                        accuracy

  10.4 Skill-gap analysis `evaluate_skill_gaps.py`      Missing-skill Jaccard
                                                        agreement

  10.5 Agent tool         `evaluate_agent.py`           Expected vs observed
  selection                                             tool accuracy

  10.6 Retrieval          `evaluate_performance.py`     Mean, minimum, maximum,
  performance                                           and p95 latency
  -----------------------------------------------------------------------------

### Initial evaluation results

The following results are from the current evaluation JSON reports.

  Evaluation                        Test cases   Result
  ------------------------------- ------------ --------
  Retrieval Precision@5              3 queries   0.3333
  Retrieval Recall@5                 3 queries   1.0000
  Retrieval MRR                      3 queries   1.0000
  Hybrid ranking NDCG@5                 1 case   0.9555
  Hybrid ranking MRR                    1 case   1.0000
  Resume field accuracy               1 resume   1.0000
  Skill-gap Jaccard agreement           1 case   1.0000
  Agent tool-selection accuracy        5 cases   1.0000

### Retrieval latency

FAISS retrieval was benchmarked with five iterations per query.

  ------------------------------------------------------------------------
  Query          Mean latency        Minimum        Maximum            p95
  ------------ -------------- -------------- -------------- --------------
  AI Engineer,        6.25 ms        5.27 ms        7.41 ms        7.41 ms
  Python,                                                   
  machine                                                   
  learning                                                  

  LLM                 6.65 ms        6.11 ms        7.41 ms        7.41 ms
  Engineer,                                                 
  RAG,                                                      
  LangChain                                                 

  Data                5.62 ms        5.07 ms        6.15 ms        6.15 ms
  Scientist,                                                
  statistics                                                
  ------------------------------------------------------------------------

These measurements cover the local FAISS retrieval function only. They
do not represent complete HTTP request, agent execution, or LLM response
latency.

### Interpreting the results

-   Retrieval achieved a mean Recall@5 of 1.0000 across the three
    labelled queries, while mean Precision@5 was 0.3333. This indicates
    that relevant labelled jobs were retrieved in the tested top-five
    results, but the result lists also contained non-relevant jobs.
-   Hybrid ranking achieved an NDCG@5 of 0.9555 on the single evaluated
    case.
-   Resume extraction matched all expected fields in the one evaluated
    resume.
-   Skill-gap output matched the expected missing-skill set in the one
    evaluated case.
-   Agent tool selection matched all five expected tool calls.

**Evaluation limitations:** These are initial, small-sample results, not
production accuracy claims. The resume, ranking, and skill-gap results
each use one evaluated case. The retrieval results use three queries,
and agent tool selection uses five cases. Expand the datasets and use
independently reviewed ground-truth labels before drawing broader
conclusions.

### Run the evaluation suite

From the project root:

``` powershell
.\venv312\Scripts\Activate.ps1

python evaluation\run_all_evaluations.py
```

Run individual modules:

``` powershell
python evaluation\evaluate_retrieval.py --k 5

python evaluation\evaluate_ranking.py

python evaluation\evaluate_resume_parser.py

python evaluation\evaluate_skill_gaps.py

python evaluation\evaluate_agent.py

python evaluation\evaluate_performance.py --iterations 5
```

Before running retrieval and performance evaluations, ensure that your
FAISS index has been built or refreshed using your existing indexing
workflow.

Some evaluation scripts require labelled datasets or actual observed
outputs. Populate and review those values before interpreting the
metrics.

### Evaluation report outputs

The scripts write JSON reports to `evaluation_results/`:

``` text
evaluation_results/
├── agent_tool_evaluation.json
├── performance_evaluation.json
├── ranking_evaluation.json
├── resume_parser_evaluation.json
├── retrieval_evaluation.json
└── skill_gap_evaluation.json
```

### Metric definitions

-   **Precision@K:** Relevant retrieved jobs in the top K divided by K.
-   **Recall@K:** Relevant retrieved jobs in the top K divided by all
    labelled relevant jobs.
-   **MRR:** Mean reciprocal rank of the first relevant result.
-   **NDCG@K:** Ranking quality measured against human-assigned
    relevance grades.
-   **Resume field accuracy:** Field-level comparisons against reviewed
    expected values.
-   **Skill-gap Jaccard:** Intersection divided by union of expected and
    actual missing-skill sets.
-   **Tool-selection accuracy:** Correct observed tool calls divided by
    labelled tool-selection cases.
-   **Retrieval latency:** Wall-clock time around the FAISS retrieval
    function.

------------------------------------------------------------------------

## Authentication and Data Isolation

JobPilot AI uses JWT-based authentication.

-   Users register and log in through the backend.
-   Passwords are hashed using Argon2.
-   The backend issues JWT access tokens.
-   The frontend stores the token in an HttpOnly cookie through Next.js
    API routes.
-   Protected backend endpoints validate authentication.
-   Candidate records are associated with their owning users.
-   Candidate-specific operations verify both candidate ID and
    authenticated user ID.

The backend must enforce ownership for every candidate-specific
operation. A candidate ID supplied by the browser must never be treated
as proof of authorization.

------------------------------------------------------------------------

## Security Guidelines

Do not commit:

-   `.env` or `.env.local` files.
-   JWT secrets, API keys, or passwords.
-   SQLite database files and backups.
-   Private resumes or personal information.
-   Python virtual environments.
-   Frontend dependencies and generated build folders.
-   Private vector indexes or checkpoint databases.

Recommended `.gitignore` entries:

``` gitignore
# Environment variables and secrets
.env
.env.*
!.env.example

# Python
__pycache__/
*.py[cod]
.venv/
venv/
venv312/

# Databases and local data
*.db
*.sqlite
*.sqlite3
data/

# Frontend
node_modules/
.next/
out/

# IDE and operating system
.vscode/
.DS_Store
```

Review your existing `.gitignore` before changing it. Keep any
intentionally versioned example configuration files free of secrets.

------------------------------------------------------------------------

## Testing Checklist

-   [x] User registration
-   [x] User login and authentication
-   [x] Resume upload and profile extraction
-   [x] Saved profile retrieval after refreshing
-   [x] Job search
-   [x] Personalized job recommendations
-   [x] Skill-gap analysis
-   [x] Learning roadmap generation
-   [x] AI agent chat
-   [x] Multi-user data isolation
-   [x] Unauthorized API request handling
-   [x] Initial evaluation scripts and JSON reports

------------------------------------------------------------------------

## Future Improvements

-   Expand evaluation datasets with more independently reviewed
    examples.
-   Improve retrieval precision and job relevance.
-   Evaluate ranking across more candidate profiles and job categories.
-   Add automated backend and frontend test suites.
-   Improve job-data ingestion and index refresh workflows.
-   Evaluate complete API and agent response latency.
-   Improve AI response quality and tool-use reliability.
-   Add structured logging and error handling.
-   Add broader documentation and reproducible experiment records.

------------------------------------------------------------------------

## Author

**Dhanush N**

GitHub: [@Dhanush145](https://github.com/Dhanush145)

------------------------------------------------------------------------

*JobPilot AI --- Making job discovery and career development smarter
with AI.*
