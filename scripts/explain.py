from anthropic import Anthropic
from dotenv import load_dotenv
from pathlib import Path
import os

load_dotenv()

client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

PROMPT_PATH = Path("../prompts/system_prompt.txt")
with open(PROMPT_PATH, "r", encoding="utf-8") as f:
    SYSTEM_PROMPT = f.read()


def explain_issue(record):
    prompt = f"""
Employee:
{record["Employee_Name"]}
Project:
{record["Project"]}
Issues:
{record["Issues"]}
Hours Worked:
{record["Hours_Worked"]}
Hours Billed:
{record["Hours_Billed"]}
Contract Rate:
{record["Contract_Rate"]}
Charged Rate:
{record["Charged_Rate"]}
Explain:
1. What happened
2. Why it matters
3. Suggested actions
Do NOT perform calculations.
Use the provided numbers.
Maximum 100 words.
"""

    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=300,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": prompt}],
    )
    text = response.content[0].text
    text = text.replace("**", "")
    text = text.replace("*", "")
    text = text.replace("\n", " ")
    return text
