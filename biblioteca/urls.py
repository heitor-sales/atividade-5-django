from django.urls import path
# As views serão criadas no Passo 2
from . import views 

urlpatterns = [
    # Rota para listar todos os autores
    path('autores/', views.AutorListView.as_view(), name='autor_list'),
    
    # Rota para criar um novo autor
    path('autores/novo/', views.AutorCreateView.as_view(), name='autor_create'),
    
    # Rota para editar um autor existente (o <int:pk> pega o ID)
    path('autores/editar/<int:pk>/', views.AutorUpdateView.as_view(), name='autor_update'),
    
    # Rota para excluir um autor
    path('autores/excluir/<int:pk>/', views.AutorDeleteView.as_view(), name='autor_delete'),

    # Rota para listar todas as editoras
    path('editoras/', views.EditoraListView.as_view(), name='editora_list'),
    
    # Rota para criar uma nova editora
    path('editoras/nova/', views.EditoraCreateView.as_view(), name='editora_create'),
    
    # Rota para editar uma editora existente (o <int:pk> pega o ID)
    path('editoras/editar/<int:pk>/', views.EditoraUpdateView.as_view(), name='editora_update'),
    
    # Rota para excluir uma editora
    path('editoras/excluir/<int:pk>/', views.EditoraDeleteView.as_view(), name='editora_delete'),

    # Rota para listar todos os livros
    path('livros/', views.LivroListView.as_view(), name='livro_list'),

    # Rota para criar um novo livro
    path('livros/novo/', views.LivroCreateView.as_view(), name='livro_create'),

    # Rota para editar um livro existente (o <int:pk> pega o ID)
    path('livros/editar/<int:pk>/', views.LivroUpdateView.as_view(), name='livro_update'),

    # Rota para excluir um livro
    path('livros/excluir/<int:pk>/', views.LivroDeleteView.as_view(), name='livro_delete'),

    # Rota para listar todas as publicações
    path('publica/', views.PublicaListView.as_view(), name='publica_list'),
    
    # Rota para criar uma nova publicação
    path('publica/novo/', views.PublicaCreateView.as_view(), name='publica_create'),
    
    # Rota para editar uma publicação existente (o <int:pk> pega o ID)
    path('publica/editar/<int:pk>/', views.PublicaUpdateView.as_view(), name='publica_update'),
    
    # Rota para excluir uma publicação
    path('publica/excluir/<int:pk>/', views.PublicaDeleteView.as_view(), name='publica_delete'),
]