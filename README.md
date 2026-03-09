# AI SOW Contract Analysis Agent (CGCS Framework)

## Project Overview

This project is an **AI-powered contract analysis assistant** designed to evaluate **Statements of Work (SOW)** for potential risks, ambiguities, and business alignment issues.

The system reads a **SOW PDF document**, extracts the text, and performs a structured legal and operational analysis using a **four-stage evaluation framework:**

**CGCS Framework**

* **Content**
* **Specificity**
* **Clarity**
* **Goals**

The final result is a **professional structured report** that helps legal teams, delivery managers, and account stakeholders quickly identify risks and negotiation points before signing a contract.

---

## Problem This Project Solves

SOW contracts in IT services are often long and complex. Important issues such as:

* Missing liability caps
* Ambiguous responsibilities
* Weak SLA definitions
* Intellectual property risks
* Poorly defined escalation paths

can lead to **financial loss, delivery disputes, or legal exposure**.

Manual review takes time and may miss hidden risks.

This AI system automates the **initial contract risk review process**, helping stakeholders identify critical issues faster.

---

## Key Features

### 1. PDF Contract Extraction

The system reads a **SOW PDF file** and extracts the text using the `pypdf` library.

### 2. CGCS AI Analysis Framework

The contract is evaluated through four structured stages:

#### Content Analysis

Checks if the contract contains essential clauses:

* obligations
* liability caps
* IP ownership
* compliance
* SLAs
* scope definitions

#### Specificity Analysis

Evaluates accountability and measurability:

* role ownership
* timeline clarity
* KPI definitions
* escalation processes
* breach notification triggers

#### Clarity Analysis

Detects ambiguous or risky legal language:

* undefined terms
* vague conditional phrasing
* conflicting clauses
* exploitable wording

#### Goals & Action Plan

Provides actionable recommendations:

* priority risk areas
* clause improvements
* negotiation strategies
* go/no-go decision guidance

---

## Architecture Overview

Workflow of the system:

```
SOW PDF
   │
   ▼
PDF Text Extraction
   │
   ▼
AI Analysis Pipeline (CGCS)
   │
   ├── Content Review
   ├── Specificity Review
   ├── Clarity Review
   └── Goal & Risk Strategy
   │
   ▼
Structured AI Report
   │
   ▼
Professional PDF Output
```

---

## Technologies Used

* **Python**
* **LangChain**
* **OpenAI GPT-4o Mini**
* **pypdf**
* **ReportLab**
* **Dotenv**

---

## Project Structure

```
project_folder/
│
├── CGCS_prompt.py          # Prompt templates for AI analysis
├── main.py                 # Main agent execution pipeline
├── requirements.txt        # Python dependencies
├── SOW_Sample.pdf          # Example contract
├── .env                    # API key (not uploaded to GitHub)
└── README.md
```

---

## How the System Works

1. User provides a **path to a SOW PDF file**
2. The system extracts the contract text
3. The AI agent runs **four analysis chains**
4. Each chain evaluates a different contract risk dimension
5. The results are compiled into a **structured report**
6. The report is exported as a **professional PDF document**

---

## How to Run the Project

### 1. Clone the repository

```
git clone https://github.com/yourusername/sow-analysis-ai.git
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Add your OpenAI API key

Create a `.env` file:

```
OPENAI_API_KEY=your_api_key_here
```

### 4. Run the program

```
python main.py
```

### 5. Provide the SOW file path

Example:

```
Enter the full path of the SOW PDF file:
SOW_Sample.pdf
```

The system will generate a **structured analysis PDF report**.

---

## Example Output

The generated report includes:

* Contract coverage analysis
* Risk ratings
* Clause evaluations
* Suggested improvements
* Negotiation strategy
* Go / No-Go recommendation

---

## Potential Use Cases

This system can assist:

* Legal teams reviewing contracts
* IT services delivery managers
* Pre-sales and account teams
* Risk and compliance analysts
* Contract negotiation teams

---

## Future Improvements

Possible enhancements include:

* multi-document contract comparison
* SharePoint / document repository integration
* clause detection using embeddings
* risk scoring dashboards
* web UI for uploading contracts
* automated redlining suggestions

---

## Author

**Sanjana Nayak**

AI & Data Enthusiast | Building AI-powered tools for real-world business problems.

This project was developed to explore how **large language models can assist in legal document analysis and risk detection in IT service contracts.**

---
