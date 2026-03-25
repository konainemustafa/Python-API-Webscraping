import pandas
import random
import datetime as dt
import smtplib


myemail = "bacbcbsc#!@#1ewdf"
password = "nvjbvb12345t6787jvjv2"
def send_email():
        connection = smtplib.SMTP("smtp.gmail.com", 587)
        connection.starttls()
        connection.login(user=myemail, password=password)
        connection.sendmail(
            from_addr=myemail,
            to_addrs="konainemustafa@gmail.com",
            msg=f"Subject: Birthday Wish\n\n{text}"
        )
        connection.close()

# Read CSV
data = pandas.read_csv(r"K:\Every Day work\Birthday Wisher\birthdays.csv")

# Drop rows with missing day or month
data = data.dropna(subset=["day", "month"])

# Convert day/month to integers
data["day"] = data["day"].astype(int)
data["month"] = data["month"].astype(int)

# Get today
today = dt.datetime.now()
today_day = today.day
today_month = today.month


letters = [r"K:\Every Day work\Birthday Wisher\letter_templates\letter_1.txt",
           r"K:\Every Day work\Birthday Wisher\letter_templates\letter_2.txt",
           r"K:\Every Day work\Birthday Wisher\letter_templates\letter_3.txt"]

found = False
for index, row in data.iterrows():
    day = row["day"]
    month = row["month"]
    if day == today_day and month == today_month:
        found = True
        name = row["name"]
        chosen_letter = random.choice(letters)
        with open(chosen_letter) as file:
            letter_text = file.read()
        final_letter = letter_text.replace("[NAME]", name)
        text = final_letter
        send_email()
if not found:
    print("No birthdays today.")




# 3. If step 2 is true, pick a random letter from letter templates and replace the [NAME] with the person's actual name from birthdays.csv

# 4. Send the letter generated in step 3 to that person's email address.




