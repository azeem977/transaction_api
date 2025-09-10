from django.shortcuts import render
from .models import Transactions
from rest_framework.response import Response
from .serializers import TransactionsSerializer
from rest_framework.decorators import api_view
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
import json



 
def transactions_page(request):
    return render(request, 'expense/transactions.html')

@api_view(["GET"])
def get_transactions(request):
    queryset = Transactions.objects.all()
    serializer = TransactionsSerializer(queryset, many=True)
    return Response({"data": serializer.data})

@api_view(["POST"])
def add_transaction(request):
    serializer = TransactionsSerializer(data=request.data)
    print(request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "Transaction added successfully", "data": serializer.data})
    return Response(serializer.errors, status=400)

@api_view(["DELETE"])
def delete_transaction(request, id): 
    try:
        transaction = Transactions.objects.get(id=id)
        transaction.delete()
        return Response({"message": "Transaction deleted successfully"})
    except Transactions.DoesNotExist:
        return Response({"error": "Transaction not found"}, status=404)


@csrf_exempt
def update_transaction(request, id):
    if request.method == "PUT":
        try:
            data = json.loads(request.body)
            tx = Transactions.objects.get(id=id)
            tx.title = data.get("title", tx.title)
            tx.amount = data.get("amount", tx.amount)
            tx.transaction_type = data.get("transaction_type", tx.transaction_type)
            tx.save()
            return JsonResponse({"success": True, "data": {
                "id": tx.id,
                "title": tx.title,
                "amount": tx.amount,
                "transaction_type": tx.transaction_type
            }})
        except Transactions.DoesNotExist:
            return JsonResponse({"success": False, "error": "Transaction not found"}, status=404)
    return JsonResponse({"success": False, "error": "Invalid request"}, status=400)
