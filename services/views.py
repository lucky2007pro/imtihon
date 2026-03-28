from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView
from django.urls import reverse_lazy
from .models import Service, Category

def home_page(request):
    services = Service.objects.all()
    categories = Category.objects.all()
    return render(request, 'home_page.html', {
        'services': services,
        'categories': categories
    })

def about_page(request):
    return render(request, 'about.html')

class ServiceListView(ListView):
    model = Service
    template_name = 'list_page.html'
    context_object_name = 'services'

class ServiceDetailView(DetailView):
    model = Service
    template_name = 'detail_page.html'
    context_object_name = 'service'

class ServiceCreateView(CreateView):
    model = Service
    template_name = 'create_page.html'
    fields = ['title', 'description', 'price', 'category']
    success_url = reverse_lazy('service_list')

class ServiceUpdateView(UpdateView):
    model = Service
    template_name = 'update_page.html'
    fields = ['title', 'description', 'price', 'category']
    success_url = reverse_lazy('service_list')

class ServiceDeleteView(DeleteView):
    model = Service
    template_name = 'delete.html'
    success_url = reverse_lazy('service_list')

class CategoryListView(ListView):
    model = Category
    template_name = 'category_list.html'
    context_object_name = 'categories'

class CategoryDetailView(DetailView):
    model = Category
    template_name = 'category_detail.html'
    context_object_name = 'category'

class CategoryCreateView(CreateView):
    model = Category
    template_name = 'create_category.html'
    fields = ['name', 'description']
    success_url = reverse_lazy('category_list')

class CategoryUpdateView(UpdateView):
    model = Category
    template_name = 'update_category.html'
    fields = ['name', 'description']
    success_url = reverse_lazy('category_list')

class CategoryDeleteView(DeleteView):
    model = Category
    template_name = 'delete_category.html'
    success_url = reverse_lazy('category_list')
