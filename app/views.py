from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse, HttpRequest, JsonResponse


def my_index(request):
    return render(request, "index.html")

def my_about(request):
    return HttpResponse("ABOUT app.")

def my_settings(request):
    return HttpResponse("app SETTINGS.")

def addd(request, a, b):
    return HttpResponse(a+b)

def my_intro(request, name, age):
    myDict = {"name":name, "age":age}
    return JsonResponse(myDict)

def my_image(request, img):
    var = str(img).lower()
    myDict = {"image":var}
    return render(request, "image2.html", context=myDict)

def my_s(request):
    return render(request, "page2.html")

def my_img(request):
    return render(request, "image-page.html")

def my_t(request):
    num1, num2 = 10, 56
    my_dict = {
        "msg": "How you dey? na my third page be this.",
        "fruits": ["Orange", "Apple", "Banana", "Grape"]
    }
    return render(request, "page3.html", context=my_dict)

def my_form(request):
    return render(request, "myform.html")

def my_formsubmitted(request):
    myDict = {
        "method": request.method,
        "email": request.POST['email'],
        "comments": request.POST['comments']
    }
    return JsonResponse(myDict)