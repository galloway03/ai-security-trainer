# The objectives use OWASP LLM v1.1 names. Map them to the 2025 list.
v11_to_2025 = {
    "Prompt Injection": "LLM01 Prompt Injection",
    "Insecure Output Handling": "LLM05 Improper Output Handling",
    "Training Data Poisoning": "LLM04 Data and Model Poisoning",
    "Model Denial of Service": "LLM10 Unbounded Consumption",
    "Supply Chain Vulnerabilities": "LLM03 Supply Chain",
    "Sensitive Information Disclosure": "LLM02 Sensitive Info Disclosure",
    "Insecure Plugin Design": "(no single entry; see LLM06, LLM03)",
    "Excessive Agency": "LLM06 Excessive Agency",
    "Overreliance": "LLM09 Misinformation",
    "Model Theft": "LLM10 Unbounded Consumption",
}
findings = ["Model Denial of Service", "Overreliance", "Model Theft"]
for f in findings:
    print(f"{f:26} -> {v11_to_2025[f]}")
