from datetime import datetime
date = input("Enter a date (DD/MM/YYYY): ")
day = datetime.strptime(date, "%d/%m/%Y").strftime("%A")
print(date, "is" ,day)