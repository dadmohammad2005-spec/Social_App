from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from .forms import UserRegistrationForm
from .models import CustomUser
from django.conf import settings  # Add this
# Rest of the code remains same



def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('home')
        else:
            messages.error(request, 'Registration failed. Please correct the errors.')
    else:
        form = UserRegistrationForm()
    return render(request, 'accounts/register.html', {'form': form})

def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {username}!')
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'accounts/login.html')

def user_logout(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('login')

@login_required
def home(request):
    users = CustomUser.objects.exclude(id=request.user.id)[:5]
    return render(request, 'accounts/home.html', {'users': users})

@login_required
def profile(request, username):
    profile_user = get_object_or_404(CustomUser, username=username)
    is_following = request.user.is_following(profile_user) if request.user != profile_user else False
    
    context = {
        'profile_user': profile_user,
        'is_following': is_following,
    }
    return render(request, 'accounts/profile.html', context)

@login_required
def follow_user(request, user_id):
    user_to_follow = get_object_or_404(CustomUser, id=user_id)
    if request.user != user_to_follow:
        request.user.follow(user_to_follow)
        return JsonResponse({'status': 'success', 'message': f'Now following {user_to_follow.username}'})
    return JsonResponse({'status': 'error', 'message': 'You cannot follow yourself'})

@login_required
def unfollow_user(request, user_id):
    user_to_unfollow = get_object_or_404(CustomUser, id=user_id)
    if request.user != user_to_unfollow:
        request.user.unfollow(user_to_unfollow)
        return JsonResponse({'status': 'success', 'message': f'Unfollowed {user_to_unfollow.username}'})
    return JsonResponse({'status': 'error', 'message': 'Invalid action'})

@login_required
def edit_profile(request):
    if request.method == 'POST':
        user = request.user
        user.first_name = request.POST.get('first_name', user.first_name)
        user.last_name = request.POST.get('last_name', user.last_name)
        user.bio = request.POST.get('bio', user.bio)
        if request.FILES.get('profile_picture'):
            user.profile_picture = request.FILES['profile_picture']
        user.save()
        messages.success(request, 'Profile updated successfully!')
        return redirect('profile', username=user.username)
    return render(request, 'accounts/edit_profile.html')


@login_required
def edit_profile(request):
    if request.method == 'POST':
        user = request.user
        user.first_name = request.POST.get('first_name', user.first_name)
        user.last_name = request.POST.get('last_name', user.last_name)
        user.bio = request.POST.get('bio', user.bio)
        user.email = request.POST.get('email', user.email)
        
        if request.FILES.get('profile_picture'):
            user.profile_picture = request.FILES['profile_picture']
        
        user.save()
        messages.success(request, 'Profile updated successfully!')
        return redirect('profile', username=user.username)
    
    return render(request, 'accounts/edit_profile.html')