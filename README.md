# BCG – Rule-Based Financial Chatbot | Forage Virtual Internship (Task 2)

## 📌 Overview
This project is **Task 2** of the **BCG GenAI Job Simulation** on Forage.  
A rule-based financial chatbot built with **Streamlit** that answers predefined 
financial queries about companies using structured CSV data.

## 🤖 Chatbot Features
- Select a **Company** and **Fiscal Year** from dropdown menus
- Ask natural language questions about financial metrics
- Instant rule-based responses from real financial data

## 💬 Supported Queries
| Question Keywords | Response |
|---|---|
| `total revenue` | Total Revenue in $B |
| `net income` | Net Income in $B |
| `total assets` | Total Assets in $B |
| `total liabilities` | Total Liabilities in $B |
| `cash flow` | Cash Flow from Operations in $B |

## 🛠️ Tools & Libraries Used
- Python
- Streamlit
- Pandas

## 📁 Files
| File | Description |
|------|-------------|
| `app.py` | Main chatbot application |
| `financial_data.csv` | Source financial data |

## 🚀 How to Run
1. Clone this repository
2. Install dependencies:
```bash
   pip install streamlit pandas
```
3. Run the app:
```bash
   streamlit run app.py
```
4. Open browser at `http://localhost:8501`

## 📸 App Preview
> Select a company → Select a year → Type your financial question → Get instant answer!

## 📜 Disclaimer
This project was completed as part of a virtual experience program on 
[Forage](https://www.theforage.com/). It is for educational purposes only.
```

---

**Pro tip:** Agar dono tasks ek hi repo mein daalne hain, to structure yeh rakho:
```
📁 BCG-GenAI-Forage/
├── 📁 Task_1_Analysis/
│   └── notebook.ipynb
├── 📁 Task_2_Chatbot/
│   ├── app.py
│   └── financial_data.csv
└── README.md
```

Aur main repo ka title:
```
BCG GenAI Job Simulation | Forage Virtual Internship – Tasks 1 & 2
