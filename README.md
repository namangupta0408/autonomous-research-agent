

# Autonomous Research Agent

An AI-powered autonomous research system that performs multi-step research, critiques its own findings, generates follow-up research tasks, and produces structured research reports using local LLMs.

---

##  Features

* Multi-step research planning
* Wikipedia-based information retrieval
* Web search integration (DDGS)
* Local LLM-powered summarization using Llama 3.2
* LLM-powered reflection and quality review
* Automatic follow-up query generation
* Autonomous re-research loop
* Markdown report generation
* Streamlit user interface

---

## Architecture

```text
User Query
     ↓
Planner Agent
     ↓
Research Agent
     ↓
Wikipedia Search
     ↓
Web Search
     ↓
LLM Summarizer
     ↓
LLM Reflection Agent
     ↓
Follow-Up Query Generator
     ↓
Autonomous Re-Research
     ↓
Final Research Report
```

---

##  Project Structure

```text
autonomous-research-agent/
│
├── app.py
├── streamlit_app.py
├── planner.py
├── researcher.py
├── summarizer.py
├── reflection.py
├── followup.py
├── writer.py
├── requirements.txt
├── README.md
└── research_report.md
```

---

##  Technologies Used

* Python
* Ollama
* Llama 3.2
* Streamlit
* Wikipedia API
* DDGS (DuckDuckGo Search)
* Markdown Report Generation

---

##  Agent Workflow

### 1. Planner Agent

Breaks a user topic into multiple research tasks.

Example:

```text
Semiconductor Supply Chain
```

becomes

```text
Semiconductor Supply Chain
Semiconductor Supply Chain History
Semiconductor Supply Chain Applications
Semiconductor Supply Chain Advantages
Semiconductor Supply Chain Future
```

---

### 2. Research Agent

Collects information from external knowledge sources.

Sources:

* Wikipedia
* Web Search

---

### 3. Summarizer Agent

Uses a local Llama 3.2 model through Ollama to generate a concise research summary.

---

### 4. Reflection Agent

Analyzes research quality and identifies:

* Missing topics
* Weak sections
* Information gaps

---

### 5. Follow-Up Agent

Generates additional research queries based on reflection feedback.

Example:

```text
Missing climate risks
```

becomes

```text
How can climate change impact semiconductor supply chains?
```

---

### 6. Autonomous Re-Research

The agent automatically performs additional research on generated follow-up tasks.

---

### 7. Report Generator

Creates a structured markdown research report.

Output:

```text
research_report.md
```

---

##  Installation

Clone the repository:

```bash
git clone https://github.com/your-username/autonomous-research-agent.git
```

Move into the project directory:

```bash
cd autonomous-research-agent
```

Create virtual environment:

```bash
python3.11 -m venv venv
```

Activate environment:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

##  Install Ollama

Install Ollama:

https://ollama.com

Pull Llama 3.2:

```bash
ollama pull llama3.2
```

Verify:

```bash
ollama list
```

---

##  Run Terminal Version

```bash
python app.py
```

Example:

```text
Research Topic:
Semiconductor Supply Chain
```

---

##  Run Streamlit Interface

```bash
streamlit run streamlit_app.py
```

---

##  Example Output

The system automatically:

1. Creates a research plan
2. Collects information
3. Generates summaries
4. Critiques research quality
5. Creates follow-up research tasks
6. Performs additional research
7. Produces a final report

---

##  Future Improvements

* PDF report generation
* ArXiv research integration
* Multi-agent orchestration using LangGraph
* Citation support
* Knowledge graph generation
* Vector database integration
* Multi-source verification

---

##  Author

Naman Gupta

Production and Industrial Engineering
IIT Delhi

---

##  Project Goal

To explore Agentic AI systems that can autonomously plan, research, evaluate, and improve their own outputs using local large language models.
