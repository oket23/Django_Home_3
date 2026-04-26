from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('writers/', views.writers_list, name='writers_list'),
    path('books/', views.top_books_list, name='top_books_list'),

    path('books/<int:rank>/', views.top_book_detail, name='top_book_detail'),

    path('writers/<str:name>/', views.writer_detail, name='writer_detail'),

    path('writers/<str:name>/<str:book_slug>/', views.book_by_writer, name='book_by_writer'),
]