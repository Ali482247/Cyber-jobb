from django.urls import path
from .views import (
    VacancyListCreateView,
    VacancyDetailView,
    CompanyListCreateView,
    CompanyDetailView,
    # CategoryListAPIView,     # <--- ЗАКОММЕНТИРУЙТЕ
    # CategoryDetailAPIView,   # <--- ЗАКОММЕНТИРУЙТЕ
)

urlpatterns = [
    path('vacancies/', VacancyListCreateView.as_view(), name='vacancy-list-create'),
    path('vacancies/<int:pk>/', VacancyDetailView.as_view(), name='vacancy-detail'),
    path('companies/', CompanyListCreateView.as_view(), name='company-list-create'),
    path('companies/<int:pk>/', CompanyDetailView.as_view(), name='company-detail'),
    # path('categories/', CategoryListAPIView.as_view(), name='category-list'),           # <--- ЗАКОММЕНТИРУЙТЕ
    # path('categories/<int:pk>/', CategoryDetailAPIView.as_view(), name='category-detail'), # <--- ЗАКОММЕНТИРУЙТЕ
]