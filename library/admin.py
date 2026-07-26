from django.contrib import admin
from .models import Author,Book,Member,Borrow

admin.site.register([Author,Book,Member,Borrow])