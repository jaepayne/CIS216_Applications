"""
URL configuration for BMI Calculator app.

This module defines the URL patterns for the BMI calculator functionality.
"""

from django.urls import path
from . import views

app_name = 'bmi_calculator'

urlpatterns = [
    path('', views.calculate_bmi, name='calculate_bmi'),
]
