from isra.domain.imports import build_form_note, build_project_description, clean_cell


class SqliteImportsRepository:
    def __init__(self, db):
        self.db = db

    def existing_duplicate(self, row, user_id):
        email = clean_cell(row.get("email")).lower()
        phone = clean_cell(row.get("phone"))
        name = clean_cell(row.get("full_name")).lower()
        company = clean_cell(row.get("business_name")).lower()
        if email:
            match = self.db.execute(
                "SELECT id, name FROM clients WHERE user_id = ? AND lower(email) = ?",
                (user_id, email),
            ).fetchone()
            if match:
                return f"Existing email: {match['name']}"
        if phone:
            match = self.db.execute(
                "SELECT id, name FROM clients WHERE user_id = ? AND phone = ?",
                (user_id, phone),
            ).fetchone()
            if match:
                return f"Existing phone: {match['name']}"
        if name:
            match = self.db.execute(
                """
                SELECT id, name FROM clients
                WHERE user_id = ? AND lower(name) = ? AND lower(COALESCE(company, '')) = ?
                """,
                (user_id, name, company),
            ).fetchone()
            if match:
                return f"Existing name/company: {match['name']}"
        return ""

    def create_imported_client(self, row, user_id, source_label):
        form_note = build_form_note(row)
        business_name = clean_cell(row.get("business_name"))
        service_needed = clean_cell(row.get("service_needed"))
        self.db.execute(
            """
            INSERT INTO clients (user_id, name, company, phone, email, source, notes)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                user_id,
                clean_cell(row.get("full_name")),
                business_name,
                clean_cell(row.get("phone")),
                clean_cell(row.get("email")),
                source_label,
                form_note,
            ),
        )
        client_id = self.db.execute("SELECT last_insert_rowid()").fetchone()[0]
        created = {"clients": 1, "projects": 0, "notes": 0}

        if service_needed:
            project_name = f"{service_needed} - {business_name or clean_cell(row.get('full_name'))}"
            self.db.execute(
                """
                INSERT INTO projects
                (user_id, client_id, name, type, status, budget, paid_amount, start_date, deadline, description, technologies)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    user_id,
                    client_id,
                    project_name,
                    service_needed,
                    "New",
                    0,
                    0,
                    "",
                    "",
                    build_project_description(row),
                    "",
                ),
            )
            project_id = self.db.execute("SELECT last_insert_rowid()").fetchone()[0]
            self.db.execute(
                "INSERT INTO project_notes (user_id, project_id, note) VALUES (?, ?, ?)",
                (user_id, project_id, form_note),
            )
            created["projects"] = 1
            created["notes"] = 1
        return created

    def commit(self):
        self.db.commit()
