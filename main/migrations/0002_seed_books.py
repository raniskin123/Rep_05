from django.db import migrations


SAMPLE_BOOKS = [
    ("Мастер и Маргарита", "Михаил Булгаков", "Классика", "720.00", 14, 1967, [5, 5, 4]),
    ("Преступление и наказание", "Фёдор Достоевский", "Классика", "640.00", 9, 1866, [5, 4]),
    ("Евгений Онегин", "Александр Пушкин", "Поэзия", "430.00", 18, 1833, [5, 5, 5]),
    ("Война и мир", "Лев Толстой", "Классика", "980.00", 6, 1869, [5, 4, 4]),
    ("Пикник на обочине", "Аркадий и Борис Стругацкие", "Фантастика", "590.00", 12, 1972, [5, 5]),
    ("Трудно быть богом", "Аркадий и Борис Стругацкие", "Фантастика", "610.00", 7, 1964, [5, 4]),
    ("Чистый код", "Роберт Мартин", "Программирование", "1350.00", 5, 2008, [5, 5, 4]),
    ("Django 5 на практике", "Учебный проект", "Программирование", "890.00", 10, 2024, [4, 4]),
    ("Грокаем алгоритмы", "Адитья Бхаргава", "Программирование", "980.00", 8, 2016, [5, 4, 5]),
    ("Атлант расправил плечи", "Айн Рэнд", "Современная проза", "1150.00", 4, 1957, [4, 3]),
    ("451 градус по Фаренгейту", "Рэй Брэдбери", "Фантастика", "570.00", 11, 1953, [5, 5, 4]),
    ("1984", "Джордж Оруэлл", "Антиутопия", "620.00", 15, 1949, [5, 5, 5]),
]


def seed_books(apps, schema_editor):
    Author = apps.get_model("main", "Author")
    Category = apps.get_model("main", "Category")
    Book = apps.get_model("main", "Book")
    Review = apps.get_model("main", "Review")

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
            [Review(book=book, rating=rating, text="Демонстрационный отзыв") for rating in ratings]
        )


def unseed_books(apps, schema_editor):
    Book = apps.get_model("main", "Book")
    Author = apps.get_model("main", "Author")
    Category = apps.get_model("main", "Category")
    Review = apps.get_model("main", "Review")
    Review.objects.all().delete()
    Book.objects.all().delete()
    Author.objects.all().delete()
    Category.objects.all().delete()


class Migration(migrations.Migration):
    dependencies = [
        ("main", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_books, unseed_books),
    ]
