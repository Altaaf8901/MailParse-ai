import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3:latest"

EMAIL_SAMPLES = [
    """Subject: Interview Request

Hi Altaaf,

We reviewed your application and would like to schedule an interview for the Customer Support Assistant role.
Are you available this Thursday at 10:00 AM?

Best,
Maya
Hiring Team
""",
    """Subject: Payment Reminder

Hello,

This is a reminder that your payment of $175 is due on March 22, 2026.
Please submit payment through the student portal to avoid late fees.

Thank you,
Billing Office
""",
    """Subject: Order Confirmation #48291

Hi,

Thanks for your purchase. Your order total was $43.27.
It will be shipped to 221B West Lane, Sacramento, CA.
Expected delivery date is March 20, 2026.

- Shop Team
"""
]

PROMPT_TEMPLATE = """You are extracting data for MailParsePhase1ExtractionV1.

Return valid JSON only.
Do not include markdown.
Do not include explanations.
Do not include notes.
Do not include code fences.
Do not include any text before or after the JSON.
Return exactly one complete JSON object.
Do not omit closing braces or closing brackets.
Make sure the JSON is fully closed and directly parseable.

Use exactly these keys and no others:
{{
  "email_type": "string",
  "from_name": "string",
  "from_email": "string",
  "subject": "string",
  "summary": "string",
  "action_requested": "string",
  "key_entities": ["string"]
}}

Rules:
- Use only these email_type values:
  - order_confirmation
  - inquiry
  - notification
- Do not output any email_type value outside that list.
- from_email must be an actual email address present in the email text, or "" if no email address appears.
- Never place a human name, team name, company name, or role title in from_email.
- from_name must be a human name, team name, organization name, or "" if not present.
- summary must always be filled when the email contains enough information to summarize.
- subject must contain the email subject only.
- action_requested should describe the main action requested from the recipient, or "" if none exists.
- key_entities should include obvious concrete items when present, such as:
  - dates
  - money amounts
  - order numbers
  - addresses
  - person names
  - team or organization names
  - product names
  - role names

Classification rules:
- order_confirmation = purchase, receipt, order confirmation, shipping, or delivery related email
- inquiry = asks a question, requests a reply, or asks for availability
- notification = reminder, alert, update, or informational notice

If a value is missing, use "" for string fields.
If no key entities are present, use [].
Do not leave out any required key.

Email:
\"\"\"
{email_text}
\"\"\"
"""


def send_to_ollama(prompt: str) -> str:
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload, timeout=120)
    response.raise_for_status()

    data = response.json()
    return data.get("response", "").strip()


def main():
    for i, email_text in enumerate(EMAIL_SAMPLES, start=1):
        print(f"\n=== EMAIL SAMPLE {i} ===")
        prompt = PROMPT_TEMPLATE.format(email_text=email_text)

        try:
            raw_response = send_to_ollama(prompt)
            print(raw_response)
        except requests.exceptions.RequestException as e:
            print(f"Request error: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")


if __name__ == "__main__":
    main()
