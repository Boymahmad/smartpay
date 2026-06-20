from django.shortcuts import render, redirect
from .forms import TransactionForm
from .models import Transaction
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

@login_required(login_url='login')
def home(request):
    form = TransactionForm()
    user = request.user

    transactions = Transaction.objects.filter(user=user).order_by('-date')

    context = {
        "form": form,
        "transactions": transactions
    }

    return render(request, "index.html", context)



@login_required(login_url='login')
def add(request):
    user_id = request.user
    form = TransactionForm(request.POST)
    if form.is_valid():
        transactions = form.save(commit=False)
        transactions.user = user_id
        transactions.save()
        return redirect("home")
    else:
        return render(request, "index.html",
                      context={"form": form})

@login_required(login_url='login')
def delete(request, pk):
    user_id = request.user
    object = Transaction.objects.get(pk = pk)
    if user_id == object.user:
        object.delete()
        return redirect("home")
    else:
        return redirect("notfount")


@login_required(login_url='login')
def update(request, pk):
    trn = Transaction.objects.get(pk = pk)
    if request.method == "POST":
        all_data = request.POST
        amount = all_data.get("amount")
        comment = all_data.get("comment")
        status = all_data.get("status")
        #das = datetime.strptime(date_string, "%Y-%m-%d")
        trn.amount = amount
        trn.status = status
        trn.comment = comment
        trn.save()
        return redirect("home")


def reg(request):
    if request.method == "GET":
        form = UserCreationForm()
        return render(request, "reg.html", {"form": form})

    elif request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            if user is not None:
                return redirect("login")
        return render(request, "reg.html", {"form": form})


def re_login(request):
    if request.method == "GET":
        form = AuthenticationForm()
        return render(request, "login.html",  context={"form": form})
    elif request.method == "POST":
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            kalid = form.cleaned_data.get("username")
            sirkalima = form.cleaned_data.get("password")
            user = authenticate(username = kalid, password = sirkalima)
            if user is not None:
                login(request, user)
                return redirect("home")
        else:
            form1 = AuthenticationForm()
            return render(request, "login.html", context={"form": form1})

def logout2(request):
    logout(request)
    return redirect("home")



def notfound(request):
    return render(request, "404.html")