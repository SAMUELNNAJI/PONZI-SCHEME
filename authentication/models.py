from django.conf import settings
from django.db import models


class Profile(models.Model):
    """Extra account details beyond Django's built-in User."""

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='profile',
    )
    phone = models.CharField(max_length=20, blank=True)
    referral_code = models.CharField(max_length=20, blank=True, unique=True)
    referred_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='referrals',
        )
    referral_balance = models.DecimalField(
        max_digits=12, decimal_places=2, default=0,
        help_text='Commission earned from referred users.',
    )
    assigned_balance = models.DecimalField(
        max_digits=12, decimal_places=2, default=0,
        help_text='Balance manually assigned to this user by an administrator.',
    )
    # Notification preferences
    notif_email = models.BooleanField(default=True, help_text='Email notifications for deposits/withdrawals.')
    notif_roi = models.BooleanField(default=True, help_text='Daily ROI credit alerts.')
    notif_referral = models.BooleanField(default=True, help_text='Referral commission alerts.')
    # Display preferences
    currency = models.CharField(max_length=10, default='USD')
    language = models.CharField(max_length=10, default='en')
    created_at = models.DateTimeField(auto_now_add=True)

    def referred_by_ref_code(self):
        """Return the referral_code of the user who referred this one (or '')."""
        if self.referred_by_id:
            try:
                return self.referred_by.profile.referral_code or ''
            except Profile.DoesNotExist:
                return ''
        return ''

    def save(self, *args, **kwargs):
        if not self.referral_code:
            self.referral_code = self.generate_referral_code()
        super().save(*args, **kwargs)

    @classmethod
    def generate_referral_code(cls):
        import secrets

        while True:
            code = 'PW-' + secrets.token_hex(4).upper()
            if not cls.objects.filter(referral_code=code).exists():
                return code

    def __str__(self):
        return f"Profile of {self.user.email or self.user.username}"


class PendingRegistration(models.Model):
    """Registration details held until the associated PayPal order is paid."""

    STATUS = [('pending', 'Pending'), ('completed', 'Completed'), ('cancelled', 'Cancelled')]
    paypal_order_id = models.CharField(max_length=64, unique=True)
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    password_hash = models.CharField(max_length=128)
    referral_code = models.CharField(max_length=20, blank=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=10, choices=STATUS, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
