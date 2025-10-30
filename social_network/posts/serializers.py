from rest_framework import serializers
from .models import Post, Comment, Like, Photo

class PhotoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Photo
        fields = ('id', 'image', 'order', 'post')

class CommentSerializer(serializers.ModelSerializer):
    author_username = serializers.CharField(source='author.username', read_only=True)

    class Meta:
        model = Comment
        fields = ('id', 'post', 'author', 'author_username', 'text', 'created_at')
        read_only_fields = ('id', 'created_at', 'author_username', 'author')

class LikeSerializer(serializers.ModelSerializer):
    user_username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = Like
        fields = ('id', 'post', 'user', 'user_username', 'created_at')
        read_only_fields = ('id', 'created_at', 'user')

class PostSerializer(serializers.ModelSerializer):
    author_username = serializers.CharField(source='author.username', read_only=True)
    author = serializers.PrimaryKeyRelatedField(read_only=True)
    photos = PhotoSerializer(many=True, read_only=True)
    comments = CommentSerializer(many=True, read_only=True)
    likes_count = serializers.IntegerField(source='likes.count', read_only=True)
    comments_count = serializers.IntegerField(source='comments.count', read_only=True)

    class Meta:
        model = Post
        fields = ('id', 'author', 'author_username', 'text', 'image', 'photos', 'comments',
                  'likes_count', 'comments_count', 'location_name', 'latitude', 'longitude', 'created_at')
        read_only_fields = ('id', 'author', 'author_username', 'likes_count', 'comments_count', 'created_at')
