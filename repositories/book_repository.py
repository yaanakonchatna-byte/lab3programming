from typing import List, Optional, Dict
from interfaces.ibook_repository import IBookRepository
from models.book import Book

class InMemoryBookRepository(IBookRepository):
    """Реалізація репозиторію книг у пам'яті"""
    
    def __init__(self):
        self._books: Dict[str, Book] = {}
        self._initialize_sample_data()
    
    def _initialize_sample_data(self):
        """Ініціалізація тестових даних"""
        books = [
            # Українська класика
            Book(title="Кобзар", author="Тарас Шевченко", isbn="978-966-10-0123-4", year=1840, genre="Поезія"),
            Book(title="Лісова пісня", author="Леся Українка", isbn="978-966-10-0567-8", year=1912, genre="Драма"),
            Book(title="Тигролови", author="Іван Багряний", isbn="978-966-03-1234-5", year=1946, genre="Роман"),
            Book(title="Майстер і Маргарита", author="Михайло Булгаков", isbn="978-5171129821", year=1967, genre="Роман"),
            Book(title="Зачарована Десна", author="Олександр Довженко", isbn="978-966-2217-01-4", year=1926, genre="Автобіографія"),
            
            # Світова класика
            Book(title="1984", author="Джордж Орвелл", isbn="978-0451524935", year=1949, genre="Антиутопія"),
            Book(title="Гордість і упередження", author="Джейн Остін", isbn="978-0141439518", year=1813, genre="Роман"),
            Book(title="Великий Гетсбі", author="Френсіс Скотт Фіцджеральд", isbn="978-0743273565", year=1925, genre="Роман"),
            Book(title="Злочин і кара", author="Федір Достоєвський", isbn="978-0143058144", year=1866, genre="Роман"),
            Book(title="Метаморфози", author="Франц Кафка", isbn="978-0553213690", year=1915, genre="Повість"),
            
            # Фентезі та наукова фантастика
            Book(title="Гаррі Поттер і філософський камінь", author="Дж. К. Роулінг", isbn="978-1781100486", year=1997, genre="Фентезі"),
            Book(title="Володар перснів", author="Дж. Р. Р. Толкін", isbn="978-0007525546", year=1954, genre="Фентезі"),
            Book(title="Дюна", author="Френк Герберт", isbn="978-0441172719", year=1965, genre="Наукова фантастика"),
            Book(title="Маленький принц", author="Антуан де Сент-Екзюпері", isbn="978-5150102094", year=1943, genre="Філософська казка"),
            Book(title="Хобіт", author="Дж. Р. Р. Толкін", isbn="978-0261102217", year=1937, genre="Фентезі"),
            
            # Сучасна література
            Book(title="Харизма", author="Оксана Забужко", isbn="978-966-2355-60-1", year=2013, genre="Роман"),
            Book(title="Серцевина", author="Юрій Винничук", isbn="978-966-7047-99-8", year=2011, genre="Роман"),
            Book(title="Фелікс Австрія", author="Софія Андрухович", isbn="978-966-2355-88-5", year=2014, genre="Роман"),
            Book(title="Полярні сни", author="Євгенія Кузнєцова", isbn="978-617-7654-07-2", year=2018, genre="Поезія"),
            Book(title="Де не палають вогні", author="Лада Лузина", isbn="978-617-7535-69-2", year=2017, genre="Фентезі"),
        ]
        
        for book in books:
            self._books[book.id] = book
    
    def add_book(self, book: Book) -> Book:
        self._books[book.id] = book
        return book
    
    def get_book(self, book_id: str) -> Optional[Book]:
        return self._books.get(book_id)
    
    def get_all_books(self) -> List[Book]:
        return list(self._books.values())
    
    def search_books(self, query: str) -> List[Book]:
        query = query.lower()
        return [
            book for book in self._books.values()
            if query in book.title.lower() or 
               query in book.author.lower() or
               query in book.genre.lower()
        ]
    
    def update_book_status(self, book_id: str, is_available: bool) -> bool:
        book = self.get_book(book_id)
        if book:
            book.is_available = is_available
            return True
        return False
    
    def get_books_by_genre(self, genre: str) -> List[Book]:
        """Додатковий метод для фільтрації за жанром"""
        return [book for book in self._books.values() if book.genre.lower() == genre.lower()]