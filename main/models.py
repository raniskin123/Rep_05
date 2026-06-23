from django.db import models


class Author(models.Model):
    name = models.CharField(max_length=120, unique=True, db_index=True, verbose_name="Автор")

    class Meta:
        ordering = ["name"]
        verbose_name = "Автор"
        verbose_name_plural = "Авторы"

    def __str__(self):
        return self.name


class Category(models.Model):
    name = models.CharField(max_length=80, unique=True, db_index=True, verbose_name="Категория")

    class Meta:
        ordering = ["name"]
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

    def __str__(self):
        return self.name


class Book(models.Model):
    title = models.CharField(max_length=180, verbose_name="Название")
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name="books", verbose_name="Автор")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="books", verbose_name="Категория")
    price = models.DecimalField(max_digits=8, decimal_places=2, verbose_name="Цена")
    stock = models.PositiveIntegerField(default=0, verbose_name="Остаток")
    published_year = models.PositiveSmallIntegerField(verbose_name="Год издания")

    class Meta:
        ordering = ["title"]
        indexes = [
            models.Index(fields=["title"], name="book_title_idx"),
            models.Index(fields=["category", "title"], name="book_category_title_idx"),
            models.Index(fields=["author", "title"], name="book_author_title_idx"),
        ]
        verbose_name = "Книга"
        verbose_name_plural = "Книги"

    def __str__(self):
        return self.title


class Review(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="reviews", verbose_name="Книга")
    rating = models.PositiveSmallIntegerField(verbose_name="Оценка")
    text = models.TextField(blank=True, verbose_name="Текст отзыва")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["book", "rating"], name="review_book_rating_idx"),
        ]
        verbose_name = "Отзыв"
        verbose_name_plural = "Отзывы"

    def __str__(self):
        return f"{self.book.title}: {self.rating}"
