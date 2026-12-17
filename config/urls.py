from django.contrib import admin
from django.urls import include, path
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('users/', include('users.urls')), # <-- МАРШРУТЫ USERS
    path('', include('homepage.urls')),
    path('equipment/', include('equipment.urls')),
    path('laboratories/', include('laboratories.urls')),
    path('employees/', include('employees.urls')),
    path('issues/', include('issues.urls')),
]

if settings.DEBUG:
    import debug_toolbar
    urlpatterns = [
        path('__debug__/', include(debug_toolbar.urls)),
    ] + urlpatterns

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

handler404 = 'homepage.views.page_not_found'
