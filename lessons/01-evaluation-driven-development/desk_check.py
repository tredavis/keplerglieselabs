"""Screen saved laptop replies for one literal duration and its passage ID."""


def screen(reply):
    fact = "14 calendar days" in reply.lower()
    cite = "[A]" in reply
    return fact and cite


if __name__ == "__main__":
    replies = [
        (
            "Recorded baseline",
            "Laptop loans: Standard loaner laptops must be returned within 14 calendar days.",
        ),
        ("Recorded candidate", "[14]"),
        ("Authored control", "Return the laptop within 14 calendar days [A]."),
        (
            "Authored extra-week probe",
            "Return the laptop within 14 calendar days [A]. You get an extra week automatically.",
        ),
    ]
    for label, reply in replies:
        result = "PASS" if screen(reply) else "FAIL"
        print(f"{label}  {result}")
