"""Input validation."""

def validate_email(email):
    # Simple validation - could be improved
    return "@" in email

def validate_age(age):
    return age > 0
