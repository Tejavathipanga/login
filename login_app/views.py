from django.shortcuts import render
from django.http import HttpResponse

import regex as re

def log1(a,name,password):

    a1=re.fullmatch('^[A-Z][a-z]{4,15}$',name)

    a2=re.fullmatch('[A-Z]{1}[a-z]{3}[@]\d{4}',password)

    if a1:
        a.session['name'] =name

        if a2:

            

            a.session['password'] = password

            return HttpResponse('''<h1 style="color:green;">Registered successfully</h1>''') 
        else:
            return HttpResponse("<h1 style='color:red;'>inalid password</h1>")

    else:
        return HttpResponse("<h1 style='color:red;'>Inalid name</h1>")

def log2(a,name,password):
            l_name=a.session.get("name")
            l_password=a.session.get("password")
            if name==l_name and password==l_password:
    
                return HttpResponse("<h1 style='color:green;'>login successfully</h1>")
            else:
                return HttpResponse("<h1 style='color:red;'>Enter correct password and name</h1>")
    

# Create your views here.
