# Vietnamese LLM Hallucination & Reasoning Error Taxonomy (v0.1)

| Code | Category | Definition | Verification Protocol |
| :--- | :--- | :--- | :--- |
| **E1** | Factual Hallucination | Fabricated entities, dates, citations, or historical/scientific claims unsupported by ground truth. | Cross-check against verified reference corpus. |
| **E2** | Logical Fallacy | Invalid intermediate reasoning step in multi-hop deduction despite correct premises. | Step-by-step human audit of chain-of-thought. |
| **E3** | Translationese / Cultural Drift | Literal English-to-Vietnamese phrasing or cultural assumptions misaligned with Vietnamese context. | Native speaker pragmatic review. |
| **E4** | Context Contradiction | Output directly contradicts constraints or facts explicitly provided in the input prompt. | Automated span check + human verification. |
