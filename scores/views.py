from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Prediction


def index(request):
    predictions = []
    if request.user.is_authenticated:
        predictions = Prediction.objects.filter(user=request.user).order_by('-created_at')
    return render(request, "scores/index.html", {"predictions": predictions})


@login_required
def predict_score(request):
    if request.method == "POST":
        match = request.POST.get("match")
        score_team_a = request.POST.get("score_team_a")
        score_team_b = request.POST.get("score_team_b")

        Prediction.objects.create(
            user=request.user,
            match=match,
            score_team_a=score_team_a,
            score_team_b=score_team_b,
        )
        return redirect("index")
    return redirect("index")

from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def profile(request):
    return render(request, "profile.html")

