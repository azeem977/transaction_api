from django.urls import path
from . import views

urlpatterns = [
    path('', views.transactions_page, name="home"), 
    path("api/get-transactions/", views.get_transactions, name="get_transactions"),
    path("api/add-transaction/", views.add_transaction, name="add_transaction"),
    path("api/delete-transaction/<int:id>/", views.delete_transaction, name="delete_transaction"),
    path("api/update-transaction/<int:id>/", views.update_transaction, name="update_transaction"),
]
