from django.contrib import admin
from django.urls import path, include
from django.conf.urls.i18n import i18n_patterns
from principal.views import inicio, acerca

urlpatterns = [
    path('admin/', admin.site.urls),
    path('i18n/', include('django.conf.urls.i18n')),
]

urlpatterns += i18n_patterns(
    path('', inicio, name='inicio'),
    path('acerca/', acerca, name='acerca'),
)