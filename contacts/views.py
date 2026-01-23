from rest_framework.views import APIView
from rest_framework.response import Response
from contacts.models import Contact
from .serializers import ContactSerializer
from django.shortcuts import get_object_or_404



class Hello(APIView):
    def get(self, request):
        return Response({'message': 'Hello World!'})

class Goodbye(APIView):
    def get(self, request):
        return Response({'message': 'Goodbye World!'})

class Hi(APIView):
    def get(self, request):
        return Response({'message': 'Emilbek!'
        'Contacts'
})

class ContactList(APIView):
    def get(self, request):
        contacts = Contact.objects.all()
        serializer = ContactSerializer(contacts, many=True)
        return Response(serializer.data)

class ContactCreate(APIView):
    def post(self, request):
        serializer = ContactSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)


class ContactDelete(APIView):
    def delete(self, request, pk):
        contact = get_object_or_404(Contact, id=pk)
        contact.delete()
        return Response({'deleted': True})



class ContactDetail(APIView):
    def get(self, request, pk):
        contact = Contact.objects.get(id=pk)
        serializer = ContactSerializer(contact)
        return Response(serializer.data)

class ContactUpdate(APIView):
    def put(self, request, pk):
        contact = get_object_or_404(Contact, id=pk)
        serializer = ContactSerializer(contact, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)