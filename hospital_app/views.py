from django.shortcuts import render





def about(request):
    data = {
        'about': 'about me'
    }
    return render(request, 'hospital_app/hospital_about.html', data)

def test(request):
    data={
        'volue': ["hello", "bybyby", "goodmorning"]

    }
    
    return render(request, 'hospital_app/test.html', data)


