import os
from django.shortcuts import render,redirect
from django.core.files.storage import FileSystemStorage
from transformers import pipeline
from PIL import Image
from deep_translator import GoogleTranslator
from django.shortcuts import render, redirect
from .forms import RegisterForm
from django.contrib.auth.decorators import login_required

# Load model only once
classifier = pipeline("image-classification")
senti = pipeline("sentiment-analysis")

# from django.shortcuts import render, redirect
# from django.contrib.auth import authenticate, login, logout
# from django.contrib import messages
# from django.contrib.auth.decorators import login_required


def login(request):
#     if request.method == "POST":
#         username = request.POST.get("username")
#         password = request.POST.get("password")

#         user = authenticate(request, username=username, password=password)

#         if user is not None:
#             login(request, user)
#             return redirect('home')   # after login go to home page
#         else:
#             messages.error(request, "Invalid username or password")

    return render(request, 'login.html')


def register(request):
#     if request.method == "POST":
#         username = request.POST.get("username")
#         email = request.POST.get("email")
#         password = request.POST.get("password")

#         from django.contrib.auth.models import User

#         if User.objects.filter(username=username).exists():
#             messages.error(request, "Username already exists")
#             return redirect('register')

#         user = User.objects.create_user(username=username, email=email, password=password)
#         user.save()

#         messages.success(request, "Registration successful! Please login.")
#         return redirect('login')

    return render(request, 'register.html')


# @login_required(login_url='login')
def home(request):
    return render(request, 'home.html')


def animal_breed_classification(request):
    prediction = None
    image_url = None

    if request.method == "POST" and request.FILES.get("image"):
        image = request.FILES["image"]

        # Save uploaded image
        fs = FileSystemStorage()
        filename = fs.save(image.name, image)
        image_url = fs.url(filename)
        image_path = fs.path(filename)

        # Open image and predict
        img = Image.open(image_path).convert("RGB")
        result = classifier(img)

        # Top prediction
        prediction = result[0]['label']
    return render(request, "animal_breed_classification.html", {
        "prediction": prediction,
        "image_url": image_url
    })


def customer_reviews(request):
    result = None
    error = None

    if request.method == "POST":
        review_text = request.POST.get("reviewText", "").strip()

        if review_text:
            try:
                result = senti(review_text)
            except Exception as e:
                error = f"Error: {e}"
        else:
            error = "Please enter a customer review."

    return render(request, 'customer_reviews.html', {
        'result': result,
        'error': error
    })




def language_translation(request):
    result = ""
    error = ""

    if request.method == "POST":
        input_text = request.POST.get("inputText")
        source_lang = request.POST.get("sourceLang")
        target_lang = request.POST.get("targetLang")

        try:
            if input_text:
                result = GoogleTranslator(source=source_lang, target=target_lang).translate(input_text)
            else:
                error = "Please enter some text to translate."
        except Exception as e:
            error = "Translation failed. Please try again."

    return render(request, "language_translation.html", {
        "result": result,
        "error": error
    })





from transformers import pipeline
from django.shortcuts import render

# Load model once (important for performance)
summarizer = pipeline('text-generation')

def summarization(request):
    summary = None

    if request.method == "POST":
        text = request.POST.get("input_text")

        if text:
            result = summarizer(text, max_length=60, do_sample=False)
            summary = result[0]['generated_text']

    return render(request, 'summerization.html', {'summary': summary})