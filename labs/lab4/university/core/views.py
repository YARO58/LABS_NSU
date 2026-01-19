from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView
from .models import University, Student
from django.urls import reverse_lazy


class HomePage(TemplateView):
    """Главная страница приложения"""
    template_name = 'core/home.html'


class UniversityList(ListView):
    """Отображение списка всех университетов"""
    model = University
    template_name = 'core/university_list.html'
    context_object_name = 'universities'


class UniversityDetail(DetailView):
    """Детальная информация об университете"""
    model = University
    template_name = 'core/university_detail.html'
    context_object_name = 'university'


class UniversityCreate(CreateView):
    """Создание нового университета"""
    model = University
    fields = ['full_name', 'short_name', 'founded_date']
    template_name = 'core/university_form.html'
    success_url = reverse_lazy('university_list')


class UniversityUpdate(UpdateView):
    """Редактирование существующего университета"""
    model = University
    fields = ['full_name', 'short_name', 'founded_date']
    template_name = 'core/university_form.html'
    success_url = reverse_lazy('university_list')


class UniversityDelete(DeleteView):
    """Удаление университета"""
    model = University
    template_name = 'core/university_confirm_delete.html'
    success_url = reverse_lazy('university_list')


class StudentList(ListView):
    """Отображение списка всех студентов"""
    model = Student
    template_name = 'core/student_list.html'
    context_object_name = 'students'


class StudentDetail(DetailView):
    """Детальная информация о студенте"""
    model = Student
    template_name = 'core/student_detail.html'
    context_object_name = 'student'


class StudentCreate(CreateView):
    """Создание нового студента"""
    model = Student
    fields = ['full_name', 'birth_date', 'university', 'enrollment_year']
    template_name = 'core/student_form.html'
    success_url = reverse_lazy('student_list')


class StudentUpdate(UpdateView):
    """Редактирование существующего студента"""
    model = Student
    fields = ['full_name', 'birth_date', 'university', 'enrollment_year']
    template_name = 'core/student_form.html'
    success_url = reverse_lazy('student_list')


class StudentDelete(DeleteView):
    """Удаление студента"""
    model = Student
    template_name = 'core/student_confirm_delete.html'
    success_url = reverse_lazy('student_list')