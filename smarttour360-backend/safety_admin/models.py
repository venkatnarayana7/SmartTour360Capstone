from django.db import models

class User(models.Model):
    id = models.CharField(max_length=36, primary_key=True)
    pseudonym = models.CharField(max_length=64, unique=True)
    region_code = models.CharField(max_length=3, null=True, blank=True)
    risk_profile = models.JSONField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "users"
        managed = False

    def __str__(self):
        return self.pseudonym

class SafetyEvaluation(models.Model):
    id = models.CharField(max_length=36, primary_key=True)
    location_id = models.CharField(max_length=128)
    flag = models.CharField(max_length=10)
    risk_score = models.DecimalField(max_digits=6, decimal_places=4)
    ml_risk_score = models.DecimalField(max_digits=6, decimal_places=4, null=True, blank=True)
    components = models.JSONField()
    explanation = models.TextField()
    blockchain_hash = models.CharField(max_length=66, null=True, blank=True)
    evaluated_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "safety_evaluations"
        managed = False

    def __str__(self):
        return f"{self.location_id} - {self.flag}"

class BookingEvent(models.Model):
    id = models.CharField(max_length=36, primary_key=True)
    booking_id = models.CharField(max_length=64, unique=True)
    user_pseudonym = models.CharField(max_length=64) # Foreign key relation can be complex with managed=False
    location_id = models.CharField(max_length=128)
    booking_hash = models.CharField(max_length=66, null=True, blank=True)
    safety_flag = models.CharField(max_length=10)
    price_offered = models.DecimalField(max_digits=10, decimal_places=2)
    acknowledged = models.BooleanField(default=False)
    blockchain_ack_ref = models.CharField(max_length=66, null=True, blank=True)
    booked_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "booking_events"
        managed = False

    def __str__(self):
        return f"Booking {self.booking_id} ({self.safety_flag})"

class IncidentLog(models.Model):
    id = models.CharField(max_length=36, primary_key=True)
    location_id = models.CharField(max_length=128)
    type = models.CharField(max_length=64)
    severity = models.IntegerField()
    source = models.CharField(max_length=128)
    reported_at = models.DateTimeField()

    class Meta:
        db_table = "incident_logs"
        managed = False

    def __str__(self):
        return f"{self.type} at {self.location_id}"
