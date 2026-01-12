from django.shortcuts import render
from .models import CarSale
from django.db.models import Sum
def dashboard(request):
    total_sales = CarSale.objects.aggregate(Sum('quantity'))['quantity__sum'] or 0
    total_revenue = sum(i.price*i.quantity for i in CarSale.objects.all())
    brand_data = CarSale.objects.values('brand').annotate(total=Sum('quantity'))
    return render(request,'dashboard.html',{'total_sales':total_sales,'total_revenue':total_revenue,'brand_data':brand_data})
