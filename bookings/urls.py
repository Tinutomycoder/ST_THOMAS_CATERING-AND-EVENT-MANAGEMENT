# bookings/urls.py (Updated)

from django.urls import path
from django.contrib.auth.views import LogoutView
from . import views

urlpatterns = [
    # Existing patterns
    path('', views.home, name='home'),
    path('dashboard/', views.user_home, name='user_home'),
    path('menu/', views.menu_list, name='menu'),
    path('booking/', views.booking_view, name='booking'),

    # NEW: Add patterns for Login and Registration
    path('login/', views.login_view, name='login'),
    path('logout/', LogoutView.as_view(next_page='home'), name='logout'),
    path('registration/', views.registration_view, name='registration'),
    
    # Profile page
    path('profile/', views.profile_view, name='profile'),
]