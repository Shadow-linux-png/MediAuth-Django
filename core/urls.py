from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from users.views import login_redirect

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('users.urls')),
    path('login-redirect/', login_redirect, name='login-redirect'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)