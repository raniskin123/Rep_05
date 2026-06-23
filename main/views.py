from django.db.models import Avg, Count, Q
from django.shortcuts import render

from .models import Author, Book, Category, Review


SAMPLE_BOOKS = [
    ("Мастер и Маргарита", "Михаил Булгаков", "Классика", 720, 14, 1967, [5, 5, 4]),
    ("Преступление и наказание", "Фёдор Достоевский", "Классика", 640, 9, 1866, [5, 4]),
    ("Евгений Онегин", "Александр Пушкин", "Поэзия", 430, 18, 1833, [5, 5, 5]),
    ("Война и мир", "Лев Толстой", "Классика", 980, 6, 1869, [5, 4, 4]),
    ("Пикник на обочине", "Аркадий и Борис Стругацкие", "Фантастика", 590, 12, 1972, [5, 5]),
    ("Трудно быть богом", "Аркадий и Борис Стругацкие", "Фантастика", 610, 7, 1964, [5, 4]),
    ("Чистый код", "Роберт Мартин", "Программирование", 1350, 5, 2008, [5, 5, 4]),
    ("Django 5 на практике", "Учебный проект", "Программирование", 890, 10, 2024, [4, 4]),
    ("Грокаем алгоритмы", "Адитья Бхаргава", "Программирование", 980, 8, 2016, [5, 4, 5]),
    ("Атлант расправил плечи", "Айн Рэнд", "Современная проза", 1150, 4, 1957, [4, 3]),
    ("451 градус по Фаренгейту", "Рэй Брэдбери", "Фантастика", 570, 11, 1953, [5, 5, 4]),
    ("1984", "Джордж Оруэлл", "Антиутопия", 620, 15, 1949, [5, 5, 5]),
]


def seed_sample_data():
    """Создаёт демонстрационные данные только если таблица книг пустая."""
    if Book.objects.exists():
        return

    authors = {}
    categories = {}
    for title, author_name, category_name, price, stock, year, ratings in SAMPLE_BOOKS:
        author = authors.get(author_name)
        if author is None:
            author, _ = Author.objects.get_or_create(name=author_name)
            authors[author_name] = author

        category = categories.get(category_name)
        if category is None:
            category, _ = Category.objects.get_or_create(name=category_name)
            categories[category_name] = category

        book = Book.objects.create(
            title=title,
            author=author,
            category=category,
            price=price,
            stock=stock,
            published_year=year,
        )
        Review.objects.bulk_create(
            Review(book=book, rating=rating, text="Демонстрационный отзыв")
            for rating in ratings
        )


def index(request):
    seed_sample_data()

    query = request.GET.get("q", "").strip()
    category_id = request.GET.get("category", "").strip()

    books = (
        Book.objects
        .select_related("author", "category")
        .annotate(
            review_count=Count("reviews"),
            avg_rating=Avg("reviews__rating"),
        )
        .order_by("title")
    )

    if query:
        books = books.filter(
            Q(title__icontains=query) |
            Q(author__name__icontains=query)
        )

    if category_id.isdigit():
        books = books.filter(category_id=int(category_id))

    context = {
        "books": books,
        "categories": Category.objects.order_by("name"),
        "selected_category": category_id,
        "query": query,
    }
    return render(request, "index.html", context)
