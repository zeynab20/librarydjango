from django.shortcuts import render
from .models import Author,Book,Member,Borrow

def authors_list(request):
    authors= Author.objects.all()
    return render(request,'library/authors_list.html',{'aus':authors})

def books_list(request):
    books=Book.objects.all()
    return render(request,'library/books_list.html',{'bks':books})

def members_list(request):
    members=Member.objects.all()
    return render(request,'library/members_list.html',{'mrbs':members})

def borrows_list(request):
    brrows=Borrow.objects.all()
    return render(request,'library/borrows_list.html',{'bors':brrows})

def author_details(request,id):
    author= Author.objects.get(pk=id)
    return render(request,'library/author_details.html',{'author':author})

def book_details(request,id):
    book=Book.objects.get(pk=id)
    return render(request,'library/book_details.html',{'bk':book})

def member_details(request,id):
    member=Member.objects.get(pk=id)
    return render(request,'library/member_details.html',{'mrb':member})

def borrow_details(request,id):
    borrow=Borrow.objects.get(pk=id)
    return render(request,'library/borrow_details.html',{'bor':borrow})