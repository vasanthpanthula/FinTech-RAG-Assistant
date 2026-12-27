
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

from backend.app.services.retrieval import search_documents

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY", "").strip()

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=API_KEY)

MODEL_NAME = "gemini-3.5-flash-lite"


def format_currency(text):
    """Correct common rupee symbol extraction errors."""

    replacements = {
        "I1,00,000": "₹1,00,000",
        "I50,000": "₹50,000",
        "I10,000": "₹10,000",
        "I5,000": "₹5,000",
        "I1,000": "₹1,000",
        "I500": "₹500",
        "I100": "₹100",
        "I50": "₹50",
        "I10": "₹10",
    }

    for old, new in replacements.items():
        text = text.replace(old, new)

    return text


def generate_answer(question):

    documents = search_documents(question, top_k=10)

    if not documents:
        return {
            "answer": "I couldn't find relevant information in the provided documents.",
            "sources": []
        }

    # Fixed Deposit benefits handling
    is_fd_benefits = (
        "fixed deposit" in question.lower()
        and "benefit" in question.lower()
    )

    if is_fd_benefits:

        keywords = [
            "senior citizen rate advantage",
            "premature withdrawal permitted",
            "premature liquidation",
            "additional interest rate"
        ]

        focused_documents = [
            doc for doc in documents
            if any(
                keyword in doc["text"].lower()
                for keyword in keywords
            )
        ]

        if focused_documents:
            documents = focused_documents[:3]

    # Prepare context
    context = ""

    for doc in documents:
        context += (
            f"\nSource: {doc['source']}, "
            f"Page: {doc['page']}\n"
            f"{doc['text']}\n"
        )

    prompt = f"""
You are FinBase's AI-powered FinTech Customer Support Assistant.

Answer the customer's question using ONLY the provided context.

IMPORTANT RULES:

1. Never invent financial information.
2. Give clear and simple answers.
3. If information is unavailable, say:
   "I couldn't find this information in the provided documents."
4. Include relevant amounts, dates, percentages and conditions.
5. Use the Indian Rupee symbol ₹ for currency amounts.
6. For Fixed Deposit benefits, mention senior citizen
   interest advantages and premature withdrawal conditions
   when available in the context.
7. Do not provide unsupported information.
8. Do not omit important conditions or penalties.

CONTEXT:
{context}

CUSTOMER QUESTION:
{question}

ANSWER:
"""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0.1
        )
    )

    answer = response.text.strip()

    # Fix currency formatting
    answer = format_currency(answer)

    # Prepare source citations
    sources = []

    for doc in documents:

        source_info = {
            "file": doc["source"],
            "page": doc["page"]
        }

        if source_info not in sources:
            sources.append(source_info)

    return {
        "answer": answer,
        "sources": sources
    }
