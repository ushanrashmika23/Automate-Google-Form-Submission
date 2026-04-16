import pandas as pd
import requests
import time

FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLSeJzI6Umbglc8bGq6pnkCW2AuznCuAIqUJHdWv6Wbvq4Bv_Xw/formResponse"

FILE_PATH = "data.xlsx"

df = pd.read_excel(FILE_PATH)

print(f"Total rows found: {len(df)}")

for i, row in df.iterrows():

    try:
        data = {
            # Section A
            "entry.1702856054": str(row["1. Gender"]).strip(),
            "entry.358632812": str(row["2. Age"]).strip(),
            "entry.1707154894": str(row["3. Degree Program"]).strip(),
            "entry.1244850722": str(row["4. Current GPA Range"]).strip(),

            # Section B
            "entry.920637133": str(row["5. How often do you study outside lecture hours?"]).strip(),
            "entry.197211102": str(row["6. How do you usually prepare for exams?"]).strip(),
            "entry.1393691446": str(row["7. How many hours do you study per day (average)?"]).strip(),
            "entry.564386188": str(row["8. Do you complete assignments on time?"]).strip(),

            # Section C
            "entry.2047621693": str(row["9. How often do you feel stressed due to academic pressure?"]).strip(),
            "entry.1399395162": str(row["10. Do you sacrifice sleep to achieve better academic results?"]).strip(),
            "entry.1223755976": str(row["11. I feel confident in my academic abilities."]).strip(),
            "entry.944578572": str(row["12. Do you compare your academic performance with others?"]).strip(),

            # Section D
            "entry.1112822300": str(row["13. How has academic workload affected your social life?"]).strip(),
            "entry.1559213219": str(row["14. Do you participate in extracurricular activities?"]).strip(),
            "entry.1915437691": str(row["15. I can balance my academic and personal life effectively."]).strip(),

            # Section E
            "entry.175157798": str(row["16. Briefly explain how your academic performance affects your behavior or lifestyle."]).strip()
        }

        response = requests.post(FORM_URL, data=data)

        if response.status_code == 200:
            print(f"Row {i+1} submitted successfully")
        else:
            print(f"Row {i+1} failed (Status: {response.status_code})")

        time.sleep(0.8)

    except Exception as e:
        print(f"Error in row {i+1}: {e}")

print("Done submitting all responses!")