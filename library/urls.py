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
    
    path('author_delete/<int:id>',views.author_delete,name='author_delete'),
    path('book_delete/<int:id>',views.book_delete,name='book_delete'),
    path('member_delete/<int:id>',views.member_delete,name='member_delete'),
    path('borrow_delete/<int:id>',views.borrow_delete,name='borrow_delete'),
    
    path('author_create/',views.author_create,name='author_create'),
    path('book_create/',views.book_create,name='book_create'),
    path('member_create/',views.member_create,name='member_create'),
    path('borrow_create/',views.borrow_create,name='borrow_create'),
    
    path('author_update/<int:id>',views.author_update,name='author_update'),
    path('book_update/<int:id>',views.book_update,name='book_update'),
    path('member_update/<int:id>',views.member_update,name='member_update'),
    path('borrow_update/<int:id>',views.borrow_update,name='borrow_update'),
         
]
