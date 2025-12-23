import requests
from bs4 import BeautifulSoup
import smtplib
import config

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/124.0.0.0 Safari/537.36"
}

def get_price():
    response = requests.get(config.URL, headers=headers)
    soup = BeautifulSoup(response.content, "lxml")

    title = soup.find("span", id="productTitle").get_text(strip=True)
    price = soup.find("span", class_="a-price-whole").get_text(strip=True)

    price = int(price.replace(",", "").replace("₹", "").strip())
    return title, price

def send_email(product, price):
    subject = "Amazon Price Alert!"
    body = f"{product}\nPrice: ₹{price}\nBuy now: {config.URL}"
    message = f"Subject: {subject}\n\n{body}"

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(config.SENDER_EMAIL, config.EMAIL_PASSWORD)
        server.sendmail(config.SENDER_EMAIL, config.RECEIVER_EMAIL, message)

    print("📩 Email sent!")

def main():
    product, price = get_price()
    print(f"{product} → ₹{price}")

    if price < config.TARGET_PRICE:
        send_email(product, price)
    else:
        print("Price still high, waiting...")

if __name__ == "__main__":
    main()