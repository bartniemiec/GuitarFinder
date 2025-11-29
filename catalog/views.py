from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth.decorators import user_passes_test
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login
from django.contrib.auth import logout
from django.contrib.auth.models import User
from django.http import HttpResponse
from django.contrib import messages
from django.template import loader
from .forms import CommentForm
from .models import Guitar, Comment

def home(request):
  print("Czy user zalogowany:", request.user.is_authenticated)
  template = loader.get_template('home.html')
  return HttpResponse(template.render())

def search(request):
    name_query = request.GET.get("name", "")
    type_query = request.GET.get("type", "")
    genre_query = request.GET.get("genre", "")

    allguitars = Guitar.objects.all()

    if name_query:
        allguitars = allguitars.filter(name__icontains=name_query)
    if type_query:
        allguitars = allguitars.filter(type__icontains=type_query)
    if genre_query:
        allguitars = allguitars.filter(genre__icontains=genre_query)

    template = loader.get_template('search.html')

    context = {
        "allguitars": allguitars,
        "name_query": name_query,
        "type_query": type_query,
        "genre_query": genre_query,
    }

    return HttpResponse(template.render(context, request))

def guitar_detail(request, pk):
    guitar = get_object_or_404(Guitar, pk=pk)

    # Obsługa dodawania komentarza
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.guitar = guitar
            comment.user = request.user
            comment.save()
            return redirect('guitar_detail', pk=guitar.id)
    else:
        form = CommentForm()

    context = {
        'guitar': guitar,
        'form': form,
    }

    template = loader.get_template('guitardetail.html')
    return HttpResponse(template.render(context, request))

@user_passes_test(lambda u: u.is_superuser)
def delete_comment(request, pk):
    comment = Comment.objects.get(pk=pk)
    guitar_id = comment.guitar.id
    comment.delete()
    return redirect('guitar_detail', pk=guitar_id)

def login_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)  # loguje użytkownika

            if user.is_superuser:
                return redirect('/admin/')

            return redirect('search')  # strona po zalogowaniu
        else:
            messages.error(request, "Nieprawidłowe dane logowania")
    return render(request, 'login.html')

def register_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        password2 = request.POST['password2']
        if password == password2:
            user = User.objects.create_user(username=username, password=password)
            return redirect('login')
    return render(request, 'register.html')

from django.contrib.auth.decorators import login_required


@login_required
def dashboard(request):
    return render(request, 'dashboard.html')


def logout_view(request):
    logout(request)
    return redirect('search')
