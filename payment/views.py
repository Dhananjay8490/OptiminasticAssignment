from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from payment.models import Account
from payment.serializers import AccountSerializer
 # Create your views here.

@api_view(['POST'])  #creating account 
def credit(request):
    try:
        Account.objects.create(
        balance = request.data.get('balance')
        ).save()
        return Response({"message":"Payment recived "})
    except Exception as e:
        return Response({'detail': str(e)}, status= 400)
    
@api_view(['PUT']) # update the account details
def debit(request):
    accountid = request.data.get('accountid')
    balance = request.data.get('balance')
    account = Account.objects.get(id=accountid)
    account.balance = balance
    account.save()
    return Response({"message":" updated successfully"})


@api_view(['GET'])   #get details of client account
def accountbalance(request):
    data = Account.objects.all()
    serializer = AccountSerializer(data, many= True)
    return Response(serializer.data)

