from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import PasswordChangeView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.urls import reverse_lazy
from .forms import PerfilForm, UserUpdateForm
from .models import Perfil

@login_required
def perfil_view(request):
    """Vista para mostrar el perfil del usuario"""
    perfil, created = Perfil.objects.get_or_create(user=request.user)
    return render(request, 'accounts/perfil.html', {'perfil': perfil})

@login_required
def editar_perfil(request):
    """Vista para editar el perfil del usuario"""
    perfil, created = Perfil.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        user_form = UserUpdateForm(request.POST, instance=request.user)
        perfil_form = PerfilForm(request.POST, request.FILES, instance=perfil)
        
        if user_form.is_valid() and perfil_form.is_valid():
            user_form.save()
            perfil_form.save()
            messages.success(request, '¡Tu perfil ha sido actualizado!')
            return redirect('accounts:perfil')
    else:
        user_form = UserUpdateForm(instance=request.user)
        perfil_form = PerfilForm(instance=perfil)
    
    context = {
        'user_form': user_form,
        'perfil_form': perfil_form
    }
    return render(request, 'accounts/editar_perfil.html', context)

class CambiarPasswordView(LoginRequiredMixin, PasswordChangeView):
    template_name = 'accounts/cambiar_password.html'
    success_url = reverse_lazy('accounts:perfil')
    
    def form_valid(self, form):
        messages.success(self.request, '¡Tu contraseña ha sido cambiada exitosamente!')
        return super().form_valid(form)