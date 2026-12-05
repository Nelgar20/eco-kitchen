from django.shortcuts import render


def premium_plans(request):
    return render(request, 'memberships/premium_plans.html')