from django import forms
from django.contrib.auth.models import User
from .models import Mensaje


class MensajeForm(forms.ModelForm):
    destinatario = forms.ModelChoiceField(
        queryset=User.objects.all(),
        widget=forms.Select(attrs={
            'class': 'form-control',
            'placeholder': 'Selecciona el destinatario'
        }),
        empty_label="Selecciona un usuario"
    )
    
    asunto = forms.CharField(
        max_length=200,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Escribe el asunto del mensaje'
        })
    )
    
    contenido = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 5,
            'placeholder': 'Escribe tu mensaje aquí...'
        })
    )

    class Meta:
        model = Mensaje
        fields = ['destinatario', 'asunto', 'contenido']

    def __init__(self, *args, **kwargs):
        # Excluir al usuario actual de la lista de destinatarios
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        if user:
            self.fields['destinatario'].queryset = User.objects.exclude(id=user.id)
