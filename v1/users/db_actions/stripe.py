import stripe
from django.conf import settings
from django.core.exceptions import BadRequest

stripe.api_key = settings.STRIPE_KEY

CURRENCY_SIGN = {'USD': '$',
                 'EUR': '€',
                 'CRC': '₡',
                 'GBP': '£',
                 'ILS': '₪',
                 'INR': '₹',
                 'JPY': '¥',
                 'KRW': '₩',
                 'NGN': '₦',
                 'PHP': '₱',
                 'PLN': 'zł',
                 'PYG': '₲',
                 'THB': '฿',
                 'UAH': '₴',
                 'VND': '₫',
                 }


class StripeActions:

    @staticmethod
    def create_customer(email, name):
        try:
            customer = stripe.Customer.create(
                email=email,
                name=name
            )
            return customer["id"]
        except Exception as ex:
            raise BadRequest(str(ex))

    @staticmethod
    def check_customer(email):
        customer_id = StripeActions.retrieve_customer_id(email)
        if customer_id is None:
            raise BadRequest("Customer Does not Exists!")
        return customer_id

    @staticmethod
    def retrieve_customer_id(email):
        try:
            customer = stripe.Customer.list(email=email)
            if customer.data:
                return customer.data[0]["id"]
            return
        except Exception as ex:
            raise BadRequest(str(ex))

    @staticmethod
    def create_payment_method(email, data):
        try:
            payment_method = stripe.PaymentMethod.create(
                type="card",
                card={
                    "number": data.get("card_number"),
                    "exp_month": data.get("exp_month"),
                    "exp_year": data.get("exp_year"),
                    "cvc": data.get("cvc"),
                },
                billing_details={
                    "name": data.get("name"),
                    "email": email,
                    "address": {
                        "postal_code": data.get("postal_code"),
                    },
                }
            )
            return payment_method["id"]
        except Exception as ex:
            raise BadRequest(str(ex))

    @staticmethod
    def check_duplicate_card(customer_id, payment_id):
        """
        check if the upcoming card already exists
        if yes then return the already existed ones payment_id
        otherwise return the received one
        """
        try:
            _payment = stripe.PaymentMethod.retrieve(payment_id)
            payments = stripe.PaymentMethod.list(
                customer=customer_id,
                type="card",
            )["data"]

            for payment in payments:
                if payment.card.fingerprint == _payment.card.fingerprint:
                    return payment["id"]
            return _payment["id"]

        except Exception as ex:
            raise BadRequest(str(ex))

    @staticmethod
    def create_setup_intent(customer_id, payment_id):
        """
        Attach a payment method to a customer and set it as customer's default payment
        method if scholarship key in None
        """
        try:
            payment_id = StripeActions.check_duplicate_card(customer_id, payment_id)
            setup_intent = stripe.SetupIntent.create(
                payment_method_types=["card"],
                customer=customer_id,
                payment_method=payment_id,
                confirm=True,
            )

            if not setup_intent['status'] == 'succeeded':
                raise BadRequest(f"Your request has failed. Status: {setup_intent['status']}")

            stripe.Customer.modify(
                customer_id,
                invoice_settings={
                    "default_payment_method": payment_id,
                },
            )
            return payment_id
        except Exception as ex:
            raise BadRequest(str(ex))

    @staticmethod
    def retrieve_price(product_id):
        try:
            price_resp = stripe.Price.list(product=product_id, active=True)
            return price_resp["data"][0]
        except Exception as ex:
            raise BadRequest(str(ex))

    @staticmethod
    def create_subscription(user, customer_id, payment_id):
        try:
            price = StripeActions.retrieve_price(settings.PRODUCT_KEY)
            payment_intent = stripe.PaymentIntent.create(
                customer=customer_id,
                amount=price['unit_amount'],
                currency=price['currency'],
                payment_method=payment_id,
                confirm=True,
                payment_method_types=["card"],
                statement_descriptor='lifetime payment',
                description='Lifetime Payment',
                metadata={
                    'type': 'lifetime payment',
                    'plan': settings.PRODUCT_KEY,
                    'price': price['id']
                }
            )
            # return payment_intent
            if not payment_intent['status'] == 'succeeded':
                raise BadRequest(f"Your Payment request has failed, Payment Status: {payment_intent['status']}")

            user.subscribed = True
            user.product_name = stripe.Product.retrieve("prod_QEKZeSEuh8s04t")["name"]
            user.price = CURRENCY_SIGN[price.get('currency').upper()] + str(
                price.get('unit_amount') / 100) + "/Lifetime"
            user.save()
        except Exception as ex:
            raise BadRequest(str(ex))
