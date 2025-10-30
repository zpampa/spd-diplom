from django.shortcuts import render
from rest_framework import viewsets, permissions
from .models import Post, Comment, Like, Photo
from .serializers import PostSerializer, CommentSerializer, LikeSerializer, PhotoSerializer
from .permissions import IsOwnerOrReadOnly

class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all().select_related('author').prefetch_related('photos', 'likes', 'comments')
    serializer_class = PostSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]

    def perform_create(self, serializer):
        post = serializer.save(author=self.request.user)
        image = self.request.FILES.get('image')
        if image:
            Photo.objects.create(post=post, image=image)

    def perform_update(self, serializer):
        post = serializer.save()
        # если при обновлении прислали новый image — создаём Photo
        image = self.request.FILES.get('image')
        if image:
            Photo.objects.create(post=post, image=image)

class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all().select_related('author', 'post')
    serializer_class = CommentSerializer
    permission_classes = [IsOwnerOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

class LikeViewSet(viewsets.ModelViewSet):
    queryset = Like.objects.all().select_related('user', 'post')
    serializer_class = LikeSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class PhotoViewSet(viewsets.ModelViewSet):
    queryset = Photo.objects.all().select_related('post')
    serializer_class = PhotoSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
