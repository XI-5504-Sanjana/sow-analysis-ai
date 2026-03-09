import os
from dotenv import load_dotenv
from pypdf import PdfReader

from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.tools import tool
from langchain.agents import create_agent

from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, ListFlowable, ListItem
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch

from CGCS_prompt import (
    content_prompt,
    specificity_prompt,
    clarity_prompt,
    goal_prompt
)

# --------------------------------------------------
# 🔹 LOAD ENVIRONMENT
# --------------------------------------------------

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OPENAI_API_KEY not found in .env file")

# --------------------------------------------------
# 🔹 MODEL
# --------------------------------------------------

model = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0,
    api_key=api_key
)

# --------------------------------------------------
# 🔹 BUILD CGCS CHAINS
# --------------------------------------------------

content_chain = content_prompt | model | StrOutputParser()
specificity_chain = specificity_prompt | model | StrOutputParser()
clarity_chain = clarity_prompt | model | StrOutputParser()
goal_chain = goal_prompt | model | StrOutputParser()

# --------------------------------------------------
# 🔹 TOOL 1: EXTRACT PDF
# --------------------------------------------------

@tool
def extract_pdf(file_path: str) -> str:
    """Extracts text from a SOW PDF file."""
    try:
        reader = PdfReader(file_path)
        text = ""

        for page in reader.pages:
            text += page.extract_text() or ""

        return text[:5000]  # token safety

    except Exception as e:
        return f"Error reading PDF: {e}"

# --------------------------------------------------
# 🔹 TOOL 2: ANALYZE SOW (CGCS PIPELINE)
# --------------------------------------------------

@tool
def analyze_sow(text: str) -> str:
    """Analyzes extracted SOW text using the CGCS evaluation pipeline and returns a structured report."""
    project_context = {
        "project_name": "AI Transformation Program",
        "client_name": "ABC Corp",
        "your_company_name": "Xebia",
        "agreement_type": "SOW",
        "stakeholders": "Legal, Delivery Head, Account Manager",
        "effective_date": "01-Jan-2026",
        "contract_value": "$500,000",
        "focus_areas": "AI implementation, Agile delivery, IP protection"
    }

    content_output = content_chain.invoke({
        "contract_text": text,
        **project_context
    })

    specificity_output = specificity_chain.invoke({
        "contract_text": text,
        "content_output": content_output,
        **project_context
    })

    clarity_output = clarity_chain.invoke({
        "contract_text": text,
        "content_output": content_output,
        "specificity_output": specificity_output,
        **project_context
    })

    goal_output = goal_chain.invoke({
        "content_output": content_output,
        "specificity_output": specificity_output,
        "clarity_output": clarity_output,
        **project_context
    })

    final_report = f"""
### CONTENT ANALYSIS
{content_output}

### SPECIFICITY ANALYSIS
{specificity_output}

### CLARITY ANALYSIS
{clarity_output}

### GOALS & ACTION PLAN
{goal_output}
"""

    return final_report

# --------------------------------------------------
# 🔹 AGENT
# --------------------------------------------------

agent = create_agent(
    model=model,
    tools=[extract_pdf, analyze_sow],
    system_prompt="""
You are a professional SOW analysis assistant.

When a file path is provided:
1. Use extract_pdf to extract the document text.
2. Pass the extracted text to analyze_sow.
3. Return ONLY the structured final report.
"""
)

# --------------------------------------------------
# 🔹 PDF EXPORT FUNCTION
# --------------------------------------------------

def save_to_pdf(content, filename="SOW_Analysis_Output.pdf"):
    doc = SimpleDocTemplate(filename)
    elements = []
    styles = getSampleStyleSheet()

    heading_style = styles["Heading2"]
    normal_style = styles["Normal"]

    lines = content.split("\n")
    current_bullets = []

    for line in lines:
        line = line.strip()

        if not line:
            continue

        # Heading
        if line.startswith("###"):
            if current_bullets:
                elements.append(ListFlowable(current_bullets, bulletType="bullet"))
                elements.append(Spacer(1, 0.2 * inch))
                current_bullets = []

            clean_heading = line.replace("###", "").strip()
            elements.append(Spacer(1, 0.3 * inch))
            elements.append(Paragraph(clean_heading, heading_style))
            elements.append(Spacer(1, 0.2 * inch))

        # Bullet points
        elif line.startswith("-") or line.startswith("•"):
            clean_bullet = (
                line.replace("-", "")
                .replace("•", "")
                .replace("**", "")
                .strip()
            )
            current_bullets.append(
                ListItem(Paragraph(clean_bullet, normal_style))
            )

        # Normal text
        else:
            if current_bullets:
                elements.append(ListFlowable(current_bullets, bulletType="bullet"))
                elements.append(Spacer(1, 0.2 * inch))
                current_bullets = []

            clean_text = line.replace("**", "")
            elements.append(Paragraph(clean_text, normal_style))
            elements.append(Spacer(1, 0.2 * inch))

    if current_bullets:
        elements.append(ListFlowable(current_bullets, bulletType="bullet"))

    doc.build(elements)
    print(f"\n✅ Professional PDF saved as {filename}")

# --------------------------------------------------
# 🔹 MAIN EXECUTION
# --------------------------------------------------

if __name__ == "__main__":

    file_path = input("Enter the full path of the SOW PDF file: ")

    if not os.path.exists(file_path):
        print("❌ File does not exist. Please check the path.")
    else:
        print("\n🤖 Agent is analyzing the SOW...\n")

        response = agent.invoke({
            "messages": [
                {"role": "user", "content": f"Analyze the SOW file located at: {file_path}"}
            ]
        })

        final_output = response["messages"][-1].content

        save_to_pdf(final_output)

        print("\n🎯 Analysis Complete.")