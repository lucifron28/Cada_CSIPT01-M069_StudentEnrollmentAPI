from rest_framework import serializers
from rest_framework.validators import UniqueValidator
from django.core.validators import EmailValidator
from .models import Student


class StudentSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(validators=[EmailValidator()])
    student_number = serializers.CharField(validators=[UniqueValidator(queryset=Student.objects.all())])
    class Meta:
        model = Student
        fields = '__all__'

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"
    
    def validate_age(self, value):
        if value < 0:
            raise serializers.ValidationError("Age must be a positive integer.")
        return value

    def validate_year_level(self, value):
        if value < 1 or value > 5:
            raise serializers.ValidationError("Year level must be between 1 and 5.")
        return value

    def validate_course(self, value):
        if not value:
            raise serializers.ValidationError("Course cannot be empty.")
        return value