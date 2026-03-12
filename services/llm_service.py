import os
import re
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")


def generate_esg_scores(stock_data: dict, news: list, sentiment: float) -> dict:
    prompt = f"""
You are an ESG financial analyst.

Analyze the company using:

Stock Data:
{stock_data}

News Headlines:
{news}

Sentiment Score:
{sentiment}

Return EXACTLY in this format:

Environmental: <number 0-100>
Social: <number 0-100>
Governance: <number 0-100>
Explanation: <short explanation>

Do not include anything else.
"""

    try:
        response = model.generate_content(
            prompt,
            generation_config={
                "temperature": 0.3,
                "max_output_tokens": 300,
            },
        )

        text = response.text

        env = re.search(r"Environmental:\s*(\d+)", text)
        soc = re.search(r"Social:\s*(\d+)", text)
        gov = re.search(r"Governance:\s*(\d+)", text)
        exp = re.search(r"Explanation:\s*(.*)", text)

        return {
            "environmental": int(env.group(1)) if env else 50,
            "social": int(soc.group(1)) if soc else 50,
            "governance": int(gov.group(1)) if gov else 50,
            "explanation": exp.group(1) if exp else "No explanation returned."
        }

    except Exception as e:
        print("Gemini error:", e)

        return {
            "environmental": 50,
            "social": 50,
            "governance": 50,
            "explanation": "Fallback ESG score due to parsing error."
        }