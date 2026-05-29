from isra.domain.imports import duplicate_key, normalize_import_row
from .ports import ImportsRepository


def build_import_preview(rows, user_id, imports_repository: ImportsRepository):
    preview = []
    seen = {}
    for index, raw_row in enumerate(rows, start=1):
        row = normalize_import_row(raw_row)
        errors = []
        warnings = []
        if not row["full_name"]:
            errors.append("Missing full_name/name.")
        if not row["email"] and not row["phone"]:
            errors.append("Add email or phone for duplicate detection.")

        key = duplicate_key(row)
        if key in seen:
            warnings.append(f"Duplicate inside file: row {seen[key]}.")
        else:
            seen[key] = index

        existing = imports_repository.existing_duplicate(row, user_id)
        if existing:
            warnings.append(existing)

        status = "error" if errors else "duplicate" if warnings else "ready"
        preview.append(
            {
                "row_number": index,
                "status": status,
                "errors": errors,
                "warnings": warnings,
                "data": row,
            }
        )
    return preview


def import_preview_rows(preview, user_id, source_label, imports_repository: ImportsRepository):
    summary = {"clients": 0, "projects": 0, "notes": 0, "skipped": []}
    for item in preview:
        if item["status"] != "ready":
            summary["skipped"].append(f"Row {item['row_number']}: {', '.join(item['errors'] + item['warnings'])}")
            continue
        created = imports_repository.create_imported_client(item["data"], user_id, source_label)
        summary["clients"] += created["clients"]
        summary["projects"] += created["projects"]
        summary["notes"] += created["notes"]
    imports_repository.commit()
    return summary
