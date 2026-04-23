from django.urls import path
from . import views

urlpatterns = [
    path('', views.chat_list, name='chat_list'),
    path('<int:room_id>/', views.chat_room, name='chat_room'),
    path('start/<int:user_id>/', views.start_chat, name='start_chat'),
    path('unread-count/', views.get_unread_count, name='unread_count'),
    path('api/send/<int:room_id>/', views.send_message_api, name='send_message_api'),
]