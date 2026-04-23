from django.urls import path
from . import api_views

urlpatterns = [
    path('users/', api_views.UserListAPIView.as_view(), name='api-users'),
    path('users/<int:pk>/', api_views.UserDetailAPIView.as_view(), name='api-user-detail'),
    path('profile/<str:username>/', api_views.UserProfileAPIView.as_view(), name='api-user-profile'),
    path('follow/<int:user_id>/', api_views.FollowAPIView.as_view(), name='api-follow'),
    path('unfollow/<int:user_id>/', api_views.UnfollowAPIView.as_view(), name='api-unfollow'),
]