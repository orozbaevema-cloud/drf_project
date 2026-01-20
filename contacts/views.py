from rest_framework.views import APIView
from rest_framework.response import Response
from contacts.models import Contact
from .serializers import ContactSerializer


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

class TestSerializer(APIView):
    def get(self, request):
        contacts = Contact.objects.all()
        ser = ContactSerializer(contacts, many=True)
        return Response(ser.data)