from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib import messages
from django.http import HttpResponse
from django.contrib.auth.models import User
from blog.models import Post, Categoria

def inicio(request):
    # Obtener estadísticas para la página de inicio
    recent_posts = Post.objects.filter(activo=True).order_by('-fecha_creacion')[:6]
    total_posts = Post.objects.filter(activo=True).count()
    total_users = User.objects.count()
    total_categories = Categoria.objects.count()
    
    context = {
        'recent_posts': recent_posts,
        'total_posts': total_posts,
        'total_users': total_users,
        'total_categories': total_categories,
    }
    return render(request, 'home.html', context)

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'¡Bienvenido {username}!')
                return redirect('home')  # Cambiado de 'inicio' a 'home'
            else:
                messages.error(request, 'Usuario o contraseña incorrectos.')
    else:
        form = AuthenticationForm()
    return render(request, 'login/login.html', {'form': form})

def logout_view(request):
    logout(request)
    messages.success(request, '¡Has cerrado sesión correctamente!')
    return redirect('home')  # Cambiado de 'inicio' a 'home'

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'¡Cuenta creada para {username}!')
            login(request, user)
            return redirect('home')  # Cambiado de 'inicio' a 'home'
    else:
        form = UserCreationForm()
    return render(request, 'login/register.html', {'form': form})