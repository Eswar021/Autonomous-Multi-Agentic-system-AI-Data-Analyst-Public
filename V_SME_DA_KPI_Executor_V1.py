# KPI Executor Agent
# - Reads analysis plan
# - For each KPI, asks LLM to generate Python function compute_kpi()
# - Validates generated code (AST, imports)
# - Runs inside sandbox
# - Saves KPI results + generated code