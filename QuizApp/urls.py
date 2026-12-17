from django.urls import path
from . import views

urlpatterns = [
    path('', views.quiz_view, name='quiz'),
    path('api/questions/', views.quiz_questions_api, name='quiz-questions-api'),
]

