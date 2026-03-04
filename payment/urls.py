from django.urls import path
from payment import views

urlpatterns = [
    path('credit/', views.credit),
    path('wallet/', views.accountbalance),
    path('debit/', views.debit)
]
