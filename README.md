# AI-Based Recommendation System for Client Clearance

A Python command-line tool that helps software teams turn brief or unclear client requirements into a suggested software solution. It asks follow-up questions when an input is very short, then recommends a platform, feature set, and technology stack using simple rule-based matching.

## Features

- Accepts a client's description of a business or software need.
- Prompts for business type, project scope, and preferred platform when the initial request is brief.
- Suggests a platform, relevant features, and a technology stack for supported business types.
- Includes a sample CSV dataset of client requirements for reference and future development.

## How it works

1. The command-line program collects a requirement from the user.
2. If the input contains fewer than five words, the clarification flow asks three follow-up questions.
3. A rule-based matcher checks for keywords such as restaurant, salon, retail, and logistics.
4. The program prints a recommended platform, features, and technology stack.

**Note:** Despite the project name, the current implementation is a rule-based prototype, not a trained machine-learning or NLP model. The CSV is loaded by the program but is not currently used to train or score recommendations.

## Technology

- Python 3
- pandas

## Project structure

```text
ai-client-clearance-recommendation/
├── client_requirements.csv
├── clarifier.py
├── model.py
├── recommendation_engine.py
├── requirements.txt
├── LICENSE
└── .gitignore
```

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/umershahid8901-sup/ai-client-clearance-recommendation.git
cd ai-client-clearance-recommendation
```

### 2. (Optional) Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

macOS / Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python recommendation_engine.py
```

Enter a business requirement when prompted. For a short description, answer the clarification questions to receive a recommendation.

## Current rule-based recommendations

| Detected business keyword | Suggested platform | Example features | Suggested stack |
|---|---|---|---|
| Restaurant | Mobile App | Menu, online ordering | Flutter + Firebase |
| Salon | Web App | Booking system, notifications | Django + React |
| Retail | Web App | Inventory, sales reports | MERN Stack |
| Logistics | Mobile + Web | Tracking, reports | React Native + Node.js |
| Other / no match | Web App | Basic management system | Python Flask + SQLite |

These are fixed keyword-based examples in the current prototype, not dynamically learned predictions.

## Dataset

`client_requirements.csv` contains sample rows with business type, example input, budget, scope, suggested platform, features, and technology stack. It is included as sample project data; the current recommendation function does not yet use these rows.

## Future improvements

- Use the dataset to build a data-driven recommendation approach.
- Add more robust requirement parsing and NLP-based intent detection.
- Validate budget, scope, and platform preferences in the recommendation logic.
- Add automated tests and clearer recommendation confidence or explanations.

## License

This project is distributed under the MIT License. See [LICENSE](LICENSE) for details.
