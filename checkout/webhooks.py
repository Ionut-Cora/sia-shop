import stripe
from django.conf import settings
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from .webhook_handler import StripeWH_Handler


@csrf_exempt
@require_POST
def webhook(request):
    """Handle incoming Stripe webhook requests."""

    payload = request.body
    sig_header = request.META.get('HTTP_STRIPE_SIGNATURE')

    if not sig_header:
        return HttpResponse(status=400)

    wh_secret = settings.STRIPE_WH_SECRET

    if not wh_secret:
        return HttpResponse(status=503)

    try:
        event = stripe.Webhook.construct_event(
            payload,
            sig_header,
            wh_secret,
        )

    except ValueError:
        return HttpResponse(status=400)

    except stripe.SignatureVerificationError:
        return HttpResponse(status=400)

    handler = StripeWH_Handler(request)
    event_map = {
        'payment_intent.succeeded':
            handler.handle_payment_intent_succeeded,
        'payment_intent.payment_failed':
            handler.handle_payment_intent_payment_failed,
    }
    event_type = event['type']
    event_handler = event_map.get(
        event_type,
        handler.handle_event,
    )
    response = event_handler(event)

    return response