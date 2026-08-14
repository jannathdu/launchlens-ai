# LaunchLens AI

LaunchLens AI is an evidence-based product-launch decision agent for cross-border sellers.

The first MVP focuses on helping Chinese sellers evaluate consumer products for the Japanese market.

## Core Features

- Upload multilingual customer-review data
- Analyze Japanese and English reviews
- Calculate customer sentiment automatically
- Detect recurring customer pain points
- Compare demand, competition, margin, and localization readiness
- Generate an explainable opportunity score
- Recommend Launch, Improve, Avoid, or More Evidence Needed
- Download a market-entry decision report

## Decision Components

The opportunity score combines:

- Demand signal: 25%
- Customer sentiment: 20%
- Competitor opportunity gap: 15%
- Margin potential: 20%
- Localization readiness: 10%
- Evidence confidence: 10%

## Technology

- Python 3.13
- Streamlit
- Pandas
- Plotly
- OpenAI-compatible API support
- Alibaba Cloud Bailian and Qwen integration planned

## Run Locally

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py