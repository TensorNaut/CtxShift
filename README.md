# CtxShift

**Cross-LLM Context Handoff Pipeline**

CtxShift is a pipeline designed to preserve and transfer conversation context between different LLMs. It extracts essential information from chat history—including goals, decisions, constraints, code, current state, and next steps—and packages it into a structured Markdown file.

The goal is simple: **switch between LLMs without losing context or starting over.**

### Pipeline
`Chat Export → Parser → Context Extractor → Handoff.md → Fidelity Check → New LLM`

