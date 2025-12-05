"""
URL patterns for the generator app.
"""
from django.urls import path
from . import views

urlpatterns = [
    # API endpoints
    path('health/', views.health_check, name='health-check'),
    path('categories/', views.categories_list, name='categories-list'),
    path('generate/', views.generate_plan_view, name='generate-plan'),

    # Download endpoints
    path('download/pdf/', views.download_pdf, name='download-pdf'),
    path('download/csv/', views.download_csv, name='download-csv'),
]
