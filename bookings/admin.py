from django.contrib import admin
from django.utils.html import format_html
from django.utils.safestring import mark_safe
from django.db.models import Count
from .models import EventType, MenuItem, Booking

# Register your models here.

@admin.register(EventType)
class EventTypeAdmin(admin.ModelAdmin):
    list_display = ['name', 'booking_count']
    search_fields = ['name']
    
    def booking_count(self, obj):
        count = obj.booking_set.count()
        return format_html('<span style="font-weight: bold; color: #ff5722;">{}</span>', count)
    booking_count.short_description = 'Total Bookings'


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ['name', 'price_per_person', 'available', 'colored_availability']
    list_filter = ['available']
    search_fields = ['name', 'description']
    list_editable = ['price_per_person', 'available']
    
    fieldsets = (
        ('Menu Item Information', {
            'fields': ('name', 'description')
        }),
        ('Pricing & Availability', {
            'fields': ('price_per_person', 'available')
        }),
    )
    
    def colored_availability(self, obj):
        if obj.available:
            return mark_safe(
                '<span style="color: white; background-color: #4caf50; padding: 3px 10px; border-radius: 3px; font-weight: bold;">✓ Available</span>'
            )
        return mark_safe(
            '<span style="color: white; background-color: #f44336; padding: 3px 10px; border-radius: 3px; font-weight: bold;">✗ Unavailable</span>'
        )
    colored_availability.short_description = 'Status'


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    change_form_template = None  # Use default template with our customizations
    
    list_display = [
        'booking_id', 
        'user_info', 
        'event_type', 
        'event_date', 
        'num_guests', 
        'colored_status',
        'created_at',
        'quick_actions'
    ]
    list_filter = ['status', 'event_type', 'event_date', 'created_at']
    search_fields = [
        'user__username', 
        'user__email', 
        'user__first_name', 
        'user__last_name',
        'notes'
    ]
    readonly_fields = ['created_at', 'updated_at', 'total_cost_display', 'status_help']
    list_per_page = 20
    date_hierarchy = 'event_date'
    radio_fields = {'status': admin.HORIZONTAL}  # Show status as radio buttons
    
    fieldsets = (
        ('Booking Information', {
            'fields': ('user', 'event_type', 'event_date', 'num_guests'),
            'description': 'Basic details about this booking request'
        }),
        ('Menu Items', {
            'fields': ('menu_items',),
            'description': 'Select the menu items for this booking. Use Ctrl+Click (or Cmd+Click on Mac) to select multiple items.'
        }),
        ('📋 Approval Status - ACTION REQUIRED', {
            'fields': ('status', 'status_help'),
            'classes': ('wide',),
            'description': '<strong style="color: #ff5722; font-size: 14px;">⚠️ CHANGE THE STATUS BELOW TO APPROVE OR REJECT THIS BOOKING, THEN CLICK "SAVE" AT THE BOTTOM</strong>'
        }),
        ('Additional Notes', {
            'fields': ('notes',),
            'classes': ('wide',)
        }),
        ('Cost & Timestamps', {
            'fields': ('total_cost_display', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    filter_horizontal = ['menu_items']
    
    actions = ['approve_bookings', 'reject_bookings', 'mark_as_pending']
    
    def status_help(self, obj):
        if obj.status == 'pending':
            return mark_safe(
                '<div style="background: #fff3cd; border-left: 4px solid #ff9800; padding: 12px; margin-top: 10px;">'
                '<strong style="color: #ff9800;">⏳ This booking is awaiting your approval</strong><br/>'
                '<span style="color: #666;">Change the status above to <strong>Approved</strong> or <strong>Rejected</strong>, then click Save.</span>'
                '</div>'
            )
        elif obj.status == 'approved':
            return mark_safe(
                '<div style="background: #d4edda; border-left: 4px solid #4caf50; padding: 12px; margin-top: 10px;">'
                '<strong style="color: #4caf50;">✓ This booking has been approved</strong><br/>'
                '<span style="color: #666;">The customer can see this approval in their profile.</span>'
                '</div>'
            )
        else:
            return mark_safe(
                '<div style="background: #f8d7da; border-left: 4px solid #f44336; padding: 12px; margin-top: 10px;">'
                '<strong style="color: #f44336;">✗ This booking has been rejected</strong><br/>'
                '<span style="color: #666;">The customer can see this rejection in their profile.</span>'
                '</div>'
            )
    status_help.short_description = ''
    
    def booking_id(self, obj):
        return format_html('<strong>#{}</strong>', obj.pk)
    booking_id.short_description = 'ID'
    
    def user_info(self, obj):
        return format_html(
            '<div><strong>{}</strong><br/><small style="color: #666;">{}</small></div>',
            obj.user.get_full_name() or obj.user.username,
            obj.user.email
        )
    user_info.short_description = 'Customer'
    
    def colored_status(self, obj):
        colors = {
            'pending': '#ff9800',
            'approved': '#4caf50',
            'rejected': '#f44336'
        }
        icons = {
            'pending': '⏳',
            'approved': '✓',
            'rejected': '✗'
        }
        return format_html(
            '<span style="color: white; background-color: {}; padding: 5px 12px; border-radius: 12px; font-weight: bold; display: inline-block;">{} {}</span>',
            colors.get(obj.status, '#999'),
            icons.get(obj.status, ''),
            obj.get_status_display()
        )
    colored_status.short_description = 'Status'
    colored_status.admin_order_field = 'status'
    
    def total_cost_display(self, obj):
        return format_html('₹{:,.2f}', obj.total_cost())
    total_cost_display.short_description = 'Total Cost'
    
    def quick_actions(self, obj):
        if obj.status == 'pending':
            return format_html(
                '<a href="/admin/bookings/booking/{}/change/" '
                'style="background: #4caf50; color: white; padding: 5px 10px; border-radius: 3px; '
                'text-decoration: none; margin-right: 5px; display: inline-block; font-size: 11px;">✓ Review</a>',
                obj.pk
            )
        elif obj.status == 'approved':
            return mark_safe(
                '<span style="color: #4caf50; font-weight: bold;">✓ Approved</span>'
            )
        else:
            return mark_safe(
                '<span style="color: #f44336; font-weight: bold;">✗ Rejected</span>'
            )
    quick_actions.short_description = 'Actions'
    
    def save_model(self, request, obj, form, change):
        """Override save to provide custom messages based on status changes"""
        if change:  # Only for existing objects
            if 'status' in form.changed_data:
                old_status = Booking.objects.get(pk=obj.pk).status
                if obj.status == 'approved' and old_status != 'approved':
                    self.message_user(
                        request, 
                        f'Booking #{obj.pk} has been APPROVED. Customer: {obj.user.get_full_name() or obj.user.username} ({obj.user.email})',
                        level='SUCCESS'
                    )
                elif obj.status == 'rejected' and old_status != 'rejected':
                    self.message_user(
                        request, 
                        f'Booking #{obj.pk} has been REJECTED. Customer: {obj.user.get_full_name() or obj.user.username} ({obj.user.email})',
                        level='WARNING'
                    )
        super().save_model(request, obj, form, change)
    
    def response_change(self, request, obj):
        """Override response to redirect to the changelist after saving"""
        from django.http import HttpResponseRedirect
        from django.urls import reverse
        
        # Check if 'Save' button was clicked (not 'Save and continue' or 'Save and add another')
        if "_continue" not in request.POST and "_addanother" not in request.POST:
            # Redirect to the booking list page
            self.message_user(request, f'Booking #{obj.pk} has been saved successfully.')
            return HttpResponseRedirect(reverse('admin:bookings_booking_changelist'))
        
        # Otherwise use default behavior
        return super().response_change(request, obj)
    
    # Custom Actions
    def approve_bookings(self, request, queryset):
        updated = queryset.update(status='approved')
        self.message_user(request, f'{updated} booking(s) have been approved.')
    approve_bookings.short_description = '✓ Approve selected bookings'
    
    def reject_bookings(self, request, queryset):
        updated = queryset.update(status='rejected')
        self.message_user(request, f'{updated} booking(s) have been rejected.')
    reject_bookings.short_description = '✗ Reject selected bookings'
    
    def mark_as_pending(self, request, queryset):
        updated = queryset.update(status='pending')
        self.message_user(request, f'{updated} booking(s) marked as pending.')
    mark_as_pending.short_description = '⏳ Mark as pending'


# Customize Admin Site Header
admin.site.site_header = "ST.THOMAS CATERING - Admin Panel"
admin.site.site_title = "Catering Admin"
admin.site.index_title = "Welcome to ST.THOMAS CATERING Administration"
