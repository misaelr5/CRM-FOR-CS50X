def validate_required(fields):
    errors = []
    for label, value in fields:
        if not value or not value.strip():
            errors.append(f"{label} is required.")
    return errors
