from rest_framework.decorators import api_view
from rest_framework.response import Response
from home.models import Person
from home.serializers import LoginSerializer, PeopleSerializer, RegisterSerializer
from rest_framework.views import APIView
from rest_framework import viewsets
from rest_framework import status
from rest_framework.decorators import action
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication, BasicAuthentication
from django.core.paginator import Paginator


class LoginAPI(APIView):
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if not serializer.is_valid():
            return Response({'message': 'Invalid data', 'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
        
        user = authenticate(username=serializer.validated_data['username'], password=serializer.validated_data['password'])
        if not user:
            return Response({'message': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)
        token, created = Token.objects.get_or_create(user=user)
        return Response({'message': 'Login successful', 'data': serializer.data, 'token': token.key}, status=status.HTTP_200_OK)

class RegisterAPI(APIView):
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if not serializer.is_valid():
            return Response({'message': 'Invalid data', 'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
        serializer.save()
        return Response({'message': 'User registered successfully', 'data': serializer.data}, status=status.HTTP_201_CREATED)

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
# is method se hme likhna nhi padta hn ki GET hn ki POST hn ki PUT hn ki DELETE hn ki PATCH hn ye auto detect krke chalne lagta hn aur response deta hn aur work krta hn 

class PersonAPI(APIView):

    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def get(self, request):

        try:

            objs = Person.objects.all()

            page = int(request.GET.get('page', 1))
            page_size = int(request.GET.get('page_size', 2))

            paginator = Paginator(objs, page_size)

            serializer = PeopleSerializer(
                paginator.page(page),
                many=True
            )

            return Response({
                'status': 200,
                'page': page,
                'total_pages': paginator.num_pages,
                'total_data': paginator.count,
                'data': serializer.data
            })

        except Exception as e:

            return Response(
                {
                    'message': 'Invalid page or page size',
                    'error': str(e)
                },
                status=status.HTTP_400_BAD_REQUEST
            )

    def delete(self, request):

        return Response({
            'message': 'This is a DELETE request'
        })

    def patch(self, request):

        return Response({
            'message': 'This is a PATCH request'
        })

    def post(self, request):

        return Response({
            'message': 'This is a POST request'
        })      
    
    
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
        
class PeopleViewSet(viewsets.ModelViewSet):
    serializer_class = PeopleSerializer
    queryset = Person.objects.all()
    http_method_names = ['get', 'post']
    def list(self, request):
        search_query = request.GET.get('search')
        queryset = self.get_queryset() 
        if search_query:
            queryset = queryset.filter(name__startswith=search_query)
        serializer = PeopleSerializer(queryset, many=True)
        return Response({'status': 200, 'data': serializer.data},status=status.HTTP_204_NO_CONTENT)
    
    
    @action(detail=False, methods=['post'])
    def send_email(self, request):   
        return Response({'message': 'Email sent successfully'})