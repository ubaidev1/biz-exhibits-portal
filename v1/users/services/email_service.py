from django.conf import settings
from django.core.exceptions import BadRequest
from django.core.mail import send_mail
from django.template.loader import render_to_string


class EmailServices:
    """
    Email service to send email verification link to the user
    """

    @staticmethod
    def send_email_to_client(user, email, verification_link, template_name='emails/email_message.html',
                             subject="Email Verification Link"):
        """
        Send email to a client with dynamic content.
        """
        kwargs = {
            'first_name': user.first_name,
            'last_name': user.last_name,
            'verification_link': verification_link
        }
        message = render_to_string(template_name, kwargs)

        from_email = settings.EMAIL_HOST_USER
        recipient_list = [email]

        try:
            send_mail(subject, message, from_email, recipient_list, html_message=message)
        except Exception as e:
            raise BadRequest('Email is not sent')
