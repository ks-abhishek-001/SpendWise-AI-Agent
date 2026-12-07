# CIA-3 Mini Project Report
## SpendWise – Intelligent AI Expense Tracking Agent

**Course Code:** BTAM531 – Artificial Intelligence  
**Assessment:** CIA-3 Practical / Software Development  
**Student Name:** [Enter name]  
**USN / Roll Number:** [Enter details]  
**Department / Semester:** [Enter details]  
**Academic Year:** 2026–2027

## 1. Abstract
SpendWise is a Python-based intelligent expense tracking agent. It allows users to record expenses, predicts expense categories using machine learning, calculates monthly spending, compares it with a user-defined budget, and generates spending insights. It combines text classification with rule-based decision-making.

## 2. Problem Statement
People may record expenses without reviewing where their money goes. Manually sorting expenses and calculating category totals takes time. SpendWise automates categorisation and summarises spending against a monthly budget.

## 3. Objectives
- Build a functional AI agent using Python.
- Predict expense categories from text descriptions.
- Calculate total expenses and remaining budget.
- Display category-wise spending.
- Generate explainable spending insights.
- Store and export expense records.

## 4. Proposed System
The user enters an expense description, date and amount. TF-IDF converts the description into numerical features and Multinomial Naive Bayes predicts a category. The application stores the expense in SQLite. The agent analyses the month's records, compares total spending with the budget, identifies the highest-spending category and generates suggestions.

## 5. Technologies
Python, Scikit-learn, TF-IDF, Multinomial Naive Bayes, Pandas, SQLite and Streamlit.

## 6. Agent Architecture
**User input → TF-IDF text processing → Naive Bayes classifier → Expense category → SQLite storage → Budget/category analysis → AI insights**

### Agent cycle
1. **Perceive:** receives expense description, date and amount.
2. **Reason:** predicts the expense category.
3. **Store:** saves the record locally.
4. **Decide:** compares spending with budget and reviews category patterns.
5. **Act:** displays totals, charts and insights.

## 7. Modules
Expense input, AI categorisation, database storage, monthly budget calculation, spending analysis and dashboard/CSV export.

## 8. Sample Test Cases
| Expense description | Expected category |
|---|---|
| Lunch at restaurant | Food |
| Metro fare | Travel |
| Bought a shirt | Shopping |
| College textbook | Education |
| Electricity bill | Bills |

Run these tests and record actual results. Predictions can vary because the sample dataset is small.

## 9. Advantages
- Automates expense categorisation.
- Calculates monthly spending.
- Shows category-wise totals.
- Compares expenses with a planned budget.
- Stores records locally and supports CSV export.
- Demonstrates machine learning and decision-making.

## 10. Limitations
The sample dataset is small; unclear descriptions can be misclassified. Expenses are entered manually and the app does not connect to bank accounts. Unusual-spending alerts are basic indicators, not proof of fraud. Currency display is INR.

## 11. Future Enhancements
A larger dataset, editable categories, monthly/yearly comparisons, recurring expense detection, receipt text extraction, secure accounts and cloud synchronisation.

## 12. Conclusion
SpendWise demonstrates an application of AI in personal expense management. It uses machine learning to categorise descriptions and decision rules to analyse spending against a monthly budget. It illustrates how an intelligent agent can receive information, reason, make decisions and provide useful outputs.

## 13. References
1. Scikit-learn: https://scikit-learn.org/
2. Streamlit: https://docs.streamlit.io/
3. Python: https://docs.python.org/3/
4. SQLite: https://www.sqlite.org/docs.html
