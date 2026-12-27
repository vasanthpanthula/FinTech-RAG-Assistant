
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

from backend.app.services.retrieval import search_documents

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=API_KEY)

MODEL_NAME = "gemini-3.5-flash-lite"


def generate_answer(question):

    # Retrieve relevant documents
    documents = search_documents(question, top_k=10)

    if not documents:
        return {
            "answer": "Sorry, I couldn't find relevant information in the knowledge base.",
            "sources": []
        }

    q = question.lower()

    # Detect fixed deposit benefits questions
    is_fd_benefits = (
        any(term in q for term in ["fixed deposit", "deposit", "fd"])
        and any(term in q for term in [
            "benefit", "benefits", "advantage",
            "advantages", "feature", "features", "perks"
        ])
    )

    # Select focused context for benefits questions
    if is_fd_benefits:

        benefit_documents = []

        for document in documents:
            text = document["text"].lower()

            if any(term in text for term in [
                "senior citizen rate advantage",
                "premature withdrawal permitted",
                "premature liquidation",
                "additional interest rate"
            ]):
                benefit_documents.append(document)

        # Use focused documents when available
        if benefit_documents:
            selected_documents = benefit_documents[:3]
        else:
            selected_documents = documents[:5]

    else:
        selected_documents = documents

    # Build context
    context_parts = []

    for index, document in enumerate(selected_documents, start=1):

        context_parts.append(
            f"""
Document {index}
Source: {document['source']}
Page: {document['page']}
Content:
{document['text']}
"""
        )

    context = "\n".join(context_parts)

    # Specific instructions for benefits questions
    if is_fd_benefits:

        task_instruction = """
The customer is asking about Fixed Deposit benefits.

Carefully inspect the supplied context.
If it mentions senior citizen interest advantages,
premature withdrawal, or other benefits, explain those
benefits clearly using the exact information provided.

Do not say the information is unavailable when the
context contains these details.
Do not invent additional benefits.
"""

    else:

        task_instruction = """
Answer the customer's question using the supplied context.
If the context does not contain the answer, clearly say:
"I could not find this information in the provided documents."
"""

    prompt = f"""
You are FinBase's financial customer support assistant.

Follow these rules:

1. Use ONLY the supplied knowledge base context.
2. Never invent financial facts, amounts, rates, or policies.
3. Answer directly when the information is available.
4. If multiple relevant documents are available, combine
   their information accurately.
5. Use simple and clear language.
6. Use bullet points when listing information.
7. Preserve financial amounts, dates, and terms exactly.
8. Do not provide unsupported financial recommendations.

{task_instruction}

KNOWLEDGE BASE CONTEXT:
{context}

CUSTOMER QUESTION:
{question}

Write a clear, accurate answer:
"""

    # Generate answer using Gemini
    try:

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=0.1
            )
        )

        answer = response.text or (
            "Sorry, I could not generate an answer. Please try again."
        )

    except Exception as e:

        print("Gemini API Error:", str(e))
        raise

    # Collect sources from documents actually sent to Gemini
    sources = []

    for document in selected_documents:

        source = {
            "file": document["source"],
            "page": document["page"]
        }

        if source not in sources:
            sources.append(source)

    return {
        "answer": answer,
        "sources": sources
    }


if __name__ == "__main__":

    test_questions = [
        "What are the benefits of fixed deposits?",
        "What is the minimum amount required to open a fixed deposit?",
        "My UPI transaction failed but money was deducted. When will I receive a refund?",
        "What documents are accepted for KYC verification?"
    ]

    for question in test_questions:

        result = generate_answer(question)

        print("\nQuestion:", question)
        print("\nGemini Answer:")
        print(result["answer"])

        print("\nSources:")

        for source in result["sources"]:
            print(f"{source['file']} - Page {source['page']}")
