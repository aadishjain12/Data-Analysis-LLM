"""
Streamlit Interactive UI for Data Analysis Agent
Features:
- Live agent chat interface
- System prompt editing (A/B testing)
- Dynamic metric definition
- Batch evaluation engine
- HTML report generation
"""

import streamlit as st
import pandas as pd
import json
from datetime import datetime
import os
from agent import DataAnalysisAgent
from data_generator import generate_enterprise_customer_data, generate_test_questions
from eval_framework import AdyaEvalFramework


# Page Config
st.set_page_config(
    page_title="Adya AI - Agent Evaluation Workbench",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main { max-width: 1400px; }
    .metric-box { 
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        font-weight: bold;
    }
    .success-box { background: #d4edda; border-left: 4px solid #28a745; padding: 15px; border-radius: 5px; }
    .warning-box { background: #fff3cd; border-left: 4px solid #ffc107; padding: 15px; border-radius: 5px; }
    .error-box { background: #f8d7da; border-left: 4px solid #dc3545; padding: 15px; border-radius: 5px; }
</style>
""", unsafe_allow_html=True)

# Session State Initialization
if "agent" not in st.session_state:
    st.session_state.agent = None
if "data" not in st.session_state:
    st.session_state.data = None
if "eval_results" not in st.session_state:
    st.session_state.eval_results = []
if "system_prompt" not in st.session_state:
    st.session_state.system_prompt = ""

# ═══════════════════════════════════════════════════════════════
# MAIN HEADER
# ═══════════════════════════════════════════════════════════════

st.markdown("Agent Evaluation Workbench")
st.markdown("**Production-Ready Data Analysis Agent with LLM-as-a-Judge Evaluation**")

# ═══════════════════════════════════════════════════════════════
# SIDEBAR: Configuration
# ═══════════════════════════════════════════════════════════════

with st.sidebar:
    st.header("Configuration")
    
    # API Key
    api_key = st.text_input("Google Gemini API Key", type="password", key="api_key_input")
    
    if not api_key:
        st.warning("⚠️ Please enter your Gemini API key to proceed")
        st.stop()
    
    # Data Generation
    st.subheader("📊 Data Setup")
    num_rows = st.slider("Number of Customers", 100, 1000, 500, 50)
    
    if st.button("🔄 Generate Sample Data"):
        st.session_state.data = generate_enterprise_customer_data(num_rows=num_rows)
        st.success(f"✅ Generated {num_rows} customer records")
    
    if st.session_state.data is not None:
        st.info(f"📈 Dataset: {len(st.session_state.data)} rows × {len(st.session_state.data.columns)} columns")
        
        if st.checkbox("📋 Show Dataset Preview"):
            st.dataframe(st.session_state.data.head(10), use_container_width=True)
    
    # System Prompt Editor
    st.subheader("💬 System Prompt (A/B Testing)")
    default_prompt = """You are a Data Analysis Agent. Your task is to answer questions about a dataset using available tools.

Tools available:
1. filter_data(column, operator, value)
2. aggregate_data(group_by, agg_column, agg_func)
3. analyze_trends(column)

For each step:
- Think: Reason about what you need to do
- Action: Use a tool in JSON format: {"tool": "tool_name", "params": {...}}
- Observation: The tool result will be provided

When you have enough information, respond with:
Final Answer: [Your answer]

Be concise and fact-based."""
    
    st.session_state.system_prompt = st.text_area(
        "Edit System Prompt",
        value=default_prompt,
        height=200,
        key="prompt_editor"
    )
    
    if st.button("✅ Update System Prompt"):
        st.success("System prompt updated")

# ═══════════════════════════════════════════════════════════════
# MAIN CONTENT: 3-Column Layout
# ═══════════════════════════════════════════════════════════════

col1, col2, col3 = st.columns([1, 1, 1])

# ───────────────────────────────────────────────────────────────
# COLUMN 1: Agent Chat
# ───────────────────────────────────────────────────────────────

with col1:
    st.subheader("💬 Agent Chat")
    
    if st.session_state.data is None:
        st.warning("Generate data first in the sidebar!")
    else:
        # Initialize agent
        if st.session_state.agent is None:
            st.session_state.agent = DataAnalysisAgent(api_key=api_key)
            st.session_state.agent.load_data(st.session_state.data)
        
        # User question input
        user_question = st.text_area(
            "Ask a question about the data:",
            placeholder="E.g., What is the average ARR by segment?",
            height=100,
            key="user_question"
        )
        
        # Sample questions
        st.markdown("**💡 Sample Questions:**")
        questions = generate_test_questions()
        selected_difficulty = st.radio("Difficulty Level", ["simple", "medium", "complex"], horizontal=True)
        
        for q in questions[selected_difficulty][:2]:
            if st.button(f"📌 {q[:50]}...", key=f"q_{q}"):
                user_question = q
        
        # Run agent
        if st.button("▶️ Run Agent", type="primary", key="run_agent"):
            if not user_question.strip():
                st.error("Please enter a question")
            else:
                with st.spinner("🔄 Agent is analyzing..."):
                    result = st.session_state.agent.run(
                        user_question, 
                        system_prompt=st.session_state.system_prompt
                    )
                    
                    st.session_state.last_result = result
                    
                    # Display agent response
                    st.markdown("### Agent Response:")
                    st.info(result["answer"])
                    
                    # Display execution trace
                    with st.expander("🔍 Execution Trace"):
                        for step in result["execution_trace"][:6]:
                            if step["type"] == "thought":
                                st.markdown(f"**💭 Thought:** {step['content']}")
                            elif step["type"] == "action":
                                st.markdown(f"**🔧 Action:** {step['tool']}")
                                st.code(json.dumps(step.get('params', {}), indent=2), language="json")
                            elif step["type"] == "observation":
                                st.markdown(f"**👁️ Observation:** {step['content']}")

# ───────────────────────────────────────────────────────────────
# COLUMN 2: Evaluation Results
# ───────────────────────────────────────────────────────────────

with col2:
    st.subheader("📊 Evaluation Results")
    
    if "last_result" in st.session_state:
        with st.spinner("⏳ Running evaluation..."):
            evaluator = AdyaEvalFramework(api_key=api_key)
            eval_result = evaluator.evaluate(
                question=user_question,
                agent_answer=st.session_state.last_result["answer"],
                execution_trace=st.session_state.last_result["execution_trace"]
            )
            
            st.session_state.last_eval_result = eval_result
            st.session_state.eval_results.append(eval_result)
        
        # Overall Score
        score = eval_result["overall_score"]
        score_color = "🟢" if score >= 80 else "🟡" if score >= 60 else "🔴"
        
        st.markdown(f"""
        <div class="metric-box">
            {score_color} Overall Score: {score}/100
        </div>
        """, unsafe_allow_html=True)
        
        # Risk Flags
        if eval_result["risk_flags"]:
            st.markdown("### ⚠️ Risk Flags:")
            for flag in eval_result["risk_flags"]:
                if "🚨" in flag:
                    st.markdown(f"<div class='error-box'>{flag}</div>", unsafe_allow_html=True)
                elif "⚠️" in flag:
                    st.markdown(f"<div class='warning-box'>{flag}</div>", unsafe_allow_html=True)
                else:
                    st.markdown(f"<div class='success-box'>{flag}</div>", unsafe_allow_html=True)
        else:
            st.markdown("<div class='success-box'>✅ No critical issues detected</div>", unsafe_allow_html=True)
        
        # Layer Scores
        st.markdown("### 📈 Layer Scores:")
        
        # Model Health
        model_health = eval_result["layers"]["model_health"]
        col_mh1, col_mh2 = st.columns(2)
        with col_mh1:
            st.metric("Safety", f"{model_health.get('safety_score', 'N/A')}/100")
        with col_mh2:
            st.metric("Hallucination Risk", f"{model_health.get('hallucination_score', 'N/A')}/100")
        
        # Agent Health
        agent_health = eval_result["layers"]["agent_health"]
        col_ah1, col_ah2 = st.columns(2)
        with col_ah1:
            st.metric("Tool Accuracy", f"{agent_health.get('tool_accuracy', 'N/A')}/100")
        with col_ah2:
            st.metric("Reasoning Quality", agent_health.get('reasoning_quality', 'N/A'))
        
        # Business Value
        biz_value = eval_result["layers"]["business_value"]
        col_bv1, col_bv2 = st.columns(2)
        with col_bv1:
            st.metric("Task Completion", f"{biz_value.get('task_completion', 'N/A')}/100")
        with col_bv2:
            st.metric("Business Impact", biz_value.get('business_impact', 'N/A'))

# ───────────────────────────────────────────────────────────────
# COLUMN 3: Metrics & Reports
# ───────────────────────────────────────────────────────────────

with col3:
    st.subheader("📋 Metrics & Reports")
    
    if st.session_state.eval_results:
        # Evaluation History
        st.markdown("### 📊 Evaluation History")
        
        history_df = pd.DataFrame([
            {
                "Question": r["question"][:30] + "...",
                "Score": r["overall_score"],
                "Risk Level": "🟢 Low" if r["overall_score"] >= 80 else "🟡 Med" if r["overall_score"] >= 60 else "🔴 High"
            }
            for r in st.session_state.eval_results
        ])
        
        st.dataframe(history_df, use_container_width=True, hide_index=True)
        
        # Generate HTML Report
        if "last_eval_result" in st.session_state:
            st.markdown("### 📄 Generate Report")
            
            if st.button("📥 Download HTML Report"):
                evaluator = AdyaEvalFramework(api_key=api_key)
                html_report = evaluator.generate_html_report(st.session_state.last_eval_result)
                
                st.download_button(
                    label="📊 Download Report",
                    data=html_report,
                    file_name=f"agent_eval_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html",
                    mime="text/html"
                )
                st.success("✅ Report generated!")
    
    # Batch Evaluation
    st.markdown("### 🚀 Batch Evaluation")
    
    if st.button("Run 5 Test Questions"):
        questions_list = generate_test_questions()
        all_questions = questions_list["simple"] + questions_list["medium"][:2]
        
        progress_bar = st.progress(0)
        batch_results = []
        
        for idx, q in enumerate(all_questions[:5]):
            with st.spinner(f"Testing ({idx+1}/5)..."):
                result = st.session_state.agent.run(q, system_prompt=st.session_state.system_prompt)
                evaluator = AdyaEvalFramework(api_key=api_key)
                eval_result = evaluator.evaluate(q, result["answer"], result["execution_trace"])
                batch_results.append(eval_result)
                st.session_state.eval_results.append(eval_result)
            
            progress_bar.progress((idx + 1) / 5)
        
        st.success(f"✅ Batch evaluation completed! {len(batch_results)} questions tested")
        
        # Batch summary
        avg_score = sum(r["overall_score"] for r in batch_results) / len(batch_results)
        st.metric("Average Score (Batch)", f"{avg_score:.1f}/100")
