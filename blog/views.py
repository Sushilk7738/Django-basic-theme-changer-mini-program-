from django.shortcuts import render, redirect



def home(request):
    theme = request.COOKIES.get("theme")
    return render(request, 'home.html', {"theme": theme})


def dark_mode(request):
    response = redirect('home')
    response.set_cookie("theme", "dark")
    return response



def light_mode(request):
    response = redirect("home")
    response.set_cookie("theme", "light")
    return response