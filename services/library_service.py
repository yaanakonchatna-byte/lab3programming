from datetime import datetime, timedelta
from typing import List, Tuple, Dict
from interfaces.imember_service import IMemberService
from interfaces.ibook_repository import IBookRepository
from models.book import Book
from models.member import Member

class LibraryService(IMemberService):
    """Сервіс для управління бібліотечними операціями"""
    
    def __init__(self, book_repository: IBookRepository, members: Dict[str, Member] = None):
        # Dependency Injection через конструктор
        self._book_repository = book_repository
        self._members: Dict[str, Member] = members or {}
        self._borrow_period_days = 21  # Термін позичання
        self._initialize_sample_members()
    
    def _initialize_sample_members(self):
        """Ініціалізація тестових користувачів"""
        members = [
            Member(name="Іван Петренко", email="ivan@example.com", phone="+380501234567"),
            Member(name="Марія Коваленко", email="maria@example.com", phone="+380671234567"),
            Member(name="Олександр Сидоренко", email="alex@example.com", phone="+380631234567"),
            Member(name="Анна Мельник", email="anna@example.com", phone="+380971234567"),
        ]
        
        for member in members:
            self._members[member.id] = member
    
    def borrow_book(self, member_id: str, book_id: str) -> Tuple[bool, str]:
        # Перевірка чи існує користувач
        member = self._members.get(member_id)
        if not member:
            return False, "Користувача не знайдено"
        
        # Перевірка чи може користувач позичати книги
        if not member.can_borrow():
            return False, "Користувач вже має максимальну кількість книг (5)"
        
        # Перевірка чи існує книга
        book = self._book_repository.get_book(book_id)
        if not book:
            return False, "Книгу не знайдено"
        
        # Перевірка чи книга доступна
        if not book.is_available:
            return False, f"Книга '{book.title}' вже позичена іншим користувачем"
        
        # Виконання операції позичання
        now = datetime.now()
        book.is_available = False
        book.borrowed_by = member_id
        book.borrowed_date = now
        book.due_date = now + timedelta(days=self._borrow_period_days)
        
        member.borrowed_book_ids.append(book_id)
        
        return True, f"Книга '{book.title}' успішно позичена. Термін повернення: {book.due_date.strftime('%d.%m.%Y')}"
    
    def return_book(self, member_id: str, book_id: str) -> Tuple[bool, str]:
        member = self._members.get(member_id)
        book = self._book_repository.get_book(book_id)
        
        if not member:
            return False, "Користувача не знайдено"
        
        if not book:
            return False, "Книгу не знайдено"
        
        if book_id not in member.borrowed_book_ids:
            return False, "Ця книга не була позичена цим користувачем"
        
        if book.borrowed_by != member_id:
            return False, "Ця книга була позичена іншим користувачем"
        
        # Оновлення статусу книги
        book.is_available = True
        book.borrowed_by = None
        book.borrowed_date = None
        book.due_date = None
        
        # Видалення книги з списку позичених
        member.borrowed_book_ids.remove(book_id)
        
        # Перевірка на прострочення
        now = datetime.now()
        if book.due_date and now > book.due_date:
            overdue_days = (now - book.due_date).days
            return True, f"Книга '{book.title}' повернена з простроченням на {overdue_days} днів"
        
        return True, f"Книга '{book.title}' успішно повернена"
    
    def get_borrowed_books(self, member_id: str) -> List[Book]:
        member = self._members.get(member_id)
        if not member:
            return []
        
        books = []
        for book_id in member.borrowed_book_ids:
            book = self._book_repository.get_book(book_id)
            if book:
                books.append(book)
        
        return books
    
    def register_member(self, name: str, email: str, phone: str) -> Tuple[Member, str]:
        """Метод для реєстрації нового користувача"""
        # Перевірка чи email вже існує
        for existing_member in self._members.values():
            if existing_member.email == email:
                return None, "Користувач з таким email вже існує"
        
        member = Member(name=name, email=email, phone=phone)
        self._members[member.id] = member
        return member, f"Користувач {name} успішно зареєстрований"
    
    def get_member(self, member_id: str):
        return self._members.get(member_id)
    
    def get_all_members(self) -> List[Member]:
        return list(self._members.values())
    
    def add_new_book(self, title: str, author: str, isbn: str, year: int, genre: str) -> Book:
        """Метод для додавання нової книги"""
        book = Book(title=title, author=author, isbn=isbn, year=year, genre=genre)
        return self._book_repository.add_book(book)
    
    def search_books(self, query: str) -> List[Book]:
        """Метод для пошуку книг"""
        return self._book_repository.search_books(query)
    
    def get_overdue_books(self) -> List[Book]:
        """Метод для отримання прострочених книг"""
        overdue_books = []
        now = datetime.now()
        
        for book in self._book_repository.get_all_books():
            if not book.is_available and book.due_date and now > book.due_date:
                overdue_books.append(book)
        
        return overdue_books
    
    def get_popular_genres(self) -> Dict[str, int]:
        """Метод для отримання статистики за жанрами"""
        genres = {}
        for book in self._book_repository.get_all_books():
            if book.genre not in genres:
                genres[book.genre] = 0
            genres[book.genre] += 1
        
        return dict(sorted(genres.items(), key=lambda x: x[1], reverse=True))