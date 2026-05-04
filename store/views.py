from django.shortcuts import render, get_object_or_404
from .models import Book
# Create your views here.

def home(request):
    return render(request, 'home.html')


def books(request):
    book_list = Book.objects.all()
    return render(request, 'books.html', {'books': book_list})

def buy(request, id):
    book = get_object_or_404(Book, id=id)
    return render(request, 'buy.html', {'book': book})

def contact(request):
    return render(request, 'contact.html')