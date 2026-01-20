from django.urls import path
from contacts.views import Hello, Goodbye, Hi, TestSerializer


urlpatterns = [
    path('', Hello.as_view()),
    path('Goodbye/', Goodbye.as_view()),
    path('hi/', Hi.as_view()),
    path('test-serializer/', TestSerializer.as_view()),

]