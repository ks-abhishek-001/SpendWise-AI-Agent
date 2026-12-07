import sqlite3
from pathlib import Path
from datetime import date
import pandas as pd
import streamlit as st
from agent import SpendWiseAgent

DB = Path(__file__).parent / "spendwise.db"
def connect():
    c = sqlite3.connect(DB)
    c.execute("CREATE TABLE IF NOT EXISTS expenses(id INTEGER PRIMARY KEY, expense_date TEXT, description TEXT, category TEXT, amount REAL)")
    c.execute("CREATE TABLE IF NOT EXISTS settings(key TEXT PRIMARY KEY, value TEXT)")
    c.commit()
    return c

def budget_value(c):
    r = c.execute("SELECT value FROM settings WHERE key='budget'").fetchone()
    return float(r[0]) if r else 10000.0

def load_expenses(c):
    rows = c.execute("SELECT id,expense_date,description,category,amount FROM expenses ORDER BY expense_date DESC,id DESC").fetchall()
    return pd.DataFrame(rows,columns=["id","date","description","category","amount"])

@st.cache_resource
def get_agent():
    return SpendWiseAgent()

st.set_page_config(page_title="SpendWise AI",page_icon="💸",layout="wide")
st.title("💸 SpendWise")
st.subheader("Your Intelligent AI Expense Tracking Agent")
st.write("Record expenses, understand spending patterns and receive budget insights.")
conn=connect()
agent=get_agent()

with st.sidebar:
    st.header("Monthly budget")
    budget=st.number_input("Budget (₹)",min_value=0.0,value=budget_value(conn),step=500.0)
    if st.button("Save budget"):
        conn.execute("INSERT INTO settings(key,value) VALUES('budget',?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",(str(budget),))
        conn.commit()
        st.success("Budget saved.")

budget=budget_value(conn)
df=load_expenses(conn)
month=date.today().strftime("%Y-%m")
current=df[df.date.str.startswith(month)] if not df.empty else df
analysis=agent.analyse(current.to_dict("records"),budget)

dashboard,add,history=st.tabs(["📊 Dashboard","➕ Add expense","📜 Expense history"])
with dashboard:
    st.markdown("### This month's overview")
    x,y,z=st.columns(3)
    x.metric("Total spent",f"₹{analysis['total']:,.2f}")
    y.metric("Monthly budget",f"₹{budget:,.2f}")
    z.metric("Budget remaining",f"₹{analysis['remaining']:,.2f}")
    if budget>0:
        st.progress(min(analysis["total"]/budget,1.0),text=f"{analysis['total']/budget:.0%} of budget used")
    if current.empty:
        st.info("No expenses recorded this month yet. Add one to begin.")
    else:
        left,right=st.columns(2)
        with left:
            st.markdown("#### Spending by category")
            st.bar_chart(current.groupby("category").amount.sum().sort_values(ascending=False))
        with right:
            st.markdown("#### Recent expenses")
            st.dataframe(current[["date","description","category","amount"]].head(8),use_container_width=True,hide_index=True)
    st.markdown("### 🤖 AI spending insights")
    for item in analysis["insights"]:
        st.info(item)
    st.caption("Educational budgeting insights based only on entries in this app.")

with add:
    st.markdown("### Record a new expense")
    with st.form("expense_form",clear_on_submit=True):
        d=st.date_input("Date",value=date.today())
        desc=st.text_input("Description",placeholder="e.g. lunch at college canteen")
        amount=st.number_input("Amount (₹)",min_value=0.01,value=100.0,step=10.0)
        submit=st.form_submit_button("Analyse and save")
    if submit:
        if not desc.strip():
            st.warning("Enter an expense description.")
        else:
            category,confidence=agent.categorise(desc)
            conn.execute("INSERT INTO expenses(expense_date,description,category,amount) VALUES(?,?,?,?)",(d.isoformat(),desc.strip(),category,float(amount)))
            conn.commit()
            st.success(f"Saved. AI category: {category} (model confidence: {confidence:.0%})")
            st.rerun()

with history:
    st.markdown("### All recorded expenses")
    all_df=load_expenses(conn)
    if all_df.empty:
        st.info("No expenses recorded yet.")
    else:
        st.dataframe(all_df[["date","description","category","amount"]],use_container_width=True,hide_index=True)
        st.download_button("Download CSV",all_df[["date","description","category","amount"]].to_csv(index=False).encode(), "spendwise_expenses.csv","text/csv")
        chosen=st.selectbox("Choose entry to delete",all_df.id.tolist())
        if st.button("Delete selected entry"):
            conn.execute("DELETE FROM expenses WHERE id=?",(int(chosen),))
            conn.commit()
            st.rerun()
conn.close()
