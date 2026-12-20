
from django.db import models


class Skill(models.Model):
    student_name = models.CharField(max_length=100)
    skill_name = models.CharField(max_length=100)
    skill_type = models.CharField(max_length=20)

    description = models.TextField(blank=True)
    category = models.CharField(max_length=100, blank=True)
    level = models.CharField(max_length=20, default="Beginner")

    def __str__(self):
        return self.student_name + " - " + self.skill_name


class ExchangeRequest(models.Model):
    skill = models.ForeignKey(Skill, on_delete=models.CASCADE)
    requester_name = models.CharField(max_length=100)
    message = models.TextField()
    status = models.CharField(max_length=20, default="Pending")

    def __str__(self):
        return self.requester_name + " - " + self.skill.skill_name
