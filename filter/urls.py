from django.urls import path
from . import views

urlpatterns = [
    path('', views.welcome, name="welcome"),
    path('lesson/', views.lesson, name="lesson"),
    path('simulator/', views.simulator, name="simulator"),
    path('averaging/', views.averaging, name="averaging"),
    path('weighted/', views.weighted, name="weighted"),
    path('averagingcalc', views.average_filter_calculator, name="averagingcalc"),
    path('weightedcalc', views.weighted_calculation, name="weightedcalc"),
    path('average-filter-web/', views.average_filter_web, name='average_filter_web'),
    path('gaussian-filter-web/', views.gaussian_filter_web, name='gaussian_filter_web'),
    # ... other URLs
    
]