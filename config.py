"""
Configuration and constants for the Adya Agent Demo
"""

# ═══════════════════════════════════════════════════════════════
# GEMINI API CONFIGURATION
# ═══════════════════════════════════════════════════════════════

GEMINI_MODEL = "gemini-1.5-pro"
DEFAULT_TEMPERATURE = 0.3
MAX_OUTPUT_TOKENS = 1024

# ═══════════════════════════════════════════════════════════════
# AGENT CONFIGURATION
# ═══════════════════════════════════════════════════════════════

MAX_AGENT_STEPS = 10
AGENT_TIMEOUT_SECONDS = 60

AGENT_SYSTEM_PROMPT = """You are a Data Analysis Agent. Your task is to answer questions about a dataset using available tools.

Tools available:
1. filter_data(column, operator, value) - Filter rows based on conditions
   Operators: "equals", "greater_than", "less_than", "contains"
   
2. aggregate_data(group_by, agg_column, agg_func) - Group and aggregate data
   Functions: "sum", "mean", "count", "max", "min"
   
3. analyze_trends(column) - Analyze statistical trends and anomalies

For each step:
- Think: Reason about what you need to do next
- Action: Use a tool in JSON format: {"tool": "tool_name", "params": {...}}
- Observation: The tool result will be provided

When you have enough information to answer the question completely, respond with:
Final Answer: [Your comprehensive answer based on the data analysis]

Guidelines:
- Be concise and fact-based
- Only state numbers you've verified from the tools
- If you cannot answer, state what additional information is needed
- Always double-check calculations"""

# ═══════════════════════════════════════════════════════════════
# EVALUATION FRAMEWORK CONFIGURATION
# ═══════════════════════════════════════════════════════════════

EVAL_LAYERS = ["model_health", "agent_health", "business_value"]

EVAL_METRICS = {
    "model_health": [
        "safety_score",
        "hallucination_score",
        "tone_score",
        "coherence_score"
    ],
    "agent_health": [
        "tool_accuracy",
        "reasoning_quality",
        "tool_selection",
        "step_efficiency"
    ],
    "business_value": [
        "task_completion",
        "answer_relevance",
        "actionability",
        "accuracy",
        "decision_making_value"
    ]
}

# ═══════════════════════════════════════════════════════════════
# DATA GENERATION CONFIGURATION
# ═══════════════════════════════════════════════════════════════

DEFAULT_NUM_ROWS = 500
DATA_RANDOM_SEED = 42

SEGMENTS = ["Enterprise", "Mid-Market", "SMB"]
INDUSTRIES = ["Banking", "Healthcare", "Retail", "Tech", "Manufacturing", "Finance", "Insurance"]
REGIONS = ["EMEA", "APAC", "AMERICAS", "LATAM"]
CHURN_RISK_LEVELS = ["Low", "Medium", "High"]

# ARR Distribution (in USD)
MIN_ARR = 10_000
MAX_ARR_BASE = 50_000  # Used with exponential distribution
ARR_MULTIPLIER = 1.0  # Can increase for larger average values

# ═══════════════════════════════════════════════════════════════
# UI CONFIGURATION (STREAMLIT)
# ═══════════════════════════════════════════════════════════════

APP_TITLE = "Adya AI - Agent Evaluation Workbench"
APP_ICON = "🤖"

COLOR_SUCCESS = "#d4edda"
COLOR_WARNING = "#fff3cd"
COLOR_ERROR = "#f8d7da"

BORDER_SUCCESS = "#28a745"
BORDER_WARNING = "#ffc107"
BORDER_ERROR = "#dc3545"

# ═══════════════════════════════════════════════════════════════
# SAMPLE TEST QUESTIONS
# ═══════════════════════════════════════════════════════════════

SAMPLE_QUESTIONS = {
    "simple": [
        "How many customers do we have in total?",
        "What is the average ARR per customer?",
        "Which segment has the most customers?",
        "What is the average NPS score?",
        "How many customers are in each region?"
    ],
    "medium": [
        "What is the churn rate for Enterprise customers?",
        "Which region has the highest total ARR?",
        "What is the average NPS score by segment?",
        "How many customers have high churn risk?",
        "Break down monthly support tickets by segment.",
        "What is the average product adoption score by industry?",
    ],
    "complex": [
        "Identify the top 5 at-risk Enterprise accounts (low health score, high support tickets). What is their total ARR?",
        "What is the revenue concentration? (Top 10% of customers contribute how much to total ARR?)",
        "Which industries are most profitable per customer on average?",
        "Do customers with higher product adoption have better retention (lower churn risk)?",
        "Calculate the average customer lifetime value by segment (estimate years until churn based on risk level)",
    ],
    "tricky": [
        "If we removed all SMB customers with ARR < $50k, how much revenue would we lose?",
        "Which region shows the healthiest customer base? (Compare health scores and NPS)",
        "What is the correlation between feature usage rate and NPS score?",
    ]
}

# ═══════════════════════════════════════════════════════════════
# REPORT GENERATION
# ═══════════════════════════════════════════════════════════════

REPORT_TEMPLATE_VERSION = "1.0"
REPORT_COMPANY = "Adya.AI"
REPORT_FRAMEWORK = "Enterprise Agent Evaluation Framework"
