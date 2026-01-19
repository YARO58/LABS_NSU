from django.urls import path
from . import views

urlpatterns = [
    path('', views.HomePage.as_view(), name='home'),

    path('universities/', views.UniversityList.as_view(), name='university_list'),
    path('universities/<int:pk>/', views.UniversityDetail.as_view(), name='university_detail'),
    path('universities/add/', views.UniversityCreate.as_view(), name='university_add'),
    path('universities/<int:pk>/edit/', views.UniversityUpdate.as_view(), name='university_edit'),
    path('universities/<int:pk>/delete/', views.UniversityDelete.as_view(), name='university_delete'),

    path('students/', views.StudentList.as_view(), name='student_list'),
    path('students/<int:pk>/', views.StudentDetail.as_view(), name='student_detail'),
    path('students/add/', views.StudentCreate.as_view(), name='student_add'),
    path('students/<int:pk>/edit/', views.StudentUpdate.as_view(), name='student_edit'),
    path('students/<int:pk>/delete/', views.StudentDelete.as_view(), name='student_delete'),
]
