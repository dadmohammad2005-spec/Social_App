from django.contrib import admin
from .models import Post, Comment

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['id', 'author', 'content_preview', 'get_likes_count', 'get_comments_count', 'created_at']
    list_filter = ['author', 'created_at']
    search_fields = ['author__username', 'content']
    
    def content_preview(self, obj):
        return obj.content[:50]
    content_preview.short_description = 'Content Preview'

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['id', 'post', 'author', 'content_preview', 'created_at']
    list_filter = ['author', 'created_at']
    
    def content_preview(self, obj):
        return obj.content[:50]
    content_preview.short_description = 'Content'