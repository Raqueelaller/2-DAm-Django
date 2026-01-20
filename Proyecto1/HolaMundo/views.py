from contextlib import redirect_stderr
from urllib import request
from django.shortcuts import render, redirect
from django.http import HttpResponse

from HolaMundo.models import Author, Book
from HolaMundo.forms import AutorForm, BookForm  #Necesario para poder responder al cliente
#con httpresponse, podemos responder con texto plano o con html

#forma de responder al cliente cuando hace un http
def hola_mundo (request): # El request captura las peticiones de los clientes
    return HttpResponse ("<h1>hola mundo</h1>")
#Con esto hemos habilitado una vista, pero hay que además enlazar el proyecto con la
# aplicación
# Create your views here.
def home (request):
#autor=Author.objects.all() #Aquí tendría a los autores pero hay que
# enviarlos al index.html
    book=Book.objects.all()
#return render(request,'index.html',{'authors':autor}) #haciendo uso del
# diccionario, enviamos el contenido de la tabla author a la nuestro plantilla
# index.html
    Autor = Author.objects.all()
    return render(request,'index.html',{'books':book, 'authors':Autor})

def authors (request):
    autor=Author.objects.all()
    return render(request,'author.html',{'authors':autor})

def books (request):
    book=Book.objects.all()
    return render(request,'book.html',{'books':book})

def author_create (request):
    if request.method == 'GET':
        return render (request,'author_create.html', {'author_form':AutorForm()})
    
    if request.method == 'POST':
        form= AutorForm(data=request.POST)
        if form.is_valid():
            form.save()
            return redirect ('/authors/')
        else:
            form= AutorForm(data=request.POST)
            return render (request,'author_create.html', {'author_form':AutorForm})

def author_update (request, pk=None): #Recibe la clave del autor que queremos actualizar.
    autor=Author.objects.get(pk=pk)
    if request.method == 'GET':
        author_form=AutorForm(instance=autor)
        return render (request,'author_update.html',{'author':autor,'author_form':author_form})
    if request.method == 'POST':
        author_form=AutorForm(data=request.POST, instance=autor)
        if author_form.is_valid():
            author_form.save()
            return redirect ('/authors/')
        else:
            author_form=AutorForm(data=request.POST, instance=autor)
            return render (request,'author_update.html',{'author':autor,'author_form':author_form})

def author_delete (request, pk=None):
    Author.objects.filter(pk=pk).delete()
    return redirect ('/authors/')

def book_create(request):
    if request.method == 'GET':
      return render(request, 'book_create.html', {'book_form': BookForm})
    if request.method == 'POST':

        book_form= BookForm(data=request.POST)
        if book_form.is_valid():
            new_book=Book.objects.create(title=book_form.cleaned_data.get('title'),cod=book_form.cleaned_data.get('cod'))
            
            new_book.author.set(book_form.cleaned_data.get('author'))  # type: ignore
            return redirect ('/books/')
        else:
            return render(request, 'book_create.html',{'book_form':book_form})
        
def book_update (request, pk=None):
    book=Book.objects.get(pk=pk)
    if request.method == 'GET':
        book_form=BookForm(instance=book)
        return render (request,'book_update.html',{'book':book,'book_form':book_form})
    if request.method == 'POST':
        book_form=BookForm(data=request.POST, instance=book)
        if book_form.is_valid():
            book_form.save()
            return redirect ('/books/')
        else:
            book_form=BookForm(data=request.POST, instance=book)
            return render (request,'book_update.html',{'book':book,'book_form':book_form})
def book_delete (request, pk=None):
    Book.objects.filter(pk=pk).delete()
    return redirect ('/books/')
        