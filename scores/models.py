# scores/models.py
from django.db import models
from django.contrib.auth.models import User

class Prediction(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    match = models.CharField(max_length=255)
    score_team_a = models.IntegerField()
    score_team_b = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.match} - {self.score_team_a}:{self.score_team_b} by {self.user.username}"


# scores/admin.py
from django.contrib import admin
from .models import Prediction

@admin.register(Prediction)
class PredictionAdmin(admin.ModelAdmin):
    list_display = ("user", "match", "score_team_a", "score_team_b", "created_at")
    search_fields = ("match", "user__username")
    list_filter = ("created_at",)


# scores/views.py (update predict_score)
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from .models import Prediction


def index(request):
    return render(request, "scores/index.html")


@login_required
def predict_score(request):
    if request.method == "POST":
        match = request.POST.get("match")
        score_team_a = request.POST.get("score_team_a")
        score_team_b = request.POST.get("score_team_b")

        # Save prediction to database
        Prediction.objects.create(
            user=request.user,
            match=match,
            score_team_a=score_team_a,
            score_team_b=score_team_b,
        )

        return HttpResponse(f"Prediction saved: {match} - {score_team_a}:{score_team_b}")

    return redirect("index")

# In scores/models.py
from django.db import models
from django.contrib.auth.models import User

# Make sure the Profile model is defined correctly and before any import usage
class Profile(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    profile_picture = models.ImageField(upload_to='profile_pics/', blank=True, null=True)
    bio = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.user.username
    

class Prediction(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    match = models.CharField(max_length=255)
    score_team_a = models.IntegerField()
    score_team_b = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.match}"

