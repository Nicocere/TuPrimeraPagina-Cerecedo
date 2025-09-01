# En views.py agregar:
from django.contrib.auth.decorators import login_required
from django.views.generic import ListView, DetailView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin

class PostListView(ListView):
    model = Post
    template_name = 'pages/list.html'
    context_object_name = 'posts'
    paginate_by = 10

class PostDetailView(DetailView):
    model = Post
    template_name = 'pages/detail.html'
    context_object_name = 'post'

class PostUpdateView(LoginRequiredMixin, UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'pages/edit.html'

class PostDeleteView(LoginRequiredMixin, DeleteView):
    model = Post
    template_name = 'pages/delete.html'
    success_url = reverse_lazy('pages:list')

# En urls.py agregar:
urlpatterns = [
    path('pages/', PostListView.as_view(), name='post-list'),
    path('pages/<int:pk>/', PostDetailView.as_view(), name='post-detail'),
    path('pages/<int:pk>/edit/', PostUpdateView.as_view(), name='post-edit'),
    path('pages/<int:pk>/delete/', PostDeleteView.as_view(), name='post-delete'),
]
