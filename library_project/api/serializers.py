from rest_framework import serializers
from .models import Category, Book


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["name"]


class BookSerializer(serializers.ModelSerializer):
    book_category = CategorySerializer(
        source='category', read_only=True)
    category = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all())

    class Meta:
        model = Book
        fields = [
            "id",
            "title",
            "author",
            "published_date",
            "isbn",
            "book_category",
            "category",
        ]
        # extra_kwargs = {"title":{"min_length":3}}

    def validate_isbn(self, value):
        if len(value) < 5:
            raise serializers.ValidationError("ISBN not valid!")
        return value


class CreateBookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = [
            "title",
            "author",
            "published_date",
            "isbn",
            "category",
        ]
