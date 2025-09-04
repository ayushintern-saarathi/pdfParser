from django.urls import path
from . import views

urlpatterns = [
    path('form/', views.form_view, name='form_view'),
    path('search/', views.search_form, name='search_form'),
    path('fetch_data/', views.fetch_data, name='fetch_data'),
    #path('download-form/', views.download_filled_form_pdf, name='download_filled_form_pdf'),
]
