from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect  # ✅ ใช้ redirect จริง

urlpatterns = [
    path('admin/', admin.site.urls),
    path('search/', include('search.urls')),
    path('', lambda request: redirect('search/')),  # หน้า Home redirect ไป search
]
