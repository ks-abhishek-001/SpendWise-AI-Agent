# SpendWise – Intelligent AI Expense Tracking Agent

A Python/Streamlit educational project that records expenses, categorises descriptions using machine learning, calculates monthly totals and budget balance, and generates simple spending insights.

## Run locally
1. Install Python 3.10 or newer.
2. Open a terminal in this folder.
3. Run `pip install -r requirements.txt`.
4. Run `streamlit run app.py`.
5. Open the local URL shown in the terminal.

## AI features
- TF-IDF text feature extraction
- Multinomial Naive Bayes expense categorisation
- Budget-aware decision rules
- Category-wise spending analysis
- Basic unusual-entry flag based on recorded category averages

## Files
- `app.py`: Streamlit interface and SQLite storage
- `agent.py`: classifier and insight logic
- `data/expense_training_data.csv`: labelled training examples
- `PROJECT_REPORT.md`: report draft

## GitHub
Create a public repository named `SpendWise-AI-Agent` and upload project files. Do not upload `spendwise.db`, virtual environments, or private financial records. Add genuine screenshots in a `screenshots/` folder.

## Limitations
The training dataset is small and predictions can be wrong. Review categories and expand the dataset before relying on the results. This is an educational tool, not a bank-connected service or financial adviser.
This project was developed using Python, Streamlit, and Machine Learning.