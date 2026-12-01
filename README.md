# JobPilot AI

### AI-Powered Job Matching and Recommendation Agent

JobPilot AI is a full-stack AI-powered recruitment and career assistance platform that helps candidates discover relevant job opportunities through resume analysis, semantic job matching, personalized recommendations, skill-gap analysis, and AI-generated learning roadmaps.

The platform uses a conversational AI agent to help candidates explore job opportunities and make informed career decisions.

**Project Status:** In Progress  
**Development Environment:** Local

---

## Features

### 1. User Authentication
- User registration and login.
- JWT-based authentication.
- Password hashing using Argon2.
- Protected dashboard.
- HttpOnly cookie-based token storage through Next.js API routes.

### 2. Resume Processing
- Upload candidate resumes.
- Extract structured information from resumes.
- Identify candidate skills, education, experience, and preferences.
- Automatically retrieve the authenticated user's saved profile.

### 3. AI-Powered Job Recommendations
- Semantic job matching.
- Candidate and job skill compatibility.
- Experience compatibility.
- Location preference matching.
- Hybrid job-ranking system.
- Cross-encoder reranking.

### 4. Skill-Gap Analysis
- Compare candidate skills against job requirements.
- Identify missing skills.
- Highlight relevant skills to improve employability.

### 5. Personalized Learning Roadmap
- Generate learning recommendations based on skill gaps.
- Organize learning into a structured roadmap.
- Suggest relevant topics and skills for career development.

### 6. Conversational AI Agent
- LangGraph-powered agent workflow.
- Tool calling and candidate-aware interactions.
- Conversational assistance for job discovery and recommendations.

### 7. Multi-User Data Isolation
- Associate candidate profiles with authenticated users.
- Restrict candidate-specific API operations to the owning user.
- Prevent unauthorized access to other users' candidate data.

---

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python 3.12, TypeScript |
| Backend | FastAPI |
| Frontend | Next.js 16, React 19 |
| Styling | Tailwind CSS |
| Database | SQLite, SQLAlchemy |
| Authentication | JWT, Argon2 |
| AI Agent Framework | LangGraph |
| Local LLM | Ollama, Llama 3.1 8B |
| Embeddings | Sentence Transformers |
| Vector Search | FAISS |
| Retrieval | Semantic Retrieval |
| Ranking | Hybrid Ranking, Cross-Encoder Reranking |
| API Communication | Axios, REST APIs |
| Development Tools | Git, GitHub, VS Code |

---

## System Architecture

```text
                  JOBPILOT AI
                       |
          +------------+------------+
          |                         |
      FRONTEND                   BACKEND
     Next.js 16                 FastAPI
          |                         |
          |                    +----+-----+
          |                    |          |
     React Dashboard       Authentication  APIs
          |                    |          |
          |                 JWT / User   Resume
          |                  Security    Jobs
          |                               Recommendations
          |                               Skill Gap
          |                               Learning Roadmap
          |                               AI Agent
          |                                    |
          |                         +----------+----------+
          |                         |                     |
          |                    LangGraph               Services
          |                         |                     |
          |                    Ollama LLM          Embeddings
          |                    Llama 3.1           Retrieval
          |                                        Ranking
          |                                        Reranking
          |                                             |
          +---------------- API Proxy ------------------+
                                                        |
                                                  SQLite Database
                                                  FAISS Vector Store
```

---

## Project Structure

```text
ai-job-matching-agent/
│
├── backend/
│   │
│   ├── app/
│   │   │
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
│   │
│   ├── src/
│   │   │
│   │   ├── app/
│   │   │   ├── api/
│   │   │   │   ├── auth/
│   │   │   │   │   ├── login/
│   │   │   │   │   │   └── route.ts
│   │   │   │   │   ├── logout/
│   │   │   │   │   ├── me/
│   │   │   │   │   └── register/
│   │   │   │   │
│   │   │   │   └── backend/
│   │   │   │       └── [...path]/
│   │   │   │           └── route.ts
│   │   │   │
│   │   │   ├── dashboard/
│   │   │   │   ├── DashboardClient.tsx
│   │   │   │   └── page.tsx
│   │   │   │
│   │   │   ├── login/
│   │   │   │   └── page.tsx
│   │   │   │
│   │   │   ├── register/
│   │   │   │   └── page.tsx
│   │   │   │
│   │   │   ├── favicon.ico
│   │   │   ├── globals.css
│   │   │   ├── layout.tsx
│   │   │   └── page.tsx
│   │   │
│   │   ├── components/
│   │   │   └── ui/
│   │   │       └── button.tsx
│   │   │
│   │   └── lib/
│   │       ├── api.ts
│   │       ├── auth.ts
│   │       └── utils.ts
│   │
│   └── package.json
│
├── data/
├── docs/
├── evaluation/
├── evaluation_results/
├── vector_store/
│
├── .env.example
├── .gitignore
└── README.md
```

### Backend Module Responsibilities

| Module | Responsibility |
|---|---|
| `agents/` | LangGraph workflow, agent prompts, state, and tool definitions |
| `api/` | REST API endpoints for authentication, resumes, jobs, and AI features |
| `core/` | Security and authentication utilities |
| `database/` | Database connection and SQLAlchemy models |
| `schemas/` | Pydantic request and response models |
| `services/` | Resume parsing, embeddings, retrieval, ranking, reranking, and career analysis |

### Frontend Module Responsibilities

| Module | Responsibility |
|---|---|
| `app/` | Next.js application pages and routing |
| `app/api/auth/` | Authentication-related API routes |
| `app/api/backend/` | Backend API proxy |
| `app/dashboard/` | Authenticated dashboard |
| `components/ui/` | Reusable UI components |
| `lib/` | API client, authentication helpers, and utilities |

### Supporting Directories

| Directory | Purpose |
|---|---|
| `data/` | Local application data and database files |
| `docs/` | Project documentation |
| `evaluation/` | Recommendation evaluation resources |
| `evaluation_results/` | Evaluation outputs |
| `vector_store/` | Local vector indexing and retrieval data |

---

## Prerequisites

Install the following before running the application:

- Python 3.12
- Node.js and npm
- Git
- Ollama

Download the local language model:

```powershell
ollama pull llama3.1:8b
```

Ensure Ollama is running before using AI-powered features.

---

## Installation and Setup

### 1. Clone the Repository

```powershell
git clone https://github.com/Dhanush145/ai-job-matching-agent.git

cd ai-job-matching-agent
```

Replace the repository URL if your GitHub repository uses a different name.

### 2. Backend Setup

Navigate to the backend:

```powershell
cd backend
```

Create and activate the Python virtual environment:

```powershell
py -3.12 -m venv ..\venv312

..\venv312\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install --upgrade pip

pip install -r requirements.txt
```

Create a `backend/.env` file containing the configuration required by your backend.

Configure a strong JWT secret using the environment variable name expected by your application, such as `JWT_SECRET_KEY`.

Do not commit environment files or secret values.

Start the backend:

```powershell
uvicorn app.main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

### 3. Frontend Setup

Open a second terminal and navigate to the frontend:

```powershell
cd frontend
```

Install dependencies:

```powershell
npm install
```

Create a `frontend/.env.local` file:

```env
BACKEND_URL=http://127.0.0.1:8000
```

Start the frontend:

```powershell
npm run dev
```

Open the application:

```text
http://localhost:3000
```

---

## Main API Modules

| API Module | Functionality |
|---|---|
| `auth.py` | User registration, login, and authentication |
| `resume.py` | Resume upload and candidate profile management |
| `jobs.py` | Job discovery and search |
| `recommendations.py` | Personalized job recommendations |
| `skill_gap.py` | Candidate skill-gap analysis |
| `learning_roadmap.py` | Personalized learning roadmap |
| `agent.py` | Conversational AI job assistant |

For exact endpoint paths, HTTP methods, request formats, and response schemas, visit:

`http://127.0.0.1:8000/docs`

---

## Job Recommendation Approach

The recommendation system combines multiple matching signals to rank job opportunities.

The current ranking weights are:

| Matching Component | Weight |
|---|---:|
| Semantic Similarity | 45% |
| Skill Matching | 25% |
| Experience Compatibility | 20% |
| Location Matching | 10% |
| **Total** | **100%** |

The ranking pipeline evaluates candidate and job compatibility using these components. Cross-encoder reranking is also included in the retrieval workflow.

---

## Authentication and Data Isolation

JobPilot AI uses JWT-based authentication.

- Users register and log in through the backend.
- Passwords are hashed using Argon2.
- The backend issues JWT access tokens.
- The frontend stores the authentication token in an HttpOnly cookie through Next.js API routes.
- Protected backend endpoints validate authentication.
- Candidate profiles are associated with their owning users.
- Candidate-specific API operations verify both candidate ID and authenticated user ID.

The backend is responsible for enforcing data ownership. A candidate ID supplied by the frontend must never be treated as proof of authorization.

---

## Security Guidelines

Never commit the following files or information:

- `.env` and `.env.local`
- JWT secrets and API keys
- SQLite database files and backups
- Private resumes and personal information
- Python virtual environments
- Generated frontend build folders

Recommended `.gitignore` entries:

```gitignore
# Environment variables
.env
.env.*
!.env.example

# Python
__pycache__/
*.py[cod]
.venv/
venv/
venv312/

# Database and local data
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

Review your existing `.gitignore` before changing it, and keep any intentionally versioned example configuration files free of secrets.

---

## Testing Checklist

- [x] User registration
- [x] User login and authentication
- [x] Resume upload and profile extraction
- [x] Saved profile retrieval after refreshing
- [x] Job search
- [x] Personalized job recommendations
- [x] Skill-gap analysis
- [x] Learning roadmap generation
- [x] AI agent chat
- [x] Multi-user data isolation
- [x] Unauthorized API request handling

---

## Future Improvements

- Automated backend and frontend testing.
- Recommendation accuracy and ranking evaluation.
- Improved job-data ingestion and indexing.
- Better AI response evaluation.
- Enhanced agent memory and tool calling.
- Structured logging and error handling.
- More comprehensive documentation.
- Production database and deployment configuration.

---

## Author

**Dhanush N**

GitHub: [@Dhanush145](https://github.com/Dhanush145)

---

*JobPilot AI — Making job discovery and career development smarter with AI.*