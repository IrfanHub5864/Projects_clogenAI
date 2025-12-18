from rest_framework.views import APIView
from rest_framework.response import Response

from rest_framework.viewsets import ModelViewSet
from rest_framework.filters import SearchFilter
from .models import Course, Student
from .serializers import CourseSerializer, StudentSerializer
class HelloAPIView(APIView):
    def get(self, request):
        return Response({
            "message": "Welcome to the API"
        })

class CourseViewSet(ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    filter_backends = [SearchFilter]
    search_fields = ['name']   # search by course name
class StudentViewSet(ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    filter_backends = [SearchFilter]
    search_fields = ['name', 'email']
