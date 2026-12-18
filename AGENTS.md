# AGENTS.md - ImageAgent Conventions & Directives

This directory houses the standalone **ImageAgent** multi-model parallel image studio.

## Directives
1. **Strict Confinement**: All code, configurations, logs, and generated images MUST remain strictly inside `AGENTIC AI/ImageAgent/`.
2. **Never Leak Files**: Do not write temporary images or scratch files into parent directories or root workspace.
3. **Multi-Model Concurrency**: When dispatching generation tasks, always leverage `parallel_generator.py` with `ThreadPoolExecutor` to query models simultaneously.
4. **Prompt Enhancement Pre-flight**: Every user prompt should pass through `prompt_enhancer.py` (Gemini 3.1 Flash Lite) to maximize artistic and technical output quality unless explicitly flagged otherwise.
5. **Session Manifest Integrity**: Every batch run must generate a `session_<timestamp>.json` manifest recording prompts, seeds, timing, and image paths.
