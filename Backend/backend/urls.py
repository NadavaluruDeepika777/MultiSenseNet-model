from django.contrib import admin
from django.urls import path, include
from mainapp import views   # 👈 Import directly (Do NOT use Backend.mainapp)

urlpatterns = [
    path('admin/', admin.site.urls),

    # Home + Upload
    path('', views.home, name='home'),
    path('upload/', views.upload_file, name='upload'),

    # Auth Routes
    path('login/', views.login_user, name='login'),
    path('register/', views.register_user, name='register'),
    path('logout/', views.logout_user, name='logout'),
]
