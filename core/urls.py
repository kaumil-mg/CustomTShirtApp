from django.contrib import admin
from django.urls import path, include
from store.views import home_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('editor/', include('editor.urls')),
    path('', home_view, name='home'),
    path('store/', include('store.urls')),
    path('', include('users.urls')),
]
