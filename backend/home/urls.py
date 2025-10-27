from django.urls import path
from . import views

urlpatterns = [
    path('contact/', views.contact_us, name='contact_us'),
    path('book-demo/', views.book_demo, name='book_demo'),
    path('payment/', views.save_payment, name='save_payment'),
    path('payments/', views.get_payments, name='get_payments'),
]
