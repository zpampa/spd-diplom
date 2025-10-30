from django.db import models
from django.conf import settings

class Post(models.Model):
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='posts'
    )
    text = models.TextField(blank=True)
    image = models.ImageField(upload_to='posts/', blank=True, null=True)
    location_name = models.CharField(max_length=255, blank=True)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'Post {self.pk} by {self.author}'

    @property
    def likes_count(self):
        return self.likes.count()

    @property
    def comments_count(self):
        return self.comments.count()


class Comment(models.Model):
    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name='comments',
        null=True,      # временно
        blank=True,
    )
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='comments',
        null=True,      # временно
        blank=True,
    )
    text = models.TextField(blank=True, default='')  # временно
    created_at = models.DateTimeField(auto_now_add=True, null=True)  # временно

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f'Comment {self.pk} by {self.author} on post {self.post_id}'


class Like(models.Model):
    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name='likes',
        null=True,      # временно
        blank=True,
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='likes',
        null=True,      # временно
        blank=True,
    )
    created_at = models.DateTimeField(auto_now_add=True, null=True)  # временно

    class Meta:
        unique_together = ('post', 'user')
        ordering = ['-created_at']

    def __str__(self):
        return f'Like by {self.user} on post {self.post_id}'


class Photo(models.Model):
    """Доп. модель для нескольких фото к одной публикации."""
    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name='photos'
    )
    image = models.ImageField(upload_to='posts/photos/')
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f'Photo {self.pk} for post {self.post_id}'
