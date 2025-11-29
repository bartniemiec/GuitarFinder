from . import views
from django.urls import path
from django.shortcuts import redirect

def root_redirect(request):
    return redirect('home')

urlpatterns = [
    path('', root_redirect),
    path('home/', views.home, name='home'),
    path('search/', views.search, name='search'),
    path("guitar/<int:pk>/", views.guitar_detail, name="guitar_detail"),
    path('comment/delete/<int:pk>/', views.delete_comment, name='delete_comment'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register_view, name='register'),
    path('dashboard/', views.dashboard, name='dashboard'),
]
