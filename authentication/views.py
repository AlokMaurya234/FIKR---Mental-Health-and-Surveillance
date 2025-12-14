from django.shortcuts import redirect, render
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from twilio.rest import Client

import joblib

# Create your views here.
def home(request):
    # return render(request,"authentication/landing.html");
    return render(request,"authentication/index.html");

def signup(request):
    if request.method == "POST":
        username = request.POST["username"]
        fname = request.POST['fname']
        email = request.POST['Email']
        pass1 = request.POST['password1']
        pass2 = request.POST['password2']
        phone = request.POST['phone']

        # Create the user without the 'lname' field
        myuser = User.objects.create_user(username, email, pass1)

        # Set other user attributes
        myuser.first_name = fname
        myuser.phone_num = phone

        myuser.save()
        messages.success(request, "Your account was created successfully")

        return redirect('signin')

    return render(request, "authentication/signup.html")



    return render(request,"authentication/signup.html");

def  signin(request):
    if request.method=="POST":
        username = request.POST["username"];
        pass1=request.POST['password1']

        user=authenticate(username=username,password=pass1)

        if user is not None:
            login(request,user)
            fname=user.first_name
            return render(request,"authentication/welcome.html",{'fname':fname})
        else:
            messages.error(request,"Invalid username and password")
            return redirect('home')


    return render (request,'authentication/signin.html');

def signout(request):
    logout(request)
    messages.success(request,"Logged Out Successfully")
    return redirect('home')


def survey(request):
     return render (request,'authentication/survey.html');

def result(request):
    cls = joblib.load('finalized_model.sav')
    data = request.POST
    lis = []
    lis.append(data['g'])
    lis.append(data['a'])
    lis.append(data['A'])
    lis.append(data['B'])
    lis.append(data['C'])
    lis.append(data['D'])
    lis.append(data['E'])
    lis.append(data['F'])
    lis.append(data['G'])
    lis.append(data['H'])
    lis.append(data['I'])
    lis.append(data['J'])
    lis.append(data['K'])
    lis.append(data['L'])
    lis.append(data['M'])
    lis.append(data['N'])
    lis.append(data['O'])
    lis.append(data['P'])
    lis.append(data['Q'])
    lis.append(data['R'])
    lis.append(data['S'])
    lis.append(data['T'])
    lis.append(data['U'])
    lis.append(data['V'])

    # print(lis)

    newlis = []
    for x in lis:
        if x=="Male":
            x=0
            newlis.append(x)
        elif x=="Female":
            x=1
            newlis.append(x)
        elif x=="Prefer not to say":
            x=2
            newlis.append(x)
        elif x=="Less than 18":
            x=0
            newlis.append(x)
        elif x=="18-30":
            x=1
            newlis.append(x)
        elif x=="More than 30":
            x=2
            newlis.append(x) 
        elif x=="Yes":
            x=2
            newlis.append(x)
        elif x=="Sometimes":
            x=1
            newlis.append(x)
        elif x=="No":
            x=0
            newlis.append(x)

    # print(newlis)

    ans = cls.predict([newlis])
    # print('Answer:------>>>>>>>',ans)
    # print(type(ans)) 
    if(ans[0]=='Stressed'):
      notify()
    return render(request, "authentication/result.html",{'ans': ans})

def notify():
   

    client = Client(account_sid, auth_token)

    try:
        message = client.messages.create(
            body="Your child is suffering from mental stress please try to consuel them",
            from_=twilio_number,
            to=target_number
        )
        print("Message SID:", message.sid)  # Print the message SID for reference
        print("Message Status:", message.status)  # Print the message status

        return HttpResponse("Message sent successfully.")
    except Exception as e:
        print("Error:", str(e))
        return HttpResponse("Error sending message: " + str(e))


def blog(request):

    if request.method=="POST":
        text=request.POST['dailyblog']
        file_name = 'read.txt'
        with open(file_name, 'w') as file:
            file.write(text)
         


    return render(request,"authentication/blog.html")


    

