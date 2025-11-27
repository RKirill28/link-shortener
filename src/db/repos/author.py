from db.base_repo import BaseRepository

from src.models.author import Author


class AuthorRepository(BaseRepository):
    model = Author
