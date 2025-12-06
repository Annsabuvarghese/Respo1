from django.urls import path
from.import views
from django.conf import settings #settings → to access MEDIA_URL and MEDIA_ROOT
from django.conf.urls.static import static #static → helper to serve media files during development.


urlpatterns=[
    path('',views.FnForm,name='Form'),
    path('Upload/', views.upload_view, name='Upload'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) 
