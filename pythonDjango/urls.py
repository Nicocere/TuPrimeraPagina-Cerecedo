
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.shortcuts import render
from login.views import inicio

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', inicio, name='home'),  # Homepage principal
    path('about/', lambda request: render(request, 'about.html'), name='about'),
    path('login/', include(('login.urls', 'login'), namespace='login')),
    path('accounts/', include(('accounts.urls', 'accounts'), namespace='accounts')),
    path('messenger/', include(('messenger.urls', 'messenger'), namespace='messenger')),
    path('pages/', include(('blog.urls', 'pages'), namespace='pages')),
    path('blog/', include('blog.urls')),  # Mantener para compatibilidad
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)