from django.shortcuts import render,redirect,get_object_or_404
from .models import Author,Book,Member,Borrow
from .forms import AuthorForm,BookForm,MemberForm,BorrowForm
from django.contrib import messages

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
    return render(request,'library/author_details.html',{'au':author})

def book_details(request,id):
    book=Book.objects.get(pk=id)
    return render(request,'library/book_details.html',{'bk':book})

def member_details(request,id):
    member=Member.objects.get(pk=id)
    return render(request,'library/member_details.html',{'mrb':member})

def borrow_details(request,id):
    borrow=Borrow.objects.get(pk=id)
    return render(request,'library/borrow_details.html',{'bor':borrow})

def author_delete(request,id):
    Author.objects.get(pk=id).delete()
    return redirect('authors_list')

def book_delete(request,id):
    Book.objects.get(pk=id).delete()
    return redirect('books_list')

def member_delete(request,id):
    Member.objects.get(pk=id).delete()
    return redirect('members_list')

def borrow_delete(request,id):
    Borrow.objects.get(pk=id).delete()
    return redirect('borrows_list')

def author_create(request):
    if request.method == 'POST':
        form = AuthorForm(request.POST)
        if form.is_valid():
            n=request.POST['a_name']
            f=request.POST['a_family']
            Author.objects.create(a_name=n,a_family=f)
            messages.add_message(request,messages.SUCCESS,"author created successfully")
            return redirect('authors_list')
    elif request.method =='GET':
        form = AuthorForm()
        return render(request,'library/author_create.html',{'f':form})
    
def book_create(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            messages.add_message(request,messages.SUCCESS,"book created successfully")
            return redirect('books_list')
    elif request.method =='GET':
        form = BookForm()
        return render(request,'library/book_create.html',{'f':form})
    
def member_create(request):
    if request.method == 'POST':
        form = MemberForm(request.POST)
        if form.is_valid():
            n=request.POST['m_name']
            f=request.POST['m_family']
            ph=request.POST['phone_number']
            Member.objects.create(m_name=n,m_family=f,phone_number=ph)
            messages.add_message(request,messages.SUCCESS,"member created successfully")
            return redirect('members_list')
    elif request.method =='GET':
        form = MemberForm()
        return render(request,'library/member_create.html',{'f':form})
    
def borrow_create(request):
    if request.method == 'POST':
        form = BorrowForm(request.POST)
        if form.is_valid():
            form.save()
            messages.add_message(request,messages.SUCCESS,"borrow created successfully")
            return redirect('borrows_list')
    elif request.method =='GET':
        form = BorrowForm()
        return render(request,'library/borrow_create.html',{'f':form})
    
    
def author_update(request,id):
    author=get_object_or_404(Author,pk=id)
    if request.method == 'POST':
        form = AuthorForm(request.POST,instance=author)
        if form.is_valid():
            form.save()
            return redirect('authors_list')
        
    else:
        form = AuthorForm(instance=author)
        return render(request,'library/author_create.html',{'f':form})
    
def book_update(request,id):
    book=get_object_or_404(Book,pk=id)
    if request.method == 'POST':
        form = BookForm(request.POST,instance=book)
        if form.is_valid():
            form.save()
            return redirect('books_list')
        
    else:
        form = BookForm(instance=book)
        return render(request,'library/book_create.html',{'f':form})
    
def member_update(request,id):
    member=get_object_or_404(Member,pk=id)
    if request.method == 'POST':
        form = MemberForm(request.POST,instance=member)
        if form.is_valid():
            form.save()
            return redirect('members_list')
        
    else:
        form = MemberForm(instance=member)
        return render(request,'library/member_create.html',{'f':form})
    
def borrow_update(request,id):
    borrow=get_object_or_404(Borrow,pk=id)
    if request.method == 'POST':
        form = BorrowForm(request.POST,instance=borrow)
        if form.is_valid():
            form.save()
            return redirect('borrows_list')
        
    else:
        form = BorrowForm(instance=borrow)
        return render(request,'library/borrow_create.html',{'f':form})