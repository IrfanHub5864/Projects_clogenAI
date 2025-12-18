from rest_framework import serializers
from .models import Course, Student
class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['id', 'name', 'duration']
class StudentSerializer(serializers.ModelSerializer):
    course = CourseSerializer(read_only=True)

    class Meta:
        model = Student
        fields = ['id', 'name', 'age', 'email', 'course']
class StudentSerializer(serializers.ModelSerializer):
    course = CourseSerializer(read_only=True)

    class Meta:
        model = Student
        fields = ['id', 'name', 'age', 'email', 'course']

    def validate_age(self, value):
        if value <= 10:
            raise serializers.ValidationError("Age must be greater than 10")
        return value
