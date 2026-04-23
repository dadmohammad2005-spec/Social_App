from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),


    path('profile/edit/', views.edit_profile, name='edit_profile'),  # MOVED HERE
    path('profile/<str:username>/', views.profile, name='profile'),  # MOVED AFTER
    # path('profile/<str:username>/', views.profile, name='profile'),
    # path('profile/edit/', views.edit_profile, name='edit_profile'),  # Ye line pehle aani chahiye
    path('follow/<int:user_id>/', views.follow_user, name='follow'),
    path('unfollow/<int:user_id>/', views.unfollow_user, name='unfollow'),
]


