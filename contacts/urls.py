from django.urls import path
from contacts.views import Hello, Goodbye, Hi, ContactList, ContactCreate, ContactDetail, ContactDelete, ContactUpdate

urlpatterns = [
    path('', Hello.as_view()),
    path('Goodbye/', Goodbye.as_view()),
    path('hi/', Hi.as_view()),
    path('contacts/', ContactList.as_view()),
    path('contacts/create/', ContactCreate.as_view()),
    path('contacts/<int:pk>/',ContactDetail.as_view()),
    path('contacts/<int:pk>/delete/', ContactDelete.as_view()),
    path('contacts/<int:pk>/update/', ContactUpdate.as_view()),
]