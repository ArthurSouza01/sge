from django.urls import path
from . import views


urlpatterns = [
    path('categories/list/', views.CategorieListView.as_view(), name='categorie_list'),
    path('categories/create/', views.CategorieCreateView.as_view(), name='categorie_create'),
    path('categories/<int:pk>/detail/', views.CategorieDetailView.as_view(), name='categorie_detail'),
    path('categories/<int:pk>/update/', views.CategorieUpdateView.as_view(), name='categorie_update'),
    path('categories/<int:pk>/delete/', views.CategorieDeleteView.as_view(), name='categorie_delete'),
]
