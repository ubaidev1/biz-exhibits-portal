from django.core.exceptions import BadRequest

from v1.users.db_actions.stripe import StripeActions


class PaymentServices:
    @staticmethod
    def validate_data(data):
        exp_month = data.get("exp_month")
        if len(exp_month) != 2:
            raise BadRequest("Expiry Month should contain two digits!")
        exp_month = int(exp_month.strip())
        if exp_month > 12:
            raise BadRequest("Please enter a valid month value!")

        exp_year = data.get("exp_year")
        if len(exp_year) != 2:
            raise BadRequest("Expiry Year should contain two digits!")

        cvc = data.get("cvc")
        if not (len(cvc) in [3, 4]):
            raise BadRequest("CVC should be either 3 digits or 4 digits!")

        return {
            "name": data.get("name").strip(),
            "card_number": data.get("card_number").strip(),
            "exp_month": exp_month,
            "exp_year": int(exp_year.strip()),
            "cvc": cvc.strip(),
            "postal_code": data.get("postal_code").strip(),
        }

    @staticmethod
    def create_payment(request):
        user = request.user
        email = user.email

        if user.subscribed:
            raise BadRequest("User Already Subscribed!")

        customer_id = StripeActions.retrieve_customer_id(email)
        if not customer_id:
            customer_id = StripeActions.create_customer(email, user.full_name)

        data = PaymentServices.validate_data(request.POST)
        payment_id = StripeActions.create_payment_method(email, data)
        payment_id = StripeActions.create_setup_intent(customer_id, payment_id)
        StripeActions.create_subscription(user, customer_id, payment_id)
