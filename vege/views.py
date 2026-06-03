from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import *

def receipes(request):

    if request.method == 'POST':
        receipe_name = request.POST.get('receipe_name')
        receipe_description = request.POST.get('receipe_description')
        receipe_image = request.FILES.get('receipe_image')

        Receipe.objects.create(
            receipe_name=receipe_name,
            receipe_description=receipe_description,
            receipe_image=receipe_image
        )

        return redirect('/r/')
    queryset = Receipe.objects.all()
    context ={'receipes':queryset}
    
    
    return render(request, 're.html', context)

def delete_receipe(request, id):
    try:
        receipe = Receipe.objects.get(id=id)
        receipe.delete()
        return redirect('/r/')
    except Receipe.DoesNotExist:
        return HttpResponse("Receipe not found", status=404)


def link(request):
    print("receipe")
    return render(request, 'link.html')
