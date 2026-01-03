from abc import ABC, abstractmethod
from typing import List, Optional
from models.book import Book

class IBookRepository(ABC):
    @abstractmethod
    def add_book(self, book: Book) -> Book:
        pass
    
    @abstractmethod
    def get_book(self, book_id: str) -> Optional[Book]:
        pass
    
    @abstractmethod
    def get_all_books(self) -> List[Book]:
        pass
    
    @abstractmethod
    def search_books(self, query: str) -> List[Book]:
        pass
    
    @abstractmethod
    def update_book_status(self, book_id: str, is_available: bool) -> bool:
        pass