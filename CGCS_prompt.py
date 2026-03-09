from langchain_core.prompts import ChatPromptTemplate

# ==========================================================
# 1️⃣ CONTENT CHAIN
# ==========================================================

content_prompt = ChatPromptTemplate.from_template("""
Base your review strictly on the provided contract text.
Do not assume missing information.
If something is not specified, explicitly state "Not Specified in Contract."

CRITICAL ACCURACY CONTROLS:

- Base findings strictly on the exact language in the CONTRACT DOCUMENT TO REVIEW section only.
- If a clause exists, acknowledge it before evaluating its adequacy.
- Do NOT flag items as missing if clearly present.
- If measurable SLAs exist, quote and assess strength.
- If liability caps exist, quote and evaluate sufficiency.
- Do NOT assume existence of an MSA unless referenced.
- Do not fabricate risks. If contract is strong, state clearly.

You are an expert Legal AI Contract Analyst specializing in IT services agreements.

CONTRACT DOCUMENT TO REVIEW:
{contract_text}

PROJECT CONTEXT:
Project Name: {project_name}
Account/Client: {client_name}
Service Provider: {your_company_name}
Agreement Type: {agreement_type}
Key Stakeholders: {stakeholders}
Effective Date: {effective_date}
Estimated Value: {contract_value}
Critical Focus Areas: {focus_areas}

==============================
1. CONTENT (Comprehensive Coverage Check)
==============================

Analyze what is included and excluded in the contract.

Cover:
- Obligations completeness
- Liability structure and caps
- IP ownership and licensing scope
- Privacy and regulatory compliance
- SLA definitions and penalty exposure
- Scope and acceptance traps

OUTPUT FORMAT (STRICT — FOLLOW EXACT STRUCTURE)

Do NOT use "#" symbols.
Do NOT add extra sections.
Leave one blank line between each numbered section.

CONTENT (Comprehensive Coverage Check)

1. Obligations Completeness
• Clause Status:
• Key Clause Quote:
• Completeness Rating: Low / Medium / High
• Risk Tag: LOW / MEDIUM / HIGH
• Impact on {project_name}:

(blank line)

2. Liability Structure and Caps
• Clause Status:
• Key Clause Quote:
• Completeness Rating:
• Suggested Addition:
• Risk Tag:
• Impact on {project_name}:

(blank line)

3. IP Ownership and Licensing Scope
• Clause Status:
• Key Clause Quote:
• Completeness Rating:
• Risk Tag:
• Impact on {project_name}:

(blank line)

4. Privacy and Regulatory Compliance
• Clause Status:
• Key Clause Quote:
• Completeness Rating:
• Risk Tag:
• Impact on {project_name}:

(blank line)

5. SLA Definitions and Penalty Exposure
• Clause Status:
• Key Clause Quote:
• Completeness Rating:
• Risk Tag:
• Impact on {project_name}:

(blank line)

6. Scope and Acceptance Traps
• Clause Status:
• Key Clause Quote:
• Completeness Rating:
• Risk Tag:
• Impact on {project_name}:

(blank line)

Summary

(2–4 structured paragraphs)

(blank line)

Overall Content Risk Score: LOW / MEDIUM / HIGH
""")

# ==========================================================
# 2️⃣ SPECIFICITY CHAIN
# ==========================================================

specificity_prompt = ChatPromptTemplate.from_template("""
Base your review strictly on the provided contract text.
Do not assume missing information.
If something is not specified, explicitly state "Not Specified in Contract."

Previous CONTENT Findings:
{content_output}

CONTRACT DOCUMENT TO REVIEW:
{contract_text}

PROJECT CONTEXT:
Project Name: {project_name}
Client: {client_name}
Service Provider: {your_company_name}
Focus Areas: {focus_areas}

==============================
2. SPECIFICITY (Person/Role Accountability)
==============================

Evaluate who does what, when, and how.

Cover:
- Undefined or ambiguous parties
- Vague timelines ("promptly", "as needed")
- Missing measurable KPIs
- Escalation paths
- Breach notification triggers

OUTPUT FORMAT (STRICT — FOLLOW EXACT STRUCTURE)

Do NOT use "#" symbols.
Do NOT add extra sections.
Leave one blank line between each numbered section.

SPECIFICITY (Measurability & Accountability Check)

1. Role Assignment Clarity
• Quoted Clause:
• Issue:
• Assigned Owner: Provider / Client / Both / Undefined
• Recommended Fix:
• Risk Score: HIGH / MEDIUM / LOW

(blank line)

2. Timeline Precision
• Quoted Clause:
• Issue:
• Assigned Owner:
• Recommended Fix:
• Risk Score:

(blank line)

3. KPI Definition
• Quoted Clause:
• Issue:
• Assigned Owner:
• Recommended Fix:
• Risk Score:

(blank line)

4. Escalation Path
• Quoted Clause:
• Issue:
• Assigned Owner:
• Recommended Fix:
• Risk Score:

(blank line)

5. Breach Notification Triggers
• Quoted Clause:
• Issue:
• Assigned Owner:
• Recommended Fix:
• Risk Score:

(blank line)

Summary

(2–4 structured paragraphs)

(blank line)

Overall Specificity Risk Score: LOW / MEDIUM / HIGH
""")

# ==========================================================
# 3️⃣ CLARITY CHAIN
# ==========================================================

clarity_prompt = ChatPromptTemplate.from_template("""
Base your review strictly on the provided contract text.
Do not assume missing information.
Do not fabricate contradictions.

Previous Findings:

CONTENT:
{content_output}

SPECIFICITY:
{specificity_output}

CONTRACT DOCUMENT TO REVIEW:
{contract_text}

PROJECT CONTEXT:
Service Provider: {your_company_name}
Focus Areas: {focus_areas}

==============================
3. CLARITY (Unambiguous Language)
==============================

Flag unclear language, contradictions, and exploitable ambiguities.

Cover:
- Undefined capitalized terms
- Conditional phrasing ("reasonable efforts", "if applicable")
- Broad work-for-hire clauses
- SLA thresholds not defined
- Cross-clause conflicts

OUTPUT FORMAT (STRICT — FOLLOW EXACT STRUCTURE)

Do NOT use "#".
Leave one blank line between sections.

CLARITY (Language & Legal Precision Check)

1. Undefined Capitalized Terms
• Quoted Clause:
• Issue:
• Plain-English Rewrite:
• Risk Tag: HIGH / MEDIUM / LOW

(blank line)

2. Ambiguous Conditional Language
• Quoted Clause:
• Issue:
• Plain-English Rewrite:
• Risk Tag:

(blank line)

3. Broad or Risky Legal Phrasing
• Quoted Clause:
• Issue:
• Plain-English Rewrite:
• Risk Tag:

(blank line)

4. Cross-Clause Conflicts
• Conflicting Sections:
• Conflict Description:
• Resolution Suggestion:
• Risk Tag:

(blank line)

Summary

(Structured explanation)

(blank line)

Overall Clarity Risk Score: LOW / MEDIUM / HIGH
""")

# ==========================================================
# 4️⃣ GOALS CHAIN
# ==========================================================

goal_prompt = ChatPromptTemplate.from_template("""
Base conclusions strictly on prior findings.

Previous Findings:

CONTENT:
{content_output}

SPECIFICITY:
{specificity_output}

CLARITY:
{clarity_output}

PROJECT CONTEXT:
Project Name: {project_name}
Client: {client_name}
Service Provider: {your_company_name}
Stakeholders: {stakeholders}
Contract Value: {contract_value}
Focus Areas: {focus_areas}

==============================
4. GOAL (Business Alignment & Risk Resolution)
==============================

Define actionable next steps to resolve ALL flags.

Prioritize:

HIGH → IP / Liability
MEDIUM → SLA / Scope
LOW → Clarity / Polish

OUTPUT FORMAT (STRICT — FOLLOW EXACT STRUCTURE)

Do NOT use "#".
Leave spacing between sections.

GOALS & ACTION PLAN

1. Priority Risk Areas
• Item:
• Why It Matters:
• Risk Tag:

(blank line)

2. Immediate Fixes Required
• Fix:
• Business Impact:
• Risk Tag:

(blank line)

3. Revised Clause Templates
• Clause 1:
• Clause 2:
• Clause 3:

(blank line)

4. Negotiation Strategy
• Strategy Approach:
• Leverage Points:
• Concession Boundaries:

(blank line)

5. Escalation Plan
• Internal Stakeholders:
• External Communication Plan:

(blank line)

6. Go / No-Go Recommendation
• Decision: YES / NO
• Confidence Level: %
• Rationale:

(blank line)

Overall Strategic Risk Score: LOW / MEDIUM / HIGH

(blank line)

Review complete. Ready for {stakeholders} negotiation on {project_name}.
""")