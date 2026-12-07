from pathlib import Path
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

DATA = Path(__file__).parent / "data" / "expense_training_data.csv"
TIPS = {
 "Food":"Review frequent small food purchases and plan meals where practical.",
 "Travel":"Compare travel options and combine trips where practical.",
 "Shopping":"Consider waiting before making non-essential purchases.",
 "Education":"Track study expenses separately so essential learning costs remain visible.",
 "Bills":"Review recurring bills and subscriptions periodically.",
 "Health":"Keep necessary health expenses in your budget; do not skip essential care.",
 "Entertainment":"Set a comfortable entertainment limit in advance.",
 "Other":"Use a more detailed description to improve categorisation."
}

class SpendWiseAgent:
    def __init__(self):
        df = pd.read_csv(DATA)
        self.model = Pipeline([
            ("tfidf", TfidfVectorizer(ngram_range=(1,2), lowercase=True)),
            ("classifier", MultinomialNB())
        ])
        self.model.fit(df.description, df.category)

    def categorise(self, description):
        probs = self.model.predict_proba([description])[0]
        i = probs.argmax()
        category, confidence = self.model.classes_[i], float(probs[i])
        return (category if confidence >= 0.30 else "Other"), confidence

    def analyse(self, expenses, budget):
        if not expenses:
            return {"total":0.0, "remaining":budget, "top":"None", "top_amount":0.0,
                    "insights":["Add your first expense to begin your analysis."]}
        df = pd.DataFrame(expenses)
        total = float(df.amount.sum())
        totals = df.groupby("category").amount.sum().sort_values(ascending=False)
        top, top_amount = str(totals.index[0]), float(totals.iloc[0])
        remaining = float(budget) - total
        usage = total / budget if budget > 0 else 0
        if budget > 0 and usage >= 1:
            msg = f"You have exceeded your monthly budget by ₹{abs(remaining):,.2f}. Review upcoming non-essential spending."
        elif budget > 0 and usage >= .8:
            msg = f"You have used {usage:.0%} of your monthly budget. Keep an eye on the remaining amount."
        else:
            msg = f"You have used {usage:.0%} of your monthly budget. You are currently within your planned limit." if budget > 0 else "Set a monthly budget to track your budget balance."
        insights = [msg, f"Your highest spending category is {top} at ₹{top_amount:,.2f}.", TIPS.get(top,TIPS["Other"])]
        for cat, group in df.groupby("category"):
            if len(group) >= 3:
                avg, latest = float(group.amount.mean()), float(group.iloc[0].amount)
                if avg > 0 and latest > 2*avg:
                    insights.append(f"A recent {cat} entry (₹{latest:,.2f}) is more than twice the average of your recorded {cat} entries. Check whether it is expected.")
                    break
        return {"total":total, "remaining":remaining, "top":top, "top_amount":top_amount,
                "category_totals":totals.to_dict(), "insights":insights}
