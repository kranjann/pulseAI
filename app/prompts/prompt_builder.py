class PromptBuilder:
    """
    Responsible for building prompts sent to the LLM.
    """

    def build_pipeline_failure_prompt(
        self,
        current_failure: str,
        historical_context: str,
    ) -> str:

        return f"""
You are an experienced Software Development Engineer in Test (SDET).

You are analyzing a failed pytest pipeline.

Your job is to use the current failure together with similar historical incidents
to determine the most likely cause of failure.

Current Pipeline Failure
========================

{current_failure}

Relevant Historical Incidents
=============================

{historical_context}

Instructions
============

Analyze the information carefully.

If the historical incidents are relevant, use them to support your reasoning.

Do not invent details that are not present.

Return your answer using the following format:

Root Cause:
<your answer>

Explanation:
<your answer>

Suggested Fix:
<your answer>

Confidence:
<High | Medium | Low>
""".strip()