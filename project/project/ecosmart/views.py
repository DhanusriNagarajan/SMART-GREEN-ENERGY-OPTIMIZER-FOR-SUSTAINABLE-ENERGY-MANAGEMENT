from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from .models import Appliance, UsageLog, UserProfile
from datetime import date

def index(request):
    return render(request, "index.html")

def signin(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')


        print("USERNAME:", username)
        print("PASSWORD:", password)

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            print("LOGIN SUCCESS")
            return redirect('dashboard')
        else:
            print("LOGIN FAILED")
            return render(request, "signin.html", {
                "error": "Invalid username or password"
            })

    return render(request, "signin.html")


def signup(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        full_name = request.POST.get('full_name')

        print(username, email, password, full_name)  # debug

        if username and email and password:
            user = User.objects.create_user(
                username=email,  # store email as username
                email=email,
                password=password
            )

            UserProfile.objects.create(
                user=user,
                full_name=full_name,
                last_reset=date.today()
            )

            print("USER CREATED")  # debug
            return redirect('signin')

        else:
            print("FORM DATA MISSING")
        print ("SIGNUP VIEW HIT")

    return render(request, "signup.html")

@login_required
def dashboard(request):
    user = request.user
    
    appliances = Appliance.objects.filter(user=request.user)
    
    return render(request, 'dashboard.html', {'appliances': appliances})

@login_required
def input_data(request):
    if request.method == "POST":
        appliance_id = request.POST['appliance']
        kwh = request.POST['kwh']
        hours = request.POST['hours']
        grid_percentage = request.POST['grid_percentage']
        entry_date = request.POST['entry_date']

        UsageLog.objects.create(
            appliance_id=appliance_id,
            kwh=kwh,
            hours=hours,
            grid_percentage=grid_percentage,
            entry_date=entry_date
        )
        return redirect('dashboard')

    appliances = Appliance.objects.filter(user=request.user)
    return render(request, "input.html", {"appliances": appliances})

def services(request):
    return render(request, "services.html")

def policies(request):
    return render(request, "policies.html")

def recommendations(request):
    return render(request, "recommendations.html")