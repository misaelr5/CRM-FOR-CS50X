from functools import wraps
from flask import flash, redirect, session, url_for


def login_required(view):
    """Redirect users to login before they can access private routes."""
    @wraps(view)
    def wrapped_view(**kwargs):
        if session.get("user_id") is None:
            flash("Please log in to access the ISRA workspace.", "error")
            return redirect(url_for("login"))
        return view(**kwargs)

    return wrapped_view


def money(value):
    """Format money values consistently for templates."""
    try:
        amount = float(value or 0)
    except (TypeError, ValueError):
        amount = 0
    return f"${amount:,.2f}"


def to_float(value, default=0):
    """Return a non-negative float for form fields."""
    try:
        number = float(value or default)
    except (TypeError, ValueError):
        return default
    return max(number, 0)


TRANSLATIONS = {
    "es": {
        "Business Ops": "Operaciones",
        "Internal client and project operations": "Operaciones internas de clientes y proyectos",
        "Dashboard": "Panel",
        "Clients": "Clientes",
        "Projects": "Proyectos",
        "Tasks": "Tareas",
        "Imports": "Importaciones",
        "Logout": "Salir",
        "Language": "Idioma",
        "English": "Inglés",
        "Spanish": "Español",
        "Switch to Spanish": "Cambiar a español",
        "Switch to English": "Cambiar a inglés",
    },
}


def translate(key, lang="en"):
    return TRANSLATIONS.get(lang, {}).get(key, key)
