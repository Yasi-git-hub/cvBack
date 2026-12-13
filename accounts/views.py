from django.shortcuts import render,redirect

# Create your views here.
def login_view(request):
    return render(request,'accounts/login.html')

def signup_view(request):
    return render(request,'accounts/signup.html')

# def logout_view(request):
#     return render(request,'accounts/logout.html')