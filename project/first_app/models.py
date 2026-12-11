from django.db import models
from django.contrib.auth.models import User

class Author(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    rating = models.IntegerField(default=0)
    state = models.BooleanField(default=False)

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)

class Post(models.Model):
    post_type = [
        ('news', 'Новость'),
        ('article', 'Статья'),
        ('announce', 'Анонс'),
    ]
    title = models.CharField(max_length=50)
    content = models.TextField()
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    category = models.ManyToManyField(Category, through='PostCategory')
    postType = models.CharField(max_length=20, choices=post_type, default='news')
    create_time = models.DateTimeField(auto_now_add=True)

class PostCategory(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)