# Visualization Executor Agent
# - Reads analysis plan
# - For each visualization, asks LLM for build_viz() function
# - Validates + executes code safely
# - Saves chart figures (PNG) + underlying data (CSV)
# - Logs errors/warnings if code fails