import io

import pandas as pd

from orange.models import SupertrendHourly


def upload_stock_list_file(csv_file):
    stream = io.StringIO(csv_file.read().decode("utf-8"))
    df = pd.read_csv(stream)
    SupertrendHourly.objects.all().delete()

    configs = [
        SupertrendHourly(
            symbol=row["Symbols"],
        )
        for index, row in df.iterrows()
    ]
    SupertrendHourly.objects.bulk_create(configs)
