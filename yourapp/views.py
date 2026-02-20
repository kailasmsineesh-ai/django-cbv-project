from itertools import product

from django.shortcuts import render

from django.views.generic import ListView, TemplateView, CreateView,UpdateView,DeleteView

from yourapp.models import Product


# Create your views here.


class HomeView(ListView):
    template_name = 'home.html'
    model = Product
    context_object_name = 'datas'


class Create(CreateView):
    template_name = 'create.html'
    model = Product
    fields = ['name','price','description']
    success_url = '/'

class Edit(UpdateView):
    model = Product
    fields = ['name','price','description']
    template_name = 'create.html'
    success_url = '/'
class Delete(DeleteView):
    model = Product
    success_url = '/'
