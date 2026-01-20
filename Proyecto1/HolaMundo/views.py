from contextlib import redirect_stderr
from django.shortcuts import render, redirect
from django.http import HttpResponse

from HolaMundo.models import Author, Book
from HolaMundo.forms import AutorForm  #Necesario para poder responder al cliente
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

