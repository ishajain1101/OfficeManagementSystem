"""
URL configuration for crud1 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from office import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path("dash/",views.dashboard,name="dashboard"),
    path("addemp/",views.add_employee,name="add_employee"),
    path("delete/<int:empid>/", views.delete_employee, name="delete_employee"),
    path("update/<int:empid>/", views.update_employee, name="update_employee"),
    path("search/",views.search_employee,name="search_employee"),
    path("",views.user_login, name='login'),
    path("logout/",views.user_logout, name='logout'),
    path('login/', views.user_login, name='login'),
    path('signup/', views.signup, name='signup'),
]
