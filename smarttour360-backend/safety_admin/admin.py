from django.contrib import admin
from django.utils.html import format_html
from .models import User, SafetyEvaluation, BookingEvent, IncidentLog

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ("pseudonym", "region_code", "created_at")
    search_fields = ("pseudonym",)

@admin.register(SafetyEvaluation)
class SafetyEvaluationAdmin(admin.ModelAdmin):
    list_display = ("location_id", "flag_colored", "risk_score", "ml_risk_score", "evaluated_at")
    list_filter = ("flag",)
    search_fields = ("location_id", "explanation")
    readonly_fields = ("id", "evaluated_at", "blockchain_hash", "ml_risk_score")

    def flag_colored(self, obj):
        colors = {"GREEN": "green", "YELLOW": "orange", "RED": "red"}
        color = colors.get(obj.flag, "black")
        return format_html('<b style="color: {};">{}</b>', color, obj.flag)
    
    flag_colored.short_description = "Safety Flag"

@admin.register(BookingEvent)
class BookingEventAdmin(admin.ModelAdmin):
    list_display = ("booking_id", "user_pseudonym", "location_id", "safety_flag", "acknowledged", "booked_at")
    list_filter = ("safety_flag", "acknowledged")
    search_fields = ("booking_id", "user_pseudonym", "location_id")
    readonly_fields = ("id", "booked_at", "blockchain_ack_ref")

@admin.register(IncidentLog)
class IncidentLogAdmin(admin.ModelAdmin):
    list_display = ("location_id", "type", "severity", "reported_at")
    list_filter = ("type", "severity")
    search_fields = ("location_id", "type")
