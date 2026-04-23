from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from .models import Post, Comment
from accounts.models import CustomUser
from django.http import JsonResponse, HttpResponse
from .models import Post, Comment
from .forms import PostForm

@login_required
def create_post(request):
    if request.method == 'POST':
        content = request.POST.get('content', '')
        image = request.FILES.get('image')
        
        # Check if at least content or image is provided
        if not content and not image:
            messages.error(request, 'Please add some content or an image to create a post.')
            return render(request, 'posts/create_post.html')
        
        # Create the post
        post = Post.objects.create(
            author=request.user,
            content=content,
            image=image
        )
        
        messages.success(request, 'Your post has been published successfully! 🎉')
        return redirect('post_detail', post_id=post.id)
    
    return render(request, 'posts/create_post.html')

@login_required
def post_list(request):
    # Get posts from users that the current user follows + their own posts
    following_users = request.user.following.all()
    posts = Post.objects.filter(author__in=following_users) | Post.objects.filter(author=request.user)
    posts = posts.distinct().order_by('-created_at')
    
    return render(request, 'posts/post_list.html', {'posts': posts})

# @login_required
# def create_post(request):
#     if request.method == 'POST':
#         content = request.POST.get('content')
#         image = request.FILES.get('image')
        
#         if content or image:
#             post = Post.objects.create(author=request.user, content=content, image=image)
#             messages.success(request, 'Post created successfully!')
#             return redirect('post_list')
#         else:
#             messages.error(request, 'Please add some content or an image.')
    
#     return render(request, 'posts/create_post.html')

@login_required
def post_detail(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    comments = post.comments.all()
    
    if request.method == 'POST':
        content = request.POST.get('content')
        if content:
            Comment.objects.create(post=post, author=request.user, content=content)
            messages.success(request, 'Comment added!')
            return redirect('post_detail', post_id=post_id)
    
    return render(request, 'posts/post_detail.html', {
        'post': post,
        'comments': comments
    })

@login_required
def like_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    
    if request.user in post.likes.all():
        post.likes.remove(request.user)
        liked = False
    else:
        post.likes.add(request.user)
        liked = True
    
    return JsonResponse({
        'liked': liked,
        'likes_count': post.get_likes_count()
    })

@login_required
def delete_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    
    if post.author == request.user:
        post.delete()
        messages.success(request, 'Post deleted successfully!')
    else:
        messages.error(request, 'You are not authorized to delete this post.')
    
    return redirect('post_list')

@login_required
def edit_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    
    if post.author != request.user:
        messages.error(request, 'You are not authorized to edit this post.')
        return redirect('post_list')
    
    if request.method == 'POST':
        content = request.POST.get('content')
        image = request.FILES.get('image')
        
        if content:
            post.content = content
        if image:
            post.image = image
        
        post.save()
        messages.success(request, 'Post updated successfully!')
        return redirect('post_detail', post_id=post_id)
    
    return render(request, 'posts/edit_post.html', {'post': post})



@login_required
def post_list(request):
    # Temporary solution
    return HttpResponse('''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Posts - SocialApp</title>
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
            <h1>📝 Posts Feature</h1>
            <p>Posts feature is being set up. Please check back later.</p>
            <a href="/" class="btn">🏠 Back to Home</a>
            <a href="/chat/" class="btn">💬 Go to Chat</a>
        </div>
    </body>
    </html>
    ''')

@login_required
def create_post(request):
    return HttpResponse('<h1>Create Post</h1><a href="/posts/">Back</a>')

@login_required
def post_detail(request, post_id):
    return HttpResponse('<h1>Post Detail</h1><a href="/posts/">Back</a>')

@login_required
def like_post(request, post_id):
    return JsonResponse({'liked': True, 'likes_count': 0})

@login_required
def delete_post(request, post_id):
    return redirect('post_list')

@login_required
def edit_post(request, post_id):
    return HttpResponse('<h1>Edit Post</h1><a href="/posts/">Back</a>')











# posts/views.py

@login_required
def home_view(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'posts/home.html', {'posts': posts})

@login_required
def create_post_view(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, 'Post created successfully!')
            return redirect('home')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = PostForm()
    
    return render(request, 'posts/create_post.html', {'form': form})

@login_required
def like_post_view(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if request.user in post.likes.all():
        post.likes.remove(request.user)
    else:
        post.likes.add(request.user)
    return redirect(request.META.get('HTTP_REFERER', 'home'))

@login_required
def add_comment_view(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if request.method == 'POST':
        content = request.POST.get('content')
        if content:
            Comment.objects.create(
                post=post,
                author=request.user,
                content=content
            )
            messages.success(request, 'Comment added!')
    return redirect(request.META.get('HTTP_REFERER', 'home'))