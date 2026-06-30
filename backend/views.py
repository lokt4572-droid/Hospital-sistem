from django.shortcuts import render, redirect
from .models import Patient
from .forms import PatientForms
from django.views.generic import DetailView, UpdateView, DeleteView


class PatientUpdateViews(UpdateView):
    model = Patient
    template_name = 'backend/backend_registration.html'

    form_class = PatientForms




class PatientView(DetailView):
    model = Patient
    template_name = 'backend/details_view.html'
    context_object_name = 'patient' 

class PatientDeletetViews(DeleteView):
    model = Patient
    success_url = '/backend/'
    template_name = 'backend/delete_view.html'
    context_object_name = 'patient' 
     

    
    
    

def home1(request):
    backend = Patient.objects.all()
    return render(request, 'backend/backend_main.html', { 
        "backend": backend
     })

def registration(request):

    error = ''
    if request.method == 'POST':
        form = PatientForms(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home1')

        else:
            error = "you writed something incorectly, please try again"
    


    form = PatientForms()
    data = {
        "form": form,
        "title": "Please write your datas",
        "error": error
    }
    return render(request, 'backend/backend_registration.html', data)




        
    
    
        
        