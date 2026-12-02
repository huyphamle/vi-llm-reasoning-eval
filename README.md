# Vi-LLM-Reasoning-Eval: Cross-Lingual Reasoning & Hallucination Analysis for Vietnamese

**Author:** Pham Le Huy (`huyphamle@vnu.edu.vn`)  
**Affiliation:** Faculty of Information Technology, University of Engineering and Technology, Vietnam National University, Hanoi (VNU-UET)  
**Status:** Ongoing Empirical Study (Manuscript in Preparation)

## Overview
This repository hosts the experimental evaluation framework, structured error taxonomy, and reproducible scoring scripts for analyzing cross-lingual reasoning consistency and factual hallucination patterns of Large Language Models (LLMs) in low-resource settings, with a primary focus on Vietnamese.

## Research Objectives
- **Multi-Hop & Cultural Fidelity Benchmarks:** Curate challenging Vietnamese evaluation items capturing syntactic nuances, idiomatic expressions, and multi-step logical reasoning.
- **Structured Error Taxonomy:** Categorize model failure modes—including logical inconsistencies, translationese artifacts, and unsupported factual claims—validated via human-in-the-loop annotation.
- **Reproducible Evaluation Harness:** Provide lightweight Python utilities for accuracy metrics, hallucination rates, and inter-annotator agreement checks.

## Repository Structure
- `benchmarks/` — Evaluation prompt schemas and sample multi-hop reasoning test items
- `docs/` — Error taxonomy definitions and human annotation guidelines
- `scripts/` — Reproducible scoring and inter-annotator agreement scripts

## Citation
*(BibTeX citation will be updated upon preprint release.)*
