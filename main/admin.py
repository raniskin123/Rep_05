from django.contrib import admin

from .models import Author, Book, Category, Review


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    search_fields = ["name"]


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    search_fields = ["name"]


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ["title", "author", "category", "price", "stock", "published_year"]
    list_filter = ["category", "author"]
    search_fields = ["title", "author__name"]
    list_select_related = ["author", "category"]


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ["book", "rating", "created_at"]
    list_filter = ["rating"]
    search_fields = ["book__title", "text"]
    list_select_related = ["book"]
