from django.core.management.base import BaseCommand
from user.models import StakingPool

class Command(BaseCommand):
    help = 'Create sample staking pools'

    def handle(self, *args, **options):
        # Create sample staking pools
        pools_data = [
            {
                'name': 'Basic Staking Pool',
                'description': 'A basic staking pool with moderate returns. Perfect for beginners who want to start earning rewards.',
                'min_stake': 100.00,
                'max_stake': 10000.00,
                'apy': 12.00,
                'lock_period': 30,
                'status': 'active'
            },
            {
                'name': 'Premium Staking Pool',
                'description': 'A premium staking pool with higher returns for larger investments. Ideal for experienced investors.',
                'min_stake': 1000.00,
                'max_stake': 50000.00,
                'apy': 18.00,
                'lock_period': 60,
                'status': 'active'
            },
            {
                'name': 'VIP Staking Pool',
                'description': 'Our highest tier staking pool with maximum returns. For high-value investors seeking premium rewards.',
                'min_stake': 5000.00,
                'max_stake': 100000.00,
                'apy': 25.00,
                'lock_period': 90,
                'status': 'active'
            },
            {
                'name': 'Flexible Staking Pool',
                'description': 'A flexible staking pool with shorter lock periods. Great for those who need more liquidity.',
                'min_stake': 50.00,
                'max_stake': 5000.00,
                'apy': 8.00,
                'lock_period': 7,
                'status': 'active'
            }
        ]

        created_count = 0
        for pool_data in pools_data:
            pool, created = StakingPool.objects.get_or_create(
                name=pool_data['name'],
                defaults=pool_data
            )
            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'Created staking pool: {pool.name}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'Staking pool already exists: {pool.name}')
                )

        self.stdout.write(
            self.style.SUCCESS(f'Successfully created {created_count} new staking pools')
        )
