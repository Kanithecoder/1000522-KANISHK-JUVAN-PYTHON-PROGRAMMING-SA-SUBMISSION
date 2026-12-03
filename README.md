# ShopImpact | Conscious Shopping Dashboard

**[Open the live Streamlit app](https://1000522-kanishk-juvan-python-programming-sa-submission-h9uulny.streamlit.app/)**

ShopImpact is a Python and Streamlit purchase journal that helps shoppers explore the estimated carbon footprint of everyday purchases. Add an item to compare its estimated impact with a suggested alternative and see how it contributes to your monthly total.

| Submission detail | Information |
| --- | --- |
| Student | Kanishk Juvan |
| Candidate registration number | 1000522 |
| Programme | IBCP |
| CRS | Artificial Intelligence |
| Course | Python Programming |
| Assessment | Year 1 Summative Assessment, Scenario 1 |

## Features

- **Purchase entry** records the sector, product category, brand or item name, unit price, quantity, and date.
- **Monthly snapshot** shows spending, estimated CO₂e, potential difference from suggested alternatives, and the number of purchases in the current calendar month. An adjustable carbon guide shows how much of the monthly guide has been used.
- **Category chart** breaks down the current month's estimated footprint.
- **Purchase journal** displays purchases logged in the current session and supports CSV export.
- **Demo factor catalog** lists the assumptions used in the calculations and the suggested alternatives.

## How it works

The catalog is stored as a list of Python dictionaries. When a purchase is saved, the app looks up the selected category and multiplies total spend, expressed in thousands of rupees, by its emission factor. Streamlit Session State holds the purchase journal, and pandas filters the current month's records and groups them for the category chart.

```text
Total spend (₹) = unit price × quantity
Estimated impact (kg CO₂e) = (total spend ÷ 1,000) × category factor
```

For example, one ₹500 acrylic knitwear purchase uses the demo factor of 4.00 kg CO₂e per ₹1,000, giving an estimated **2.00 kg CO₂e**. The alternative estimate uses the same spend with the alternative's factor. The difference shown is a potential reduction under those demo assumptions.

The factors are illustrative classroom values. Purchases are held for the active session. Download the CSV to keep a copy of your entries.

## Run locally

With Python installed, open a terminal and run these commands:

```powershell
git clone https://github.com/Kanithecoder/1000522-KANISHK-JUVAN-PYTHON-PROGRAMMING-SA-SUBMISSION.git
cd 1000522-KANISHK-JUVAN-PYTHON-PROGRAMMING-SA-SUBMISSION
py -m pip install -r requirements.txt
py -m streamlit run app.py
```

On macOS or Linux, use `python3` in place of `py`. Open [localhost:8501](http://localhost:8501) if the browser does not open automatically.

## Deploy on Streamlit Community Cloud

In Streamlit Community Cloud, create an app from this GitHub repository. Select the `main` branch and set the entry point to `app.py`. Streamlit installs the dependencies listed in `requirements.txt` when it builds the app.

| File | Purpose |
| --- | --- |
| [app.py](app.py) | Dashboard interface, demo catalog, calculation logic, and CSV export |
| [requirements.txt](requirements.txt) | Streamlit dependency for local installation and cloud deployment |
