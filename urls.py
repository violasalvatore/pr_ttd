# public_site/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('become-client/', views.become_client, name='become_client'),
    path('become-supplier/', views.become_supplier, name='become_supplier'),
    path('thank-you/', views.thank_you, name='thank_you'),
    path('privacy-policy/', views.serve_privacy_policy, name='privacy_policy'),
    
    # НОВЫЙ МАРШРУТ — ОБЯЗАТЕЛЬНО!
    path('submit-contact-form/', views.submit_contact_form, name='submit_contact_form'),
]