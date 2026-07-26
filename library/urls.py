from django.urls import path
from . import views

urlpatterns = [
    path('authors/',views.authors_list,name='authors_list'),
    path('books/',views.books_list,name='books_list'),
    path('members/',views.members_list,name='members_list'),
    path('borrows/',views.borrows_list,name='borrows_list'),
    path('author_details/<int:id>',views.author_details,name='author_details'),
    path('book_details/<int:id>',views.book_details,name='book_details'),
    path('member_details/<int:id>',views.member_details,name='member_details'),
    path('borrow_details/<int:id>',views.borrow_details,name='borrow_details'),
]
