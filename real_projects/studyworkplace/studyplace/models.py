from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User
# Create your models here.
class Language(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_NULL,null=True,blank=True)
    name = models.CharField(max_length=200)
    scheduled_time = models.DateTimeField(default=timezone.now)
    
class Concepts(models.Model):
    concept_name = models.CharField(max_length=200)
    language =  models.ForeignKey(Language, on_delete=models.CASCADE, related_name="concepts")
    scheduled_time = models.DateTimeField(default=timezone.now)
    study = models.CharField

class Topics(models.Model):
    language =  models.ForeignKey(Language, on_delete=models.CASCADE, related_name="language")
    concepts = models.ForeignKey(Concepts, on_delete=models.CASCADE, related_name="concepts")
    topic_name =  models.CharField(max_length=200)
    scheduled_time = models.DateTimeField(default=timezone.now)
    
class TopicContent(models.Model):
    description = models.TextField()
    file = models.FileField(upload_to='files/')
    image_file = models.ImageField(upload_to="images/")
    web_link = models.URLField(max_length=250, blank=True, null=True) 
    scheduled_time = models.DateTimeField(default=timezone.now)
    topics = models.ForeignKey(Topics, on_delete=models.CASCADE, related_name="topic")