from django.urls import path
from . import views
urlpatterns = [
    path('categories/', views.category_list, name='category-list'),
    path('books/<int:id>/', views.book_detail, name='book_detail'),
    path('books/', views.book_list, name='book_list'),
]
