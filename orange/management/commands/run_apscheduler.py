from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.cron import CronTrigger
from django.conf import settings
from django.core.management.base import BaseCommand
from django_apscheduler import util
from django_apscheduler.jobstores import DjangoJobStore
from django_apscheduler.models import DjangoJobExecution

from orange.jobs import fetch_hourly_stock_data, track_hourly_stock_data


class Command(BaseCommand):
    help = "Runs APScheduler"

    def handle(self, *args, **options):
        scheduler = BlockingScheduler(timezone=settings.TIME_ZONE)

        scheduler.add_jobstore(
            DjangoJobStore(),
            "default",
        )

        scheduler.add_job(
            fetch_hourly_stock_data,
            trigger=CronTrigger(
                day_of_week="mon-fri",
                hour="9-15",
                minute="25",
                timezone="Asia/Kolkata",
            ),
            id="fetch_hourly_every_hour",
            replace_existing=True,
        )

        scheduler.add_job(
            track_hourly_stock_data,
            trigger=CronTrigger(
                day_of_week="mon-fri",
                hour="9-15",
                minute="25,55",
                timezone="Asia/Kolkata",
            ),
            id="track_hourly_every_30_minutes",
            replace_existing=True,
        )

        scheduler.start()
