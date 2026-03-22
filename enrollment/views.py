from rest_framework.views import APIView
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .serializers import StudentSerializer
from .models import Student


class StudentListView(APIView):
    def get(self, request, student_id=None):
        if student_id:
            student = get_object_or_404(Student, id=student_id)
            serializer = StudentSerializer(student)
            return Response(serializer.data)

        students = Student.objects.all()
        if students.count() == 0:
            return Response({"message": "No students found."})
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
    
    def put(self, request, student_id=None):
        student = get_object_or_404(Student, id=student_id)
        serializer = StudentSerializer(student, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)
    
    def delete(self, request, student_id=None):
        student = get_object_or_404(Student, id=student_id)
        student.delete()
        return Response(status=204)