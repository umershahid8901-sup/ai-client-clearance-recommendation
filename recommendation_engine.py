from pathlib import Path

import pandas as pd

from clarifier import clarify_input
from model import recommend_solution


def main():
    # Load the sample dataset. The current rule-based recommender does not
    # yet use its rows to calculate recommendations.
    dataset_path = Path(__file__).resolve().parent / "client_requirements.csv"
    data = pd.read_csv(dataset_path)

    print("Welcome to the AI Client Recommendation System!")
    user_input = input("Tell me about your business requirement: ").strip()

    if not user_input:
        print("Please enter a requirement and try again.")
        return

    if len(user_input.split()) < 5:
        user_input = clarify_input(user_input)

    recommendation = recommend_solution(user_input, data)

    print("\nRecommended Solution:")
    print(f"Platform: {recommendation['platform']}")
    print(f"Features: {recommendation['features']}")
    print(f"Tech Stack: {recommendation['techstack']}")


if __name__ == "__main__":
    main()
