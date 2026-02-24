from django.urls import path
from suleapp import views

urlpatterns=[
   path('',views.home,name='my_home'),
   path('about/',views.about,name='my_about'),
   path('contact/',views.contact,name='my_contact'),
   path('direction/',views.direction,name='my_direction')



   
]