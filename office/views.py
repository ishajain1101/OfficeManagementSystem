from django.shortcuts import render,redirect
from empdetails.models import Employee
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

def user_login(request):
    data = {}
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('pswrd')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')  # use named URL
        else:
            data['msg'] = "Invalid Credentials"
    return render(request, 'login.html', data)


@login_required
def dashboard(request):
    obj=Employee.objects.all()
    data={
        'emp':obj
        }
    return render(request,"dashboard.html",data)

def user_logout(request):
    logout(request)
    return redirect('/login/')

def signup(request):
    data = {}
    if request.method == 'POST':
        try:
            username = request.POST.get('username')
            password = request.POST.get('pswrd')
            from django.contrib.auth.models import User
            user = User.objects.create_user(username=username, password=password)
            user.save()
            data['msg'] = "User created successfully. Please Login."
            return redirect('login')
        except Exception as e:
            print(e)
            data['msg'] = "Failed to create user. Please try again."
    return render(request, 'signup.html', data)

def add_employee(request):
    data={}
    try:
        if request.method=="POST":
            empid = request.POST.get('empid')
            name = request.POST.get('name')
            email = request.POST.get('email')
            desg = request.POST.get('desg')
            phone = request.POST.get('ph')
            offadd = request.POST.get('offadd')
            sal = request.POST.get('sal')
            doj = request.POST.get('doj')

            obj=Employee(
                empid=empid,
                name=name,
                email=email,
                desg=desg,
                phone=phone,
                office_address=offadd,
                sal=sal,
                doj=doj
            )
            obj.save()

            return redirect ('/dash/')
        
    except Exception as e:
        print(e)
        data['msg'] = "Failed to add employee. Please try again"
    return render(request,"add.html",data)

def delete_employee(request,empid):
    try:
        emp = Employee.objects.get(empid = empid)
        emp.delete()
        return redirect('/dash/')
    except Employee.DoesNotExist:
        pass
    return redirect('/dash/')

def update_employee(request,empid):
    data={}
    try:
        emp=Employee.objects.get(empid=empid)
        if request.method=="POST":
            emp.name = request.POST.get('name')
            emp.email = request.POST.get('email')
            emp.desg = request.POST.get('desg')
            emp.phone = request.POST.get('ph')
            emp.office_address = request.POST.get('offadd')
            emp.sal = request.POST.get('sal')
            emp.doj = request.POST.get('doj')

            emp.save()
            return redirect('/dash/')
        data['emp'] = emp
    except Employee.DoesNotExist:
        return redirect('/dash/')
    return render(request,"update.html",data)

def search_employee(request):
    data = {}
    if request.method == "POST":
        empid = request.POST.get('searchid')
        emp = Employee.objects.filter(empid=empid)
        if emp.exists():
            data['emp'] = emp
        else:
            data['msg'] = "Employee not found."
    return render(request, "search.html", data)
