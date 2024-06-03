from businesses.models import Business


class BusinessActions:

    @staticmethod
    def get_businesses():
        """
        return user all the business present in model
        """
        return Business.objects.all()
