from django import forms


class CheckoutForm(forms.Form):
    PAYMENT_METHOD_CHOICES = [
        ("COD", "Cash On Delivery (COD)"),
        ("UPI", "UPI / Google Pay / PhonePe"),
    ]

    full_name = forms.CharField(
        label="Full Name",
        max_length=100,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Your full name",
            }
        ),
    )
    phone = forms.CharField(
        label="Mobile Number",
        max_length=15,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "10-digit mobile number",
            }
        ),
    )
    address = forms.CharField(
        label="Full Address",
        widget=forms.Textarea(
            attrs={
                "class": "form-control",
                "rows": 3,
                "placeholder": "House no, street, area",
            }
        ),
    )
    city = forms.CharField(
        label="City",
        max_length=100,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "City",
            }
        ),
    )
    pincode = forms.CharField(
        label="Pincode",
        max_length=10,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Pincode",
            }
        ),
    )
    payment_method = forms.ChoiceField(
        label="Payment Method",
        choices=PAYMENT_METHOD_CHOICES,
        widget=forms.RadioSelect(),
    )
    upi_reference = forms.CharField(
        label="UPI Transaction Reference (optional)",
        max_length=100,
        required=False,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "UPI reference ID if already paid",
            }
        ),
    )
