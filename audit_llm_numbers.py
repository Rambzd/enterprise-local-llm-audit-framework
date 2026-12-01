"""Deterministic Target/Actual (Soll-Ist) numeric hallucination auditor for LLM-generated reports."""
import re

def audit_numeric_claims(ground_truth_metrics: dict[str, float], llm_report_text: str) -> dict:
    tokens = [float(x.replace(",", "")) for x in re.findall(r"\b\d+(?:,\d{3})*(?:\.\d+)?\b", llm_report_text)]
    verified, missing = {}, []
    for metric_name, expected_val in ground_truth_metrics.items():
        if any(abs(t - expected_val) <= 1e-2 for t in tokens):
            verified[metric_name] = expected_val
        else:
            missing.append((metric_name, expected_val))
    return {"verified_metrics": verified, "unverified_or_hallucinated": missing, "pass": len(missing) == 0}
