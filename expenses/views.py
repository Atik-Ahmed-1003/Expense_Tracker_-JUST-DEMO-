from rest_framework import viewsets
from .models import Expense
from .serializers import ExpenseSerializer

class ExpenseViewSet(viewsets.ModelViewSet):
    serializer_class = ExpenseSerializer

    def get_queryset(self):
        queryset = Expense.objects.all().order_by('-id')
        
        category = self.request.query_params.get('category')
        if category:
            queryset = queryset.filter(category=category.upper())
            
        return queryset
    