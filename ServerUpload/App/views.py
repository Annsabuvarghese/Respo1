from django.shortcuts import render
from .forms import RegistrationForm
from django.conf import settings
import os 
from .forms import UploadForm

# Create your views here.
def FnForm(request):
    message=None
    flag=0
    if request.method=='POST':
        form=RegistrationForm(request.POST)
        if form.is_valid():
            print(form.cleaned_data)
            message="your form was subitted"
            flag=1
            form=RegistrationForm()
    else:
        form=RegistrationForm()
    return render(
        request,
        'Reg.html',
        {
            'form':form,
            'message':message,
            'flag':flag
        }
                      
    )
def upload_view(request):
    uploaded_file_url = None

    if request.method == 'POST':
        form = UploadForm(request.POST, request.FILES)
        if form.is_valid():
            f = form.cleaned_data['myfile'] 
            save_path = os.path.join(settings.MEDIA_ROOT, f.name) 
            with open(save_path,'wb+') as destination:
                for chunk in f.chunks():
                    destination.write(chunk)
        
            uploaded_file_url = settings.MEDIA_URL + f.name

    else:
        form = UploadForm()

    return render(request, 'Upload.html', {'form': form, 'uploaded_file_url': uploaded_file_url})