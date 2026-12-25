import os

TEXT = """Ledgerly sells an invoicing app for freelancers: send invoices, track due dates, take card payments.

My job: rewrite three payment and form error messages.

First version:
1. "Sorry, something went wrong with your payment. Please try again."
2. "That date doesn't look right. Please check it and try again."
3. "We couldn't save your invoice. Please review it and retry."

Score: 6/10. Shift lead: "Polite, but vague. Every message must say exactly what's wrong and what to do next."

Second version:
1. "Payment failed: this card expired in 03/2026. Enter a card with a later expiry date, then tap Pay again."
2. "Due date 12 May is before the issue date, 20 May. Choose a due date on or after 20 May, then tap Save."
3. "Can't save: the client email is missing an @. Fix it, like name@studio.com, then tap Save."

Final score: 9/10. Shift lead: "Each one names the problem and the next step. You're hired."
"""


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        pass
    print(TEXT, end="")


if __name__ == "__main__":
    main()
