from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib import messages
from django.urls import reverse_lazy
from django.db.models import Q
from .forms import AutorForm, CategoriaForm, PostForm, BusquedaPostForm
from .models import Post, Autor, Categoria

def inicio(request):
    # Mostrar últimos 5 posts en la página de inicio
    posts_recientes = Post.objects.filter(activo=True)[:5]
    return render(request, 'home.html', {'posts_recientes': posts_recientes})

# ===================
# CRUD DE POSTS (CBVs)
# ===================

class PostListView(ListView):
    model = Post
    template_name = 'pages/list.html'
    context_object_name = 'posts'
    paginate_by = 10
    
    def get_queryset(self):
        return Post.objects.filter(activo=True)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_posts'] = self.get_queryset().count()
        return context

class PostDetailView(DetailView):
    model = Post
    template_name = 'pages/detail.html'
    context_object_name = 'post'
    
    def get_queryset(self):
        return Post.objects.filter(activo=True)

class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = 'pages/create.html'
    
    def form_valid(self, form):
        messages.success(self.request, '¡Post creado exitosamente!')
        return super().form_valid(form)

class PostUpdateView(LoginRequiredMixin, UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'pages/edit.html'
    
    def form_valid(self, form):
        messages.success(self.request, '¡Post actualizado exitosamente!')
        return super().form_valid(form)

class PostDeleteView(LoginRequiredMixin, DeleteView):
    model = Post
    template_name = 'pages/delete.html'
    success_url = reverse_lazy('pages:list')
    
    def delete(self, request, *args, **kwargs):
        messages.success(request, '¡Post eliminado exitosamente!')
        return super().delete(request, *args, **kwargs)

# ===================
# FUNCIONES AUXILIARES
# ===================

@login_required
def crear_autor(request):
    form = AutorForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, '¡Autor creado exitosamente!')
        return redirect('home')  # Cambiado de 'inicio' a 'home'
    return render(request, 'blog/formulario.html', {'form': form, 'titulo': 'Crear Autor'})

@login_required
def crear_categoria(request):
    form = CategoriaForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, '¡Categoría creada exitosamente!')
        return redirect('home')  # Cambiado de 'inicio' a 'home'
    return render(request, 'blog/formulario.html', {'form': form, 'titulo': 'Crear Categoría'})

def buscar_post(request):
    resultados = []
    query = None
    if request.method == 'GET':
        form = BusquedaPostForm(request.GET)
        if form.is_valid():
            query = form.cleaned_data['titulo']
            resultados = Post.objects.filter(
                Q(titulo__icontains=query) | Q(subtitulo__icontains=query),
                activo=True
            )
    else:
        form = BusquedaPostForm()
    
    context = {
        'form': form, 
        'resultados': resultados,
        'query': query,
        'total_resultados': len(resultados)
    }
    return render(request, 'blog/buscar.html', context)
