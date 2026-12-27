from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.cron import CronTrigger
from django.conf import settings
from django.core.management.base import BaseCommand
from django_apscheduler import util
from django_apscheduler.jobstores import DjangoJobStore
from django_apscheduler.models import DjangoJobExecution

from orange.jobs import fetch_m30_stock_data, reset_m30_stock_data, track_m30_stock_data


class Command(BaseCommand):
    help = "Runs APScheduler"

    def handle(self, *args, **options):
        scheduler = BlockingScheduler(timezone=settings.TIME_ZONE)

        scheduler.add_jobstore(
            DjangoJobStore(),
            "default",
        )

        scheduler.add_job(
            fetch_m30_stock_data,
            trigger=CronTrigger(
                day_of_week="mon-fri",
                hour="9-16",
                minute="*/2",
                timezone="Asia/Kolkata",
            ),
            id="fetch_m30_every_2_minutes",
            replace_existing=True,
        )

        scheduler.add_job(
            reset_m30_stock_data,
            trigger="cron",
            day_of_week="mon-fri",
            minute="20,50",
            hour="9-15",
            timezone="Asia/Kolkata",
            id="reset_m30_every_30_minutes",
            replace_existing=True,
        )

        scheduler.add_job(
            track_m30_stock_data,
            trigger=CronTrigger(
                day_of_week="mon-fri",
                hour="9-15",
                minute="0,15,30,45",
                timezone="Asia/Kolkata",
            ),
            id="fetch_track_m30_every_15_minutes",
            replace_existing=True,
        )

        scheduler.start()
