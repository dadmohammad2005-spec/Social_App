from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from .models import ChatRoom, Message
from accounts.models import CustomUser
from django.db.models import Q
from django.http import JsonResponse, HttpResponse

@login_required
def chat_list(request):
    # Get all chat rooms for the current user
    chat_rooms = request.user.chat_rooms.all().order_by('-updated_at')
    
    # Get all users except current user for starting new chats
    users = CustomUser.objects.exclude(id=request.user.id)
    
    return render(request, 'chat/chat_list.html', {
        'chat_rooms': chat_rooms,
        'users': users
    })

@login_required
def chat_room(request, room_id):
    chat_room = get_object_or_404(ChatRoom, id=room_id)
    
    # Check if user is a participant
    if request.user not in chat_room.participants.all():
        messages.error(request, 'You are not authorized to view this chat.')
        return redirect('chat_list')
    
    # Mark messages as read
    unread_messages = chat_room.messages.filter(is_read=False).exclude(sender=request.user)
    for message in unread_messages:
        message.is_read = True
        message.save()
    
    messages_list = chat_room.messages.all()
    
    # Get the other participant
    other_participant = chat_room.participants.exclude(id=request.user.id).first()
    
    return render(request, 'chat/chat_room.html', {
        'chat_room': chat_room,
        'messages': messages_list,
        'other_participant': other_participant,
        'room_id': room_id
    })

@login_required
def start_chat(request, user_id):
    other_user = get_object_or_404(CustomUser, id=user_id)
    
    # Check if chat room already exists
    existing_room = ChatRoom.objects.filter(
        participants=request.user
    ).filter(
        participants=other_user
    ).first()
    
    if existing_room:
        return redirect('chat_room', room_id=existing_room.id)
    
    # Create new chat room
    chat_room = ChatRoom.objects.create()
    chat_room.participants.add(request.user, other_user)
    chat_room.save()
    
    return redirect('chat_room', room_id=chat_room.id)

@login_required
def get_unread_count(request):
    unread_count = Message.objects.filter(
        room__participants=request.user,
        is_read=False
    ).exclude(
        sender=request.user
    ).count()
    
    return JsonResponse({'unread_count': unread_count})

@login_required
def send_message_api(request, room_id):
    if request.method == 'POST':
        import json
        data = json.loads(request.body)
        content = data.get('content')
        
        if content:
            room = get_object_or_404(ChatRoom, id=room_id)
            if request.user in room.participants.all():
                message = Message.objects.create(
                    room=room,
                    sender=request.user,
                    content=content
                )
                return JsonResponse({
                    'success': True,
                    'message_id': message.id,
                    'timestamp': message.timestamp.isoformat()
                })
    
    return JsonResponse({'success': False}, status=400)




# from django.shortcuts import render, get_object_or_404, redirect
# from django.contrib.auth.decorators import login_required
# from django.contrib import messages
from django.http import JsonResponse, HttpResponse
from .models import ChatRoom, Message
# from accounts.models import CustomUser

@login_required
def chat_list(request):
    # Temporary solution - direct HTML return
    return HttpResponse('''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Chat - SocialApp</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                margin: 0;
                padding: 0;
                min-height: 100vh;
            }
            .container {
                max-width: 800px;
                margin: 50px auto;
                background: white;
                border-radius: 20px;
                padding: 30px;
                box-shadow: 0 20px 40px rgba(0,0,0,0.1);
                text-align: center;
            }
            h1 { color: #333; }
            p { color: #666; margin: 20px 0; }
            .btn {
                display: inline-block;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 10px 20px;
                border-radius: 10px;
                text-decoration: none;
                margin: 10px;
            }
            .btn:hover { opacity: 0.9; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>💬 Chat Feature</h1>
            <p>Chat feature is being set up. Please check back later.</p>
            <a href="/" class="btn">🏠 Back to Home</a>
            <a href="/posts/" class="btn">📝 View Posts</a>
        </div>
    </body>
    </html>
    ''')

@login_required
def chat_room(request, room_id):
    return HttpResponse('<h1>Chat Room</h1><a href="/chat/">Back</a>')

@login_required
def start_chat(request, user_id):
    return redirect('chat_list')

@login_required
def get_unread_count(request):
    return JsonResponse({'unread_count': 0})