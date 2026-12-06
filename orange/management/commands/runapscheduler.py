from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.cron import CronTrigger
from django.conf import settings
from django.core.management.base import BaseCommand
from django_apscheduler import util
from django_apscheduler.jobstores import DjangoJobStore
from django_apscheduler.models import DjangoJobExecution

from orange.jobs import fetch_stock_data


class Command(BaseCommand):
    help = "Runs APScheduler"

    def handle(self, *args, **options):
        scheduler = BlockingScheduler(timezone=settings.TIME_ZONE)

        scheduler.add_jobstore(
            DjangoJobStore(),
            "default",
        )

        scheduler.add_job(
            fetch_stock_data,
            "interval",
            minutes=1,
            id="job_5_minutes",
            replace_existing=True,
        )

        scheduler.start()
