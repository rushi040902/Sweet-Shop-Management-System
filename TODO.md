# Add Fake/Simulated Payment System

## Tasks
- [x] Update PAYMENT_METHOD_CHOICES in sweets/models.py to include 'cod', 'upi_demo', 'card_demo'
- [x] Add processing functions for new payment methods in sweets/views.py (simulated success)
- [x] Update payment_view in sweets/views.py to handle new methods (COD should set status to 'pending', not 'paid')
- [x] Update templates/payment.html to include new payment options with appropriate icons
- [x] Run database migrations
- [x] Test new payment options
- [x] Remove googlepay, amazonpay, phonepay payment methods
