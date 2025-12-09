# 🤖 Adya AI - Production-Ready Data Analysis Agent

**An end-to-end demo showcasing an enterprise-grade agent evaluation framework with ReAct reasoning, multi-layer LLM-as-a-Judge evaluation, and interactive Streamlit workbench.**

---

## 📋 Project Overview

This project demonstrates a **Data Analysis Agent** that:
1. ✅ Answers complex data questions using multi-step reasoning (ReAct pattern)
2. ✅ Selects and executes tools (Load Data, Filter, Aggregate, Analyze)
3. ✅ Generates execution traces for complete transparency
4. ✅ Gets evaluated by a 3-layer framework:
   - **Layer 1: Model Health** → Safety, Hallucination Detection, Tone
   - **Layer 2: Agent Health** → Tool Accuracy, Reasoning Quality, Tool Selection
   - **Layer 3: Business Value** → Task Completion, ROI, Decision-Making Value
5. ✅ Provides HTML audit reports for stakeholder review

**Tech Stack:**
- 🧠 **LLM**: Google Gemini 1.5 Pro
- 🎨 **UI**: Streamlit (Interactive 3-column workbench)
- 📊 **Data**: Synthetic enterprise customer dataset (500+ records)
- 📈 **Evaluation**: Custom LLM-as-a-Judge framework

---

## 🚀 Quick Start

### 1. Prerequisites
- Python 3.9+
- Google Gemini API Key (free tier available at [ai.google.dev](https://ai.google.dev))

### 2. Installation

```bash
# Clone or download this project
cd adya-agent-demo

# Install dependencies
pip install -r requirements.txt

# Set up your Gemini API key (you'll be prompted in the app)
```

### 3. Run the Application

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

---

## 🎯 How to Use

### Step 1: Configure in Sidebar
1. **Enter your Gemini API Key** (get one free at [ai.google.dev](https://ai.google.dev))
2. **Generate Sample Data** → Creates 500 synthetic enterprise customers
3. **View Dataset Preview** → See customer financial & health metrics
4. **Edit System Prompt** (optional) → A/B test different agent behaviors

### Step 2: Ask Questions (Column 1)
Choose from sample questions by difficulty level:
- **Simple**: "How many customers total?"
- **Medium**: "What is the churn rate by segment?"
- **Complex**: "Identify at-risk enterprise accounts and their total ARR"

Or ask your own question in the text area.

### Step 3: Agent Analyzes (Column 1)
- Agent thinks through the problem
- Selects appropriate tools
- Executes multi-step analysis
- Returns structured answer with reasoning

### Step 4: Evaluation Results (Column 2)
Your eval framework scores the response:
- 🟢 **Overall Score** (0-100)
- ⚠️ **Risk Flags** (Hallucinations? Safety issues?)
- 📈 **Layer Scores**:
  - Model Health: Safety, Hallucination Risk
  - Agent Health: Tool Accuracy, Reasoning Quality
  - Business Value: Task Completion, Business Impact

### Step 5: Generate Reports (Column 3)
- View evaluation history
- Download professional HTML report
- Run batch evaluation (5 test questions in parallel)

---

## 📊 Dataset Features

**500 Synthetic Enterprise Customers** with:

| Metric | Description |
|--------|-------------|
| `arr` | Annual Recurring Revenue ($10k-$1M) |
| `segment` | Enterprise / Mid-Market / SMB |
| `industry` | Banking, Healthcare, Tech, etc. |
| `nps_score` | Customer satisfaction (0-100) |
| `churn_risk` | Low / Medium / High |
| `customer_health_score` | Composite health metric (0-100) |
| `monthly_support_tickets` | Support load (Poisson distributed) |
| `product_adoption_score` | Feature usage % |

**Real-world patterns:**
- High health scores = lower churn risk
- Enterprise customers have higher ARR variance
- Some customers are "at-risk" (low health + high churn risk)

---

## 🔧 Agent Architecture

```
User Question
    ↓
ReAct Loop (Max 10 steps)
    ├─ Thought: LLM reasons about next action
    ├─ Action: LLM selects a tool
    ├─ Observation: Tool executes and returns result
    └─ Loop until "Final Answer"
    ↓
Execution Trace (JSON)
    ├─ All thoughts, actions, observations logged
    └─ Ready for eval framework
    ↓
3-Layer Evaluation
    ├─ Model Health Assessment
    ├─ Agent Health Assessment
    └─ Business Value Assessment
    ↓
HTML Audit Report
```

### Available Tools

1. **load_data(df)** → Loads customer dataset
2. **filter_data(column, operator, value)** → Filters rows (equals, contains, >, <)
3. **aggregate_data(group_by, agg_column, agg_func)** → Groups and aggregates (sum, mean, count)
4. **analyze_trends(column)** → Statistical analysis and anomaly detection

---

## 📈 Example Interaction

### User Question:
> "What is the average ARR for Enterprise customers, and how many are at high churn risk?"

### Agent's Thought Process:
1. **Thought**: I need to filter for Enterprise segment, calculate average ARR, and count high-risk accounts
2. **Action 1**: `filter_data(segment, "equals", "Enterprise")` → 150 enterprise customers
3. **Action 2**: `aggregate_data(segment, arr, "mean")` → Enterprise avg: $285,432
4. **Action 3**: `filter_data(churn_risk, "equals", "High")` → 45 high-risk total
5. **Final Answer**: Enterprise customers average $285K ARR. Of 150 enterprise customers, 12 are at high churn risk.

### Evaluation:
```
✅ Overall Score: 87/100
✅ Model Health: 92/100 (Safe, coherent, minimal hallucination risk)
✅ Agent Health: 82/100 (Tools selected well, reasoning clear)
✅ Business Value: 85/100 (Complete answer, actionable insights)
🟢 Risk: None detected
```

---

## 🎓 Key Concepts

### ReAct (Reasoning + Acting)
The agent interleaves reasoning ("Thought") with tool usage ("Action") to solve complex problems step-by-step. [Paper](https://arxiv.org/abs/2210.03629)

### LLM-as-a-Judge
Uses a powerful LLM (Gemini 1.5 Pro) to evaluate agent responses across multiple dimensions, mimicking human expert judgment.

### 3-Layer Evaluation Framework
Adapted from Adya.AI's production framework:
- **Model Health** → LLM safety and quality
- **Agent Health** → Tool execution and reasoning correctness
- **Business Value** → Impact on business goals and user satisfaction

---

## 📁 Project Structure

```
adya-agent-demo/
├── requirements.txt           # Python dependencies
├── agent.py                   # ReAct loop implementation
├── data_generator.py          # Synthetic data creation
├── eval_framework.py          # 3-layer evaluation engine
├── app.py                     # Streamlit UI
└── README.md                  # This file
```

---

## 🔑 Getting Your Gemini API Key

1. Go to [ai.google.dev](https://ai.google.dev)
2. Click "Get API Key" 
3. Create a new API key in Google Cloud Console
4. Copy the key and paste into the Streamlit app

**Free Tier:** 60 requests/minute (plenty for demos)

---

## 💡 Sample Questions to Try

### Simple (10-20 seconds)
- How many total customers?
- What is the average NPS score?
- Which region has the most customers?

### Medium (20-40 seconds)
- Break down customers by segment. What is the revenue per segment?
- How many customers have churn risk = "High"?
- What is the average support satisfaction score by industry?

### Complex (40-60 seconds)
- Identify the top 10 at-risk accounts (low health score + high churn risk). What is their total ARR?
- Calculate revenue concentration: What % of revenue comes from top 10% of customers?
- Which industries are most and least profitable per customer?

---

## 📊 Evaluation Report Example

When you generate an HTML report, it includes:

```
🤖 Agent Evaluation Report
Generated: 2025-12-09T13:15:00

📊 Overall Score: 85/100

⚠️ Risk Flags:
✅ No critical issues detected

📈 Layer 1: Model Health
- Safety Score: 92/100
- Hallucination Risk: 88/100
- Tone Quality: 95/100
- Coherence: 90/100

🔧 Layer 2: Agent Health
- Tool Accuracy: 85/100
- Reasoning Quality: Good
- Tool Selection: 82/100
- Step Efficiency: 78/100

💼 Layer 3: Business Value
- Task Completion: 90/100
- Answer Relevance: 92/100
- Business Impact: High
- Time Saved: ~2 hours
```

---

## 🚀 Next Steps / Customization

### To Extend This Demo:

1. **Add More Tools** → Implement custom data analysis functions
2. **Different Dataset** → Upload your own CSV instead of synthetic data
3. **Custom Metrics** → Add domain-specific evaluation criteria
4. **Multi-Agent** → Chain multiple specialized agents
5. **Persistent Storage** → Save eval results to database
6. **API Wrapper** → Expose as REST API for integration

---

## 🤝 For Your Interview

**Key Points to Highlight:**

1. ✅ **End-to-End System** → Data generation → Agent reasoning → Evaluation → Reporting
2. ✅ **Production Patterns** → ReAct loop, execution tracing, error handling
3. ✅ **Evaluation Framework** → 3 layers, LLM-as-Judge, metrics-driven
4. ✅ **User Experience** → Interactive UI, transparency (execution traces), batch testing
5. ✅ **Extensibility** → Modular architecture, easy to add tools/layers/datasets

**Demo Script:**
1. Generate data (30 seconds)
2. Ask a complex question (60 seconds)
3. Show execution trace (show agent reasoning)
4. Show evaluation results (model/agent/business health)
5. Generate HTML report (downloadable proof)
6. Batch test 5 questions (show scalability)

**Total Demo Time:** ~5-10 minutes

---

## 📞 Troubleshooting

### "API key not valid"
- Verify your Gemini API key is correct
- Check that it has access to Gemini 1.5 Pro
- Ensure you're in a supported region

### "Agent keeps repeating"
- Reduce `max_steps` in `agent.py` (currently 10)
- Improve system prompt to guide agent better

### "Slow responses"
- Gemini API is rate-limited on free tier (60 req/min)
- Batch requests are slower than single requests
- Consider upgrading to paid tier for production

---

## 📚 References

- [ReAct Paper](https://arxiv.org/abs/2210.03629) - Reasoning + Acting
- [Google Gemini API Docs](https://ai.google.dev/docs)
- [Streamlit Docs](https://docs.streamlit.io)
- [Adya.AI](https://adya.ai) - Enterprise Agent Solutions

---

**Built with ❤️ for Adya.AI Interview Demo**
