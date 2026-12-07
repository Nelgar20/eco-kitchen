from .models import Membership
from .premium import PREMIUM_STATUS, BILLING_ISSUE_STATUS


def membership(request):
    status = ''
    
    if request.user.is_authenticated:
        member = Membership.objects.filter(user=request.user).first()
        status = member.status if member else ''
        
    return {
        'is_premium': status in PREMIUM_STATUS,
        'billing_issue': status in BILLING_ISSUE_STATUS,
    }
