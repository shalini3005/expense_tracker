from django.shortcuts import render,redirect
from django.http import HttpResponse
from .forms import ExpenseForm
from .models import Expense
from django.db.models import Sum
import datetime
def index(request):
    if request.method == "POST":
        expense = ExpenseForm(request.POST)
        if expense.is_valid():
            expense.save()
    expenses = Expense.objects.all()
    total_expenses = expenses.aggregate(Sum("amount"))['amount__sum']
    expense_form = ExpenseForm()

    last_year = datetime.date.today()-datetime.timedelta(days=365)
    data = Expense.objects.filter(date__gt = last_year)
    yearly_sum = data.aggregate(Sum("amount"))['amount__sum']

    last_month = datetime.date.today()-datetime.timedelta(days=30)
    data = Expense.objects.filter(date__gt = last_month)
    monthly_sum = data.aggregate(Sum("amount"))['amount__sum']

    last_week = datetime.date.today()-datetime.timedelta(days=7)
    data = Expense.objects.filter(date__gt = last_week)
    weekly_sum = data.aggregate(Sum("amount"))['amount__sum']

    daily_sum = Expense.objects.filter().values('date').order_by('date').annotate(sum=Sum('amount'))
    
    category_sum = Expense.objects.filter().values('category').order_by('category').annotate(sum=Sum('amount'))
    
    return render(request,'myapp/index.html',{'expense_form':expense_form,'expenses':expenses,'total_expenses':total_expenses,'yearly_sum':yearly_sum,'monthly_sum':monthly_sum,'weekly_sum':weekly_sum,'daily_sum':daily_sum,'category_sum':category_sum})
    
def edit(request,id):
    expense_id = Expense.objects.get(id=id)
    if request.method=="POST":
        expense = ExpenseForm(request.POST,instance=expense_id)
        if expense.is_valid():
            expense.save()
            return redirect('index')
    expense_form = ExpenseForm(instance = expense_id)
    return render(request,'myapp/edit.html',{'expense_form':expense_form})

def delete(request,id):
    if request.method == "POST":
        expense_id = Expense.objects.get(id=id)
        expense_id.delete()
    return redirect('index')