from abc import ABC, abstractmethod
from typing import List, Tuple
from models.book import Book

class IMemberService(ABC):
    @abstractmethod
    def borrow_book(self, member_id: str, book_id: str) -> Tuple[bool, str]:
        pass
    
    @abstractmethod
    def return_book(self, member_id: str, book_id: str) -> Tuple[bool, str]:
        pass
    
    @abstractmethod
    def get_borrowed_books(self, member_id: str) -> List[Book]:
        pass