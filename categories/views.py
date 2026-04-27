from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from rest_framework import generics
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DetailView, DeleteView
from . import models, forms, serializers


class CategorieListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = models.Category
    template_name = 'categorie_list.html'
    context_object_name = 'categories'
    paginate_by = 7
    permission_required = 'categories.view_category'

    def get_queryset(self):
        queryset = super().get_queryset()
        name = self.request.GET.get('name')

        if name:
            queryset = queryset.filter(name__icontains=name)

        return queryset


class CategorieCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = models.Category
    template_name = 'categorie_create.html'
    form_class = forms.CategorieForm
    success_url = reverse_lazy('categorie_list')
    permission_required = 'categories.add_category'


class CategorieDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = models.Category
    template_name = 'categorie_detail.html'
    permission_required = 'categories.view_category'


class CategorieUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = models.Category
    template_name = 'categorie_update.html'
    form_class = forms.CategorieForm
    success_url = reverse_lazy('categorie_list')
    permission_required = 'categories.add_category'


class CategorieDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = models.Category
    template_name = 'categorie_delete.html'
    success_url = reverse_lazy('categorie_list')
    permission_required = 'categories.delete_category'


class CategoryCreateListAPIView(generics.ListCreateAPIView):
    queryset = models.Category.objects.all()
    serializer_class = serializers.CategorySerializer


class CategoryRetriveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = models.Category.objects.all()
    serializer_class = serializers.CategorySerializer
