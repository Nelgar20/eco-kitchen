from .premium import user_is_premium


def membership(request):
    return {'is_premium': user_is_premium(request.user)}
