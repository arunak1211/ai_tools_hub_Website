from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    # path('', views.login, name='login'),
    path('register', views.register, name='register'),
    path('animal-breed-classification/', views.animal_breed_classification, name='animal_breed_classification'),
    path('customer-reviews/', views.customer_reviews, name='customer_reviews'),
    path('language-translation/', views.language_translation, name='language_translation'),
    path('summarization/', views.summarization, name='summarization')
   

]