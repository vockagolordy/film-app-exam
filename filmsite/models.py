from django.contrib.auth import get_user_model
from django.db import models

User = get_user_model()

# Create your models here.
class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Movie(BaseModel):
    title = models.CharField(max_length=100)
    director = models.CharField(max_length=100)
    genre = models.CharField(max_length=100)
    description = models.TextField()

    user = models.ForeignKey(User, null=True, on_delete=models.SET_NULL)


class Review(BaseModel):

    content = models.TextField()
    rating = models.FloatField()

    user = models.ForeignKey(User, null=True, on_delete=models.SET_NULL)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)


class Collection(BaseModel):
    name = models.CharField(max_length=100)
    description = models.TextField()

    movie = models.ManyToManyField(Movie)