from db.base_repo import BaseRepository
 
from models.author import Author
from models.link import Link


class LinkRepository(BaseRepository):
    model = Link
    
class AuthorRepository(BaseRepository):
    model = Author
