from django.urls import path
from . import api_views

urlpatterns = [
    path('', api_views.PostListAPIView.as_view(), name='api-posts'),
    path('<int:pk>/', api_views.PostDetailAPIView.as_view(), name='api-post-detail'),
    path('<int:post_id>/like/', api_views.LikePostAPIView.as_view(), name='api-like-post'),
    path('<int:post_id>/comments/', api_views.CommentListAPIView.as_view(), name='api-comments'),
]