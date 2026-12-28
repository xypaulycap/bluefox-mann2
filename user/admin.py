from django.contrib import admin
from .models import *



class CustomUserAdmin(admin.ModelAdmin):
    list_display = ['username',  'email']
class PaymentAdmin(admin.ModelAdmin):
    list_display = ['user',  'approve']

class PinAdmin(admin.ModelAdmin):
    list_display = ['pin','user',  'active','time']

# Staking Admin Classes
class StakingPoolAdmin(admin.ModelAdmin):
    list_display = ['name', 'apy', 'lock_period', 'min_stake', 'max_stake', 'status', 'created']
    list_filter = ['status', 'created', 'apy']
    search_fields = ['name', 'description']
    list_editable = ['status', 'apy', 'min_stake', 'max_stake']
    ordering = ['-created']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'description', 'status')
        }),
        ('Staking Parameters', {
            'fields': ('apy', 'lock_period', 'min_stake', 'max_stake')
        }),
    )

class StakingAdmin(admin.ModelAdmin):
    list_display = ['user', 'pool', 'amount', 'apy', 'status', 'start_date', 'end_date', 'total_rewards', 'claimed_rewards']
    list_filter = ['status', 'pool', 'start_date', 'created']
    search_fields = ['user__username', 'user__email', 'pool__name']
    list_editable = ['status']
    ordering = ['-created']
    readonly_fields = ['start_date', 'created', 'updated']
    
    fieldsets = (
        ('Stake Information', {
            'fields': ('user', 'pool', 'amount', 'apy', 'lock_period')
        }),
        ('Dates', {
            'fields': ('start_date', 'end_date')
        }),
        ('Rewards', {
            'fields': ('total_rewards', 'claimed_rewards')
        }),
        ('Status', {
            'fields': ('status',)
        }),
        ('Timestamps', {
            'fields': ('created', 'updated'),
            'classes': ('collapse',)
        }),
    )

class StakingRewardAdmin(admin.ModelAdmin):
    list_display = ['staking', 'amount', 'reward_date', 'claimed', 'created']
    list_filter = ['claimed', 'reward_date', 'created']
    search_fields = ['staking__user__username', 'staking__pool__name']
    list_editable = ['claimed']
    ordering = ['-created']
    readonly_fields = ['reward_date', 'created']
    
    fieldsets = (
        ('Reward Information', {
            'fields': ('staking', 'amount', 'reward_date')
        }),
        ('Status', {
            'fields': ('claimed',)
        }),
        ('Timestamps', {
            'fields': ('created',),
            'classes': ('collapse',)
        }),
    )


admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(Plan)
admin.site.register(Trade)
admin.site.register(stock)
admin.site.register(Pin,PinAdmin)
admin.site.register(Withdraw)
admin.site.register(Profit)
admin.site.register(Join_Plan)
admin.site.register(Pay_method)
admin.site.register(Copypro)
admin.site.register(Sub)
admin.site.register(Payment,PaymentAdmin)

# Register Staking Models
admin.site.register(StakingPool, StakingPoolAdmin)
admin.site.register(Staking, StakingAdmin)
admin.site.register(StakingReward, StakingRewardAdmin)