from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # System Admin
    path('admin/', admin.site.urls),
    
    # Authentication System (Handles login, logout, password resets)
    path('accounts/', include('django.contrib.auth.urls')),
    
    # Vicodic Shop App
    path('', include('shop.urls')),
]

# Media and Static Asset Management (Development Only)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)