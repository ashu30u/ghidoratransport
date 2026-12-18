PICKUPWALA_HOSTS = {
    'pikupwala.com',
    'www.pikupwala.com',
    'pikup.wala.com',
}


class PickupwalaDomainMiddleware:
    """Route dedicated Pickupwala Radio domains directly to pickupwala.urls."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        host = request.get_host().split(':', 1)[0].lower()
        if host in PICKUPWALA_HOSTS:
            request.urlconf = 'ghidora_transport.pickupwala_urls'
        return self.get_response(request)
