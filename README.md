# Task 10: Automated AI Data Analyst Agent

This repository contains the source code for an automated AI agent that synthesizes the entire research workflow from Tasks 5 through 9. The agent ingests a raw dataset and produces a complete, validated, and ethically-sound stakeholder report.

### 1. Project Objective

The goal of this capstone project was to automate the responsible AI data analysis pipeline. The agent performs the following steps programmatically:
1.  **Ingests and Sanitizes Data:** Loads a raw CSV and anonymizes personally identifiable information (PII).
2.  **Performs Statistical Analysis:** Calculates key descriptive statistics and quantifies uncertainty using bootstrapping.
3.  **Generates Narrative with an LLM:** Calls an LLM using bias-mitigation techniques (e.g., role-playing, demanding balance) to generate a narrative summary.
4.  **Assembles a Final Report:** Combines the statistical findings, generated narrative, and ethical considerations into a structured Markdown report for stakeholders.

### 2. How to Run the Agent

**Prerequisites:**
*   Python 3.9+
*   Access to an LLM API (OpenAI or Anthropic) with a valid API key.

**Step 1: Setup**
1.  Clone this repository and navigate into the directory.
2.  Install the required Python libraries:
    ```bash
    pip install -r requirements.txt
    ```
3.  Create a `.env` file in the root directory and add your API key:
    ```
    OPENAI_API_KEY="your_api_key_here"
    ```
4.  Create a `data/` folder and place your raw CSV file inside (e.g., `player_stats.csv`).

**Step 2: Run the Agent**
Execute the main agent script from your terminal:
```bash
python agent.py