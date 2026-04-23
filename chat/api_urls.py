from django.urls import path
from . import api_views

urlpatterns = [
    path('rooms/', api_views.ChatRoomListAPIView.as_view(), name='api-chat-rooms'),
    path('rooms/<int:pk>/', api_views.ChatRoomDetailAPIView.as_view(), name='api-chat-room-detail'),
    path('rooms/<int:room_id>/messages/', api_views.MessageListAPIView.as_view(), name='api-messages'),
]