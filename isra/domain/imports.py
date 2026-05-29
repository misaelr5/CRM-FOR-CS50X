from .constants import EXPECTED_IMPORT_COLUMNS


def clean_cell(value):
    return (value or "").strip()


def build_form_note(row):
    labels = {
        "full_name": "Full name",
        "business_name": "Business name",
        "phone": "Phone",
        "email": "Email",
        "city": "City",
        "business_type": "Business type",
        "service_needed": "Service needed",
        "current_problem": "Current problem",
        "goal": "Goal",
        "budget_range": "Budget range",
        "urgency": "Urgency",
        "reference_links": "Reference links",
        "extra_notes": "Extra notes",
    }
    lines = ["Imported from Google Forms / Google Sheets CSV."]
    for column in EXPECTED_IMPORT_COLUMNS:
        value = clean_cell(row.get(column))
        if value:
            lines.append(f"{labels[column]}: {value}")
    return "\n".join(lines)


def build_project_description(row):
    parts = []
    for column, label in [
        ("current_problem", "Current problem"),
        ("goal", "Goal"),
        ("budget_range", "Budget range"),
        ("urgency", "Urgency"),
        ("reference_links", "Reference links"),
        ("extra_notes", "Extra notes"),
    ]:
        value = clean_cell(row.get(column))
        if value:
            parts.append(f"{label}: {value}")
    return "\n".join(parts)


def normalize_import_row(row):
    aliases = {
        "full_name": ["full_name", "name", "nombre", "nombre completo", "full name"],
        "business_name": ["business_name", "company", "empresa", "negocio", "business name"],
        "phone": ["phone", "telefono", "telÃ©fono", "whatsapp", "celular"],
        "email": ["email", "correo", "mail", "correo electronico", "correo electrÃ³nico"],
        "city": ["city", "ciudad"],
        "business_type": ["business_type", "rubro", "tipo de negocio", "business type"],
        "service_needed": ["service_needed", "servicio", "servicio requerido", "service needed"],
        "current_problem": ["current_problem", "problema", "current problem"],
        "goal": ["goal", "objetivo", "meta"],
        "budget_range": ["budget_range", "presupuesto", "budget range"],
        "urgency": ["urgency", "urgencia"],
        "reference_links": ["reference_links", "referencias", "links", "reference links"],
        "extra_notes": ["extra_notes", "notas", "comentarios", "extra notes"],
    }
    source = {str(key).strip().lower(): value for key, value in row.items()}
    normalized = {}
    for field, names in aliases.items():
        normalized[field] = ""
        for name in names:
            if name in source:
                normalized[field] = clean_cell(source[name])
                break
    return normalized


def duplicate_key(row):
    email = clean_cell(row.get("email")).lower()
    phone = clean_cell(row.get("phone"))
    name = clean_cell(row.get("full_name")).lower()
    company = clean_cell(row.get("business_name")).lower()
    if email:
        return ("email", email)
    if phone:
        return ("phone", "".join(char for char in phone if char.isdigit()) or phone.lower())
    return ("name_company", f"{name}|{company}")
