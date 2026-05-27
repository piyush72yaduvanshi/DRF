from rest_framework.decorators import api_view
from rest_framework.response import Response
from home.models import Person
from home.serializers import LoginSerializer, PeopleSerializer
from rest_framework.views import APIView

@api_view(['GET', 'POST'])
def index(request):
    courses = {
        'course_name': 'python',
        'learn':['flask', 'django', 'fastapi','tornado'],
        'course_duration':'2 months',
        'course_price': 1000,
    }
    if request.method == 'GET':
        print(request.GET.get('name'))
        print("You are in GET method")
        return Response(courses)
    elif request.method == 'POST':
        data = request.data
        print("You are in POST method")
        return Response(data['name'])
    else:
        data = request.data
        print(data)
        json_data = {
            'message': 'This is a response from the server',
            'data': data,
            'status': 200,
            'method': request.method,
        }
    return Response(json_data)

class PersonAPI(APIView):
    def get(self,request):
        return Response({'message': 'This is a GET request'})
    def post(self,request):
        return Response({'message': 'This is a POST request'})
    def put(self,request):
        return Response({'message': 'This is a PUT request'})
    def delete(self,request):
        return Response({'message': 'This is a DELETE request'})
    def patch(self,request):
        return Response({'message': 'This is a PATCH request'})
        
    
    
@api_view(['POST'])
def login(request):
    serializer = LoginSerializer(data=request.data)
    if serializer.is_valid():
        data = serializer.validated_data
        # Perform login logic here
        return Response({'message': 'Login successful', 'data': data})
    else:
        return Response(serializer.errors, status=400)


@api_view(['GET', 'POST', 'PUT', 'DELETE', 'PATCH'])
def person(request):
    if request.method == 'GET':
        objs = Person.objects.all()
        serializer = PeopleSerializer(objs, many=True)
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer = PeopleSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors)
    elif request.method == 'PUT':
        id = request.data.get('id')
        obj = Person.objects.get(id=id)
        serializer = PeopleSerializer(obj, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors)
    elif request.method == 'DELETE':
        id = request.data.get('id')
        obj = Person.objects.get(id=id)
        obj.delete()
        return Response({'message': 'Person deleted successfully'})
    elif request.method == 'PATCH':
        id = request.data.get('id')
        obj = Person.objects.get(id=id)
        serializer = PeopleSerializer(obj, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors)