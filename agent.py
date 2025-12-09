"""
Data Analysis Agent - ReAct Loop Implementation
Core agent logic powered by Google Gemini
"""

import json
import re
from typing import Any, Dict, List, Optional
from datetime import datetime

import pandas as pd
import google.generativeai as genai


class DataAnalysisAgent:
    """
    ReAct-based agent that analyzes data using LLM-driven reasoning.

    Cycle:
    - Thought: LLM reasons about what to do
    - Action: LLM selects a tool and parameters
    - Observation: Tool executes and returns results
    - Repeats until agent decides it's done (Final Answer)
    """

    def __init__(self, api_key: str, model: str = "gemini-2.5-flash") -> None:
        """Initialize agent with Gemini API."""
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(model)
        self.data: Optional[pd.DataFrame] = None
        self.execution_trace: List[Dict[str, Any]] = []
        self.max_steps: int = 10

    # ───────────────────────── Data operations ───────────────────────── #

    def load_data(self, df: pd.DataFrame) -> str:
        """Load CSV data into agent memory."""
        self.data = df
        info = f"Loaded dataset with {len(df)} rows and {list(df.columns)} columns."
        return info

    def filter_data(self, column: str, operator: str, value: Any) -> str:
        """Filter data based on conditions."""
        if self.data is None:
            return "Error: No data loaded. Load data first."

        try:
            if column not in self.data.columns:
                return f"Error: Column '{column}' not found in dataset."

            if operator == "equals":
                filtered = self.data[self.data[column] == value]
            elif operator == "greater_than":
                filtered = self.data[self.data[column] > value]
            elif operator == "less_than":
                filtered = self.data[self.data[column] < value]
            elif operator == "contains":
                filtered = self.data[self.data[column].astype(str).str.contains(str(value), case=False)]
            else:
                return f"Error: Unknown operator '{operator}'."

            return (
                f"Filtered to {len(filtered)} rows matching {column} {operator} {value}.\n"
                f"Preview:\n{filtered.head(3).to_string()}"
            )
        except Exception as e:
            return f"Error filtering data: {str(e)}"

    def aggregate_data(self, group_by: str, agg_column: str, agg_func: str) -> str:
        """Aggregate data (sum, mean, count, etc.)."""
        if self.data is None:
            return "Error: No data loaded."

        try:
            if group_by not in self.data.columns:
                return f"Error: group_by column '{group_by}' not found."
            if agg_column not in self.data.columns:
                return f"Error: agg_column '{agg_column}' not found."

            if agg_func == "sum":
                result = self.data.groupby(group_by)[agg_column].sum()
            elif agg_func == "mean":
                result = self.data.groupby(group_by)[agg_column].mean()
            elif agg_func == "count":
                result = self.data.groupby(group_by)[agg_column].count()
            elif agg_func == "max":
                result = self.data.groupby(group_by)[agg_column].max()
            elif agg_func == "min":
                result = self.data.groupby(group_by)[agg_column].min()
            else:
                return f"Error: Unknown aggregation '{agg_func}'."

            return f"Aggregation of '{agg_column}' by '{group_by}':\n{result.to_string()}"
        except Exception as e:
            return f"Error aggregating data: {str(e)}"

    def analyze_trends(self, column: str) -> str:
        """Analyze trends and anomalies for a numeric column."""
        if self.data is None:
            return "Error: No data loaded."

        if column not in self.data.columns:
            return f"Error: Column '{column}' not found."

        try:
            series = pd.to_numeric(self.data[column], errors="coerce")
            stats = {
                "mean": series.mean(),
                "std": series.std(),
                "min": series.min(),
                "max": series.max(),
                "median": series.median(),
                "null_count": series.isnull().sum(),
            }

            mean = stats["mean"]
            std = stats["std"]
            if pd.isna(mean) or pd.isna(std):
                return f"Column '{column}' is not numeric enough to analyze."

            anomalies = self.data[
                (series > mean + 2 * std) | (series < mean - 2 * std)
            ]

            result = f"Analysis of '{column}':\n"
            result += f"Mean: {stats['mean']:.2f}, Std: {stats['std']:.2f}\n"
            result += f"Range: {stats['min']:.2f} - {stats['max']:.2f}\n"
            result += f"Median: {stats['median']:.2f}\n"
            result += f"Null values: {stats['null_count']}\n"
            result += f"Anomalies detected (>|2σ|): {len(anomalies)}"
            return result
        except Exception as e:
            return f"Error analyzing trends: {str(e)}"

    # ───────────────────────── Tool execution ───────────────────────── #

    def execute_tool(self, tool_name: str, params: Dict[str, Any]) -> str:
        """Execute a tool based on action; always handle missing params gracefully."""

        # Ensure params is at least a dict
        if params is None:
            params = {}

        if tool_name == "load_data":
            return self.load_data(params.get("data"))

        if tool_name == "filter_data":
            col = params.get("column")
            op = params.get("operator")
            val = params.get("value")
            if col is None or op is None:
                return "Error: filter_data requires 'column' and 'operator' parameters."
            return self.filter_data(col, op, val)

        if tool_name == "aggregate_data":
            group_by = params.get("group_by")
            agg_col = params.get("agg_column")
            agg_func = params.get("agg_func")
            if group_by is None or agg_col is None or agg_func is None:
                return (
                    "Error: aggregate_data requires 'group_by', 'agg_column', "
                    "and 'agg_func' parameters."
                )
            return self.aggregate_data(group_by, agg_col, agg_func)

        if tool_name == "analyze_trends":
            col = params.get("column")
            if col is None:
                return "Error: analyze_trends requires a 'column' parameter."
            return self.analyze_trends(col)

        return f"Error: Unknown tool '{tool_name}'."

    # ───────────────────────── Parsing LLM actions ───────────────────────── #

    def parse_action(self, text: str) -> tuple[str, Dict[str, Any]]:
        """Parse LLM output to extract Action and parameters."""
        text_lower = text.lower()

        # 1) Try to extract a JSON object that contains "tool"
        try:
            json_match = re.search(r"\{[^{}]*\"tool\"[^{}]*\}", text, re.DOTALL)
            if json_match:
                action_dict = json.loads(json_match.group())
                tool = action_dict.get("tool")
                params = action_dict.get("params") or {}
                if not isinstance(params, dict):
                    params = {}
                return tool, params
        except Exception:
            # Silent fallback; for debugging you could print/log here
            pass

        # 2) Fallback: infer tool from natural language
        if "filter" in text_lower:
            return "filter_data", {}
        if "aggregate" in text_lower or "group" in text_lower:
            return "aggregate_data", {}
        if "analyze" in text_lower or "trend" in text_lower:
            return "analyze_trends", {}

        # 3) Last resort
        return "analyze_trends", {}

    # ───────────────────────── ReAct loop ───────────────────────── #

    def run(self, question: str, system_prompt: Optional[str] = None) -> Dict[str, Any]:
        """
        Run the ReAct loop to answer a question.

        Returns:
            dict with: answer (str), execution_trace (list), num_steps (int), metrics (dict)
        """
        if system_prompt is None:
            system_prompt = self._get_default_system_prompt()

        self.execution_trace = []

        base_context = (
            f"Question: {question}\n\n"
            f"Available data shape: {self.data.shape if self.data is not None else 'No data loaded'}"
        )

        user_message = base_context

        for step in range(self.max_steps):
            # Prepare prompt for Gemini
            prompt = system_prompt + "\n\n" + user_message

            response = self.model.generate_content(
                prompt,
                generation_config={
                    "temperature": 0.3,
                    "max_output_tokens": 1024,
                },
            )

            llm_response = response.text or ""

            # Log thought
            self.execution_trace.append(
                {
                    "step": step + 1,
                    "type": "thought",
                    "content": llm_response[:400],  # summary
                }
            )

            # Check for final answer
            if "Final Answer:" in llm_response or step == self.max_steps - 1:
                if "Final Answer:" in llm_response:
                    final_answer = llm_response.split("Final Answer:")[-1].strip()
                else:
                    final_answer = llm_response.strip()

                self.execution_trace.append(
                    {
                        "step": step + 1,
                        "type": "final_answer",
                        "content": final_answer,
                    }
                )
                return self._format_output(final_answer)

            # Parse and execute action
            tool_name, params = self.parse_action(llm_response)

            self.execution_trace.append(
                {
                    "step": step + 1,
                    "type": "action",
                    "tool": tool_name,
                    "params": params,
                }
            )

            observation = self.execute_tool(tool_name, params)

            self.execution_trace.append(
                {
                    "step": step + 1,
                    "type": "observation",
                    "content": str(observation)[:400],
                }
            )

            # Feed observation back as next user_message
            user_message = f"{base_context}\n\nLast observation:\n{observation}"

        # Max steps reached without explicit final answer
        final_answer = "Max steps reached. Unable to fully answer the question."
        return self._format_output(final_answer)

    # ───────────────────────── Helpers ───────────────────────── #

    def _get_default_system_prompt(self) -> str:
        """Default system prompt for data analysis agent."""
        return (
            "You are a Data Analysis Agent. Your task is to answer questions about a "
            "tabular dataset using the available tools.\n\n"
            "Tools available:\n"
            "1. filter_data(column, operator, value) - Filter rows based on conditions.\n"
            "   Operators: 'equals', 'greater_than', 'less_than', 'contains'.\n"
            "2. aggregate_data(group_by, agg_column, agg_func) - Group and aggregate data.\n"
            "   Functions: 'sum', 'mean', 'count', 'max', 'min'.\n"
            "3. analyze_trends(column) - Analyze statistical trends and anomalies.\n\n"
            "For each reasoning step:\n"
            "- Think: Explain what you need to do next.\n"
            "- Action: If needed, choose ONE tool and output JSON only, exactly in this format:\n"
            '  {\"tool\": \"tool_name\", \"params\": {\"column\": \"...\", ...}}\n'
            "- Observation: I will execute the tool and show you the result.\n\n"
            "When you have enough information, respond with:\n"
            "Final Answer: [your concise, data-backed answer].\n"
            "Only state numbers that you have derived from tool outputs."
        )

    def _format_output(self, final_answer: str) -> Dict[str, Any]:
        """Format output for evaluation framework and UI."""
        return {
            "answer": final_answer,
            "execution_trace": self.execution_trace,
            "num_steps": len(self.execution_trace),
            "metrics": {
                "tool_calls": sum(1 for t in self.execution_trace if t["type"] == "action"),
                "steps": len(self.execution_trace),
                "timestamp": datetime.now().isoformat(),
            },
        }
