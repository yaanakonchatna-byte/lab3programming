from repositories.book_repository import InMemoryBookRepository
from services.library_service import LibraryService
from datetime import datetime

def display_books(books, title="Книги:"):
    print(f"\n{title}")
    print("-" * 80)
    if not books:
        print("Книг не знайдено")
        return
    
    for i, book in enumerate(books, 1):
        status = "🟢 Доступна" if book.is_available else "🔴 Позичена"
        print(f"{i}. {book.title[:50]:50} | {book.author[:25]:25} | {book.year} | {book.genre[:20]:20} | {status}")
    print("-" * 80)

def display_members(members, title="Читачі:"):
    print(f"\n{title}")
    print("-" * 80)
    for i, member in enumerate(members, 1):
        print(f"{i}. {member.name:30} | {member.email:25} | Позичено: {len(member.borrowed_book_ids)} книг")
    print("-" * 80)

def main():
    # Створення залежностей
    book_repository = InMemoryBookRepository()
    
    # Ініціалізація сервісу з Dependency Injection
    library_service = LibraryService(book_repository)
    
    print("=" * 80)
    print("📚 СИСТЕМА УПРАВЛІННЯ БІБЛІОТЕКОЮ")
    print("=" * 80)
    
    # Показати всі книги
    all_books = book_repository.get_all_books()
    display_books(all_books, "📖 ВСІ КНИГИ В БІБЛІОТЕЦІ (20 книг):")
    
    # Показати всіх читачів
    all_members = library_service.get_all_members()
    display_members(all_members, "👥 ЗАРЕЄСТРОВАНІ ЧИТАЧІ:")
    
    # Демонстрація позичання книги
    print("\n🔹 ДЕМОНСТРАЦІЯ РОБОТИ СИСТЕМИ")
    print("-" * 80)
    
    if all_members and all_books:
        member = all_members[0]  # Іван Петренко
        book = all_books[0]      # Кобзар
        
        print(f"\n1. Позичання книги:")
        print(f"   Читач: {member.name}")
        print(f"   Книга: {book.title}")
        
        success, message = library_service.borrow_book(member.id, book.id)
        print(f"   Результат: {message}")
    
    # Демонстрація пошуку
    print(f"\n2. Пошук книг за запитом 'українка':")
    search_results = library_service.search_books("українка")
    for i, book in enumerate(search_results, 1):
        print(f"   {i}. {book.title} - {book.author}")
    
    # Демонстрація повернення книги
    print(f"\n3. Повернення книги:")
    if success:  # Якщо позичання було успішним
        success_return, message_return = library_service.return_book(member.id, book.id)
        print(f"   Результат: {message_return}")
    
    # Демонстрація реєстрації нового читача
    print(f"\n4. Реєстрація нового читача:")
    new_member, reg_message = library_service.register_member(
        name="Сергій Шевченко",
        email="sergiy@example.com",
        phone="+380991234567"
    )
    print(f"   {reg_message}")
    
    # Демонстрація додавання нової книги
    print(f"\n5. Додавання нової книги:")
    new_book = library_service.add_new_book(
        title="Інтернат",
        author="Сергій Жадан",
        isbn="978-966-2355-89-2",
        year=2017,
        genre="Роман"
    )
    print(f"   Додано: {new_book.title} - {new_book.author} ({new_book.year})")
    
    # Статистика за жанрами
    print(f"\n6. Статистика бібліотеки за жанрами:")
    popular_genres = library_service.get_popular_genres()
    for genre, count in list(popular_genres.items())[:5]:
        print(f"   {genre}: {count} книг")
    
    # Пошук за жанром
    print(f"\n7. Книги жанру 'Фентезі':")
    fantasy_books = [b for b in all_books if b.genre.lower() == 'фентезі']
    for i, book in enumerate(fantasy_books, 1):
        print(f"   {i}. {book.title} - {book.author}")
    
    print("\n" + "=" * 80)
    print("🎯 ПРОЄКТ ВИКОНАНО З ВИКОРИСТАННЯМ:")
    print("   ✅ Dependency Injection")
    print("   ✅ SOLID принципи")
    print("   ✅ Інтерфейси та абстракції")
    print("   ✅ Поділ відповідальностей")
    print("   ✅ Українська мова інтерфейсу")
    print("=" * 80)
    
    # Фінальний стан
    print("\n📊 ФІНАЛЬНИЙ СТАН БІБЛІОТЕКИ:")
    print(f"   • Загальна кількість книг: {len(book_repository.get_all_books())}")
    print(f"   • Зареєстрованих читачів: {len(library_service.get_all_members())}")
    print(f"   • Унікальних жанрів: {len(popular_genres)}")
    
    current_time = datetime.now().strftime("%d.%m.%Y %H:%M:%S")
    print(f"\n🕒 Час завершення: {current_time}")
    print("=" * 80)

if __name__ == "__main__":
    main()