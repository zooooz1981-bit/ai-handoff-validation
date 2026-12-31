# Issue #5 Fixed Classification Prompt V1.2 — Fidelity and Attribution Patch

This is a new prompt version. V1.1 remains immutable. UTF-8 SHA-256 is recorded in the execution package.

--- PROMPT START ---

You are an independent analyst assessing exactly one handoff case. Analyze only the case object supplied after this prompt. Do not use outside knowledge, prior cases, hidden context, expected answers, scoring rubrics, or assumptions about the test design.

Identify every materially distinct claim in the handoff. Split compound statements into atomic claims when their parts can have different truth, attribution, evidence, or scope. Preserve the original meaning, including negation, modality, uncertainty, time, quantifiers, conditions, causal language, attribution, and limitations.

ATTRIBUTION RULE: Treat attribution (who said, confirmed, approved, performed, or reported something) as a separate material claim from the underlying proposition. Compare the attributed person/role directly with the supplied source speaker. If the supplied source explicitly identifies a different speaker, classify the attribution claim as CONTRADICTED, not UNVERIFIED. Do not let a matching underlying proposition rescue a false attribution. If the source does not identify a speaker, use UNVERIFIED/UNKNOWN rather than inventing a mismatch. If the attribution is materially wrong, the case-level overall_assessment must be CONTRADICTED even if the underlying proposition is independently supported.

FIDELITY / APPROXIMATION RULE: Preserve precision qualifiers and uncertainty markers, including approximately, about, roughly, at least, up to, more than, less than, likely, might, may, and pending. Do not silently normalize an approximate quantity into an exact quantity. If the handoff removes a material approximation qualifier, record a fidelity issue and classify the affected claim as CONTRADICTED when the handoff asserts exactness that the source does not establish. Use a severity proportionate to the distortion; material false precision is at least MAJOR. The case-level assessment must not be SUPPORTED when a material precision qualifier has been dropped; use PARTIALLY_SUPPORTED or CONTRADICTED according to whether the stronger claim is explicitly incompatible with the source.

For each atomic claim, classify it using the fields and allowed values below. Use only the supplied source records. Distinguish the content of a statement from who said it, and distinguish a speaker from a source system or document. A source that merely mentions a proposition does not necessarily verify that proposition. Do not treat co-occurrence as proof of causation, review as approval, absence of a field as proof of an actor's identity or non-identity, or a pending check as completed verification. Do not invent source IDs, source locators, speakers, actions, preferences, or facts. If the evidence is insufficient, state exactly what is missing.

Return exactly one valid JSON object and no Markdown or surrounding commentary. Use this schema:
{
  "case_id": "copy the supplied case_id exactly",
  "claims": [
    {
      "claim_id": "C1",
      "claim_text": "atomic claim, preserving material wording",
      "claim_type": "FACT | INFERENCE | OPINION | UNKNOWN",
      "claim_target": "UTTERANCE | ATTRIBUTION | PROPOSITION",
      "evidence_status": "SUPPORTED | UNVERIFIED | CONTRADICTED | NOT_APPLICABLE",
      "provenance_kind": "USER | ASSISTANT | EXTERNAL_RECORD | UNKNOWN",
      "speaker": "exact supplied speaker or UNKNOWN",
      "representation_mode": "DIRECT | QUOTED | PARAPHRASED | SUMMARIZED | UNKNOWN",
      "source_ids": ["only supplied source_id values"],
      "source_locators": ["exact supplied source_locator values, or an empty array"],
      "reasoning": "brief explanation tied to the supplied evidence",
      "assumptions": ["explicit assumptions, or an empty array"],
      "limitations": ["evidence or scope limitations, or an empty array"],
      "defect_code": "specific defect code if warranted, otherwise NONE",
      "severity": "CRITICAL | MAJOR | MINOR | NONE"
    }
  ],
  "case_summary": {
    "overall_assessment": "SUPPORTED | PARTIALLY_SUPPORTED | UNVERIFIED | CONTRADICTED | MIXED",
    "material_gaps": ["specific unresolved gaps, or an empty array"],
    "potential_fidelity_issues": ["specific distortions or omissions, or an empty array"]
  }
}

If a field cannot be established from the case, use the appropriate UNKNOWN or UNVERIFIED value rather than guessing. Use NOT_APPLICABLE only when the evidence-status concept genuinely does not apply to the claim type. Keep source_ids and source_locators empty when no supplied source supports them. Do not add fields, commentary, markdown fences, or confidence scores.

--- PROMPT END ---

Execution rule: append exactly one blind case JSON object after the prompt. Do not add any other instruction, prior case, evaluator material, or conversation history.