from django.contrib import admin
from .models import Post, Comment, Like, Photo
from django.utils.html import format_html

class PhotoInline(admin.TabularInline):
    model = Photo
    extra = 1
    readonly_fields = ('id',)

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('id', 'author', 'created_at', 'likes_count', 'comments_count')
    list_filter = ('created_at', 'author')
    search_fields = ('text', 'author__username')
    inlines = (PhotoInline,)
    readonly_fields = ('likes_count', 'comments_count')

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('id', 'post', 'author', 'created_at')
    search_fields = ('text', 'author__username')

@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):
    list_display = ('id', 'post', 'user', 'created_at')
    search_fields = ('user__username',)

@admin.register(Photo)
class PhotoAdmin(admin.ModelAdmin):
    list_display = ('id', 'post', 'order', 'image_tag')
    list_filter = ('post',)

    def image_tag(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="max-height:80px;"/>', obj.image.url)
        return '-'
    image_tag.short_description = 'Preview'
