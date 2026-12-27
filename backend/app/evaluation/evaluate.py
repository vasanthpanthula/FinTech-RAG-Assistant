
import json
from datetime import datetime
from pathlib import Path

from backend.app.services.rag_pipeline import generate_answer


# Evaluation test dataset
TEST_CASES = [
    {
        "question": "What are the benefits of fixed deposits?",
        "expected_keywords": [
            "senior citizen",
            "0.50%",
            "liquidate"
        ],
        "expected_source": "sample_1.pdf"
    },
    {
        "question": "What is the minimum amount required to open a fixed deposit?",
        "expected_keywords": [
            "1,000"
        ],
        "expected_source": "sample_1.pdf"
    },
    {
        "question": "My UPI transaction failed but money was deducted. When will I receive a refund?",
        "expected_keywords": [
            "T+2",
            "business days"
        ],
        "expected_source": "sample_2.pdf"
    },
    {
        "question": "What documents are accepted for KYC verification?",
        "expected_keywords": [
            "Aadhaar",
            "PAN",
            "Passport",
            "Driving License",
            "Voter ID"
        ],
        "expected_source": "sample_6.pdf"
    }
]


def evaluate_rag():

    results = []
    passed = 0
    failed = 0

    print("\n===================================")
    print(" FINTECH RAG ASSISTANT EVALUATION")
    print("===================================\n")

    for index, test in enumerate(TEST_CASES, start=1):

        question = test["question"]
        expected_keywords = test["expected_keywords"]
        expected_source = test["expected_source"]

        print(f"\nTest Case {index}")
        print("Question:", question)

        try:
            response = generate_answer(question)

            answer = response["answer"]
            sources = response["sources"]

            answer_lower = answer.lower()

            # Check expected keywords
            matched_keywords = [
                keyword
                for keyword in expected_keywords
                if keyword.lower() in answer_lower
            ]

            keyword_score = (
                len(matched_keywords) / len(expected_keywords)
            ) * 100

            # Check expected source
            source_found = any(
                expected_source.lower() in source["file"].lower()
                for source in sources
            )

            # Test passes when all expected keywords and source exist
            test_passed = (
                len(matched_keywords) == len(expected_keywords)
                and source_found
            )

            if test_passed:
                passed += 1
                status = "PASSED"
            else:
                failed += 1
                status = "FAILED"

            print("Answer:", answer)
            print("Matched Keywords:", matched_keywords)
            print("Expected Source Found:", source_found)
            print("Keyword Score:", f"{keyword_score:.2f}%")
            print("Status:", status)

            results.append({
                "test_case": index,
                "question": question,
                "answer": answer,
                "matched_keywords": matched_keywords,
                "keyword_score": round(keyword_score, 2),
                "expected_source": expected_source,
                "source_found": source_found,
                "status": status
            })

        except Exception as error:

            failed += 1

            print("Error:", str(error))
            print("Status: FAILED")

            results.append({
                "test_case": index,
                "question": question,
                "error": str(error),
                "status": "FAILED"
            })

    # Calculate overall results
    total = len(TEST_CASES)
    accuracy = (passed / total) * 100

    print("\n===================================")
    print("          FINAL RESULTS")
    print("===================================")

    print("Total Test Cases:", total)
    print("Passed:", passed)
    print("Failed:", failed)
    print("Evaluation Accuracy:", f"{accuracy:.2f}%")

    print("===================================\n")

    # Save evaluation report
    report = {
        "project": "FinTech RAG Assistant",
        "evaluation_date": datetime.now().isoformat(),
        "total_tests": total,
        "passed": passed,
        "failed": failed,
        "accuracy_percentage": round(accuracy, 2),
        "test_results": results
    }

    report_path = (
        Path(__file__).resolve().parent / "evaluation_report.json"
    )

    with open(report_path, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4, ensure_ascii=False)

    print("Evaluation report saved to:")
    print(report_path)


if __name__ == "__main__":
    evaluate_rag()
