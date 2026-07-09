from django.shortcuts import render, redirect, get_object_or_404
from .models import Book
from .forms import BookForm


def dashboard(request):
    books = Book.objects.all()

    context = {
        "books": books,
        "total_books": books.count()
    }

    return render(request, "library/dashboard.html", context)


def add_book(request):

    if request.method == "POST":
        form = BookForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("dashboard")

    else:
        form = BookForm()

    return render(request, "library/add_book.html", {"form": form})


def edit_book(request, id):

    book = get_object_or_404(Book, id=id)

    if request.method == "POST":
        form = BookForm(request.POST, instance=book)

        if form.is_valid():
            form.save()
            return redirect("dashboard")

    else:
        form = BookForm(instance=book)

    return render(request, "library/add_book.html", {"form": form})


def delete_book(request, id):

    book = get_object_or_404(Book, id=id)
    book.delete()

    return redirect("dashboard")