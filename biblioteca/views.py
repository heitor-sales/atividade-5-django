from django.shortcuts import render

# Create your views here.

from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView 

from .models import Autor, Editora, Livro, Publica
from .forms import AutorForm, EditoraForm, LivroForm, PublicaForm


# View para LISTAR (READ) - AutorListView
class AutorListView(ListView):
    model = Autor
    # Define o nome do template a ser usado
    template_name = 'biblioteca/autores/autor_list.html' 
    # O objeto na lista de contexto será 'object_list' por padrão
    context_object_name = 'autores' 


# View para CRIAR (CREATE) - AutorCreateView
class AutorCreateView(CreateView):
    model = Autor
    form_class = AutorForm
    template_name = 'biblioteca/autores/autor_form.html'
    # Para onde redirecionar após o sucesso (usamos reverse_lazy para carregar a URL no momento certo)
    success_url = reverse_lazy('autor_list') 


# View para EDITAR (UPDATE) - AutorUpdateView
class AutorUpdateView(UpdateView):
    model = Autor
    form_class = AutorForm
    template_name = 'biblioteca/autores/autor_form.html' # Reutilizamos o mesmo template de criação
    success_url = reverse_lazy('autor_list')


# View para EXCLUIR (DELETE) - AutorDeleteView
class AutorDeleteView(DeleteView):
    model = Autor
    template_name = 'biblioteca/autores/autor_delete.html'
    context_object_name = 'autor'
    success_url = reverse_lazy('autor_list')

# View para LISTAR (READ) - EditoraListView
class EditoraListView(ListView):
    model = Editora
    # Convenção: app/nome_do_app/nome_do_model_list.html
    template_name = 'biblioteca/editoras/editora_list.html' 
    # O objeto na lista de contexto será 'editoras' no template
    context_object_name = 'editoras' 


# View para CRIAR (CREATE) - EditoraCreateView
class EditoraCreateView(CreateView):
    model = Editora
    form_class = EditoraForm 
    template_name = 'biblioteca/editoras/editora_form.html'
    # Redireciona para a lista após o sucesso
    success_url = reverse_lazy('editora_list') 


# View para EDITAR (UPDATE) - EditoraUpdateView
class EditoraUpdateView(UpdateView):
    model = Editora
    form_class = EditoraForm
    template_name = 'biblioteca/editoras/editora_form.html'
    success_url = reverse_lazy('editora_list')


# View para EXCLUIR (DELETE) - EditoraDeleteView
class EditoraDeleteView(DeleteView):
    model = Editora
    template_name = 'biblioteca/editoras/editora_delete.html'
    context_object_name = 'editora'
    success_url = reverse_lazy('editora_list')

# View para LISTAR (READ) - LivroListView
class LivroListView(ListView):
    model = Livro
    # Convenção: app/nome_do_app/nome_do_model_list.html
    template_name = 'biblioteca/livros/livro_list.html' 
    # O objeto na lista de contexto será 'livros' no template
    context_object_name = 'livros' 


# View para CRIAR (CREATE) - LivroCreateView
class LivroCreateView(CreateView):
    model = Livro
    form_class = LivroForm # Usará o LivroForm (que deve incluir a chave estrangeira Editora)
    template_name = 'biblioteca/livros/livro_form.html'
    # Redireciona para a lista após o sucesso
    success_url = reverse_lazy('livro_list') 


# View para EDITAR (UPDATE) - LivroUpdateView
class LivroUpdateView(UpdateView):
    model = Livro
    form_class = LivroForm
    template_name = 'biblioteca/livros/livro_form.html'
    success_url = reverse_lazy('livro_list')


# View para EXCLUIR (DELETE) - LivroDeleteView
class LivroDeleteView(DeleteView):
    model = Livro
    template_name = 'biblioteca/livros/livro_delete.html'
    context_object_name = 'livro'
    success_url = reverse_lazy('livro_list')

# View para LISTAR (READ) - PublicaListView
class PublicaListView(ListView):
    model = Publica
    # Convenção: app/nome_do_app/nome_do_model_list.html
    template_name = 'biblioteca/publica/publica_list.html' 
    # O objeto na lista de contexto será 'publicacoes' no template
    context_object_name = 'publicacoes' 


# View para CRIAR (CREATE) - PublicaCreateView
class PublicaCreateView(CreateView):
    model = Publica
    form_class = PublicaForm # Usará o PublicaForm (com dropdowns para Autor e Livro)
    template_name = 'biblioteca/publica/publica_form.html'
    # Redireciona para a lista após o sucesso
    success_url = reverse_lazy('publica_list') 


# View para EDITAR (UPDATE) - PublicaUpdateView
# NOTA: Editar um relacionamento N:N significa mudar a combinação Autor/Livro.
class PublicaUpdateView(UpdateView):
    model = Publica
    form_class = PublicaForm
    template_name = 'biblioteca/publica/publica_form.html'
    success_url = reverse_lazy('publica_list')


# View para EXCLUIR (DELETE) - PublicaDeleteView
class PublicaDeleteView(DeleteView):
    model = Publica
    template_name = 'biblioteca/publica/publica_delete.html'
    context_object_name = 'publicacao'
    success_url = reverse_lazy('publica_list')