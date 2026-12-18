from rest_framework import viewsets
from .models import Employee, Department
from .serializers import EmployeeSerializer, DepartmentSerializer


class EmployeeViewSet(viewsets.ModelViewSet):
    # select_related("department") убирает N+1: название отдела берётся тем же
    # запросом, а не отдельным SELECT на каждого сотрудника в списке.
    queryset = Employee.objects.select_related("department")
    serializer_class = EmployeeSerializer


class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
