from typing import Protocol


class ImportsRepository(Protocol):
    def existing_duplicate(self, row, user_id):
        """Return a duplicate warning for an import row, or an empty string."""

    def create_imported_client(self, row, user_id, source_label):
        """Persist one imported client and optional project/note records."""

    def commit(self):
        """Persist all pending changes for the current unit of work."""
