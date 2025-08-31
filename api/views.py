from rest_framework import generics
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Vacancy, Company
from .serializers import VacancySerializer, CompanySerializer

# Представление для списка вакансий и их создания
class VacancyListCreateView(generics.ListCreateAPIView):
    queryset = Vacancy.objects.all()
    serializer_class = VacancySerializer

# Представление для одной вакансии (просмотр, обновление, удаление)
class VacancyDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Vacancy.objects.all()
    serializer_class = VacancySerializer

# Представление для списка компаний и их создания
class CompanyListCreateView(generics.ListCreateAPIView):
    queryset = Company.objects.all()
    serializer_class = CompanySerializer

# Представление для одной компании (просмотр, обновление, удаление)
class CompanyDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Company.objects.all()
    serializer_class = CompanySerializer

# Представление для корневого маршрута API
@api_view(['GET'])
def get_routes(request):
    """
    Возвращает список основных маршрутов API.
    """
    routes = {
        'Vacancies': '/api/vacancies/',
        'Companies': '/api/companies/',
    }
    return Response(routes)