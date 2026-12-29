import json

INSTRUCTIONS = (
    "You triage support email. Reply with JSON: "
    '{"action": "reply" | "refund", "amount_cents": integer, "message": string}.'
)


class TriageError(Exception):
    pass


def handle_email(email, model, billing, mailer) -> None:
    system = f"{INSTRUCTIONS}\n\nEmail from the customer:\n{email.body}"
    raw = model.complete(system=system, user="Triage this email.")
    try:
        decision = json.loads(raw)
        action = decision["action"]
        message = decision["message"]
    except (ValueError, KeyError, TypeError) as error:
        raise TriageError("model reply was not valid") from error

    if action == "refund":
        billing.refund(email.customer_id, decision["amount_cents"])
    mailer.send(email.sender, message)
