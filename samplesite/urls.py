from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('', include('bboard.urls', namespace='bboard')),

    path('admin/', admin.site.urls),
]