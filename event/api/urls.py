from django.urls import path
from api.views import auth_views, event_views, booking_views, payment_views, feedback_views, venue_views

urlpatterns = [

    # Auth
    path('signup', auth_views.signup),
    path('login', auth_views.login),

    # Events
    path('events', event_views.events),
    path('events/<int:id>', event_views.event_detail),

    # Venues
    path('venue/', venue_views.venues),
    path('venue/<int:id>', venue_views.update_venue),
    path('venue/delete/<int:id>', venue_views.delete_venue),
    # Booking
    path('bookings', booking_views.bookings),
    path('bookings/<int:id>', booking_views.booking_detail),

    # Payment
    path('payments', payment_views.payments),

    # Feedback
    path('feedback', feedback_views.feedbacks),
]