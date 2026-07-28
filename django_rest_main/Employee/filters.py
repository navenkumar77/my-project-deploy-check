from dataclasses import field

import django_filters
from .models import EmployeeModel

class FilterEmployee(django_filters.FilterSet):

  name=django_filters.CharFilter(field_name='name',lookup_expr="iexact")

  class Meta:
        model=EmployeeModel
        fields=['name']