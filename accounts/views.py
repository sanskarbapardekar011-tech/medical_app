from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from .forms import SignupForm
from .models import UserProfile
from django.contrib.auth.decorators import login_required


def signup_view(request):
    if request.method == 'POST':
        form = SignupForm(request.POST, request.FILES)
        if form.is_valid():
            # Create Django User
            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password'],
                first_name=form.cleaned_data['first_name'],
                last_name=form.cleaned_data['last_name'],
            )

            # Create profile
            profile = form.save(commit=False)
            profile.user = user
            profile.save()

            return redirect('login')

    else:
        form = SignupForm()

    return render(request, 'signup.html', {'form': form})


def login_view(request):
    message = ""
    if request.method == 'POST':
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(username=username, password=password)

        if user:
            login(request, user)
            profile = UserProfile.objects.get(user=user)

            if profile.user_type == 'patient':
                return redirect('patient_dashboard')
            else:
                return redirect('doctor_dashboard')

        else:
            message = "Invalid username or password"

    return render(request, 'login.html', {"message": message})


@login_required
def patient_dashboard(request):
    profile = UserProfile.objects.get(user=request.user)
    return render(request, 'patient_dashboard.html', {"profile": profile})


@login_required
def doctor_dashboard(request):
    profile = UserProfile.objects.get(user=request.user)
    return render(request, 'doctor_dashboard.html', {"profile": profile})
