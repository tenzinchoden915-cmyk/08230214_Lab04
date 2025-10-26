from django.db import models

class LearningJourney(models.Model):
    student_name = models.CharField(max_length=100)
    title = models.CharField(max_length=150)
    description = models.TextField()
   
    quote = models.CharField(max_length=200, default="Keep learning, keep growing!")
   

    def __str__(self):
        return f"{self.student_name} - {self.title}"


class AboutMe(models.Model):
    name = models.CharField(max_length=100)
    short_intro = models.CharField(max_length=150)
    bio = models.TextField()
    skills = models.CharField(max_length=200)
   

    def __str__(self):
        return self.name

