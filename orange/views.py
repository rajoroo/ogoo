import pandas as pd
from django.conf import settings
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from kiteconnect import KiteConnect

from orange.forms import UploadFileForm
from orange.models import ConfigData, FiveMinuteCandles, HourlyCandles
from orange.stock_fetch import stoch_five_min_queryset, supertrend_hourly_queryset
from orange.tools import get_kite_client, upload_stock_list_file

MODEL_NAME: dict = {"hourly": HourlyCandles, "five_min": FiveMinuteCandles}


@login_required
def login(request):
    request_token = request.GET.get("request_token")

    if not request_token:
        return render(request, "login_error.html", {})

    if request.method == "POST":
        secret_key = request.POST.get("secret_key")
        kite = KiteConnect(api_key=settings.ORANGE_API_KEY)
        data = kite.generate_session(request_token, api_secret=secret_key)
        config_obj, _ = ConfigData.objects.get_or_create(name="access_token")
        config_obj.value = data["access_token"]
        config_obj.save()
        kite.set_access_token(data["access_token"])
        return redirect("home-view")

    return render(request, "login.html", {})


@login_required
def ogoo_logout(request):
    logout(request)
    return redirect("home-view")


@login_required
def home_page(request):
    """Config page view"""
    return render(request, "home.html", {})


@login_required
def configuration_page(request):
    """Config page view"""
    kite = KiteConnect(api_key=settings.ORANGE_API_KEY)
    configs = ConfigData.objects.all()
    context = {
        "active_page": "config-view",
        "active_path": None,
        "configs": configs,
        "login_url": kite.login_url(),
    }
    return render(request, "configuration/configure_settings.html", context=context)


@login_required
def upload_stocks(request, model_name):
    """Upload supertrend stocks symbols"""
    if request.method == "POST":
        form = UploadFileForm(request.POST, request.FILES)
        if form.is_valid():
            model_object = MODEL_NAME.get(model_name, False)
            if not model_object:
                raise Exception("Model name not found")
            upload_stock_list_file(form.cleaned_data["file"], model_object)
            return redirect("config-view")
    else:
        form = UploadFileForm()
    return render(
        request,
        "configuration/stock_file_upload.html",
        {"form": form, "title": "Upload Stocks List", "model_name": model_name},
    )


@login_required
def stock_instrument(request, model_name):
    """Update supertrend stocks instrument"""
    kite = get_kite_client()
    nse = kite.instruments("NSE")
    nse_data = pd.DataFrame(nse)
    model_object = MODEL_NAME.get(model_name, False)
    if not model_object:
        raise Exception("Model name not found")
    recs = model_object.objects.all()
    for rec in recs:
        try:
            rec.instrument = nse_data[
                nse_data.tradingsymbol == rec.symbol
            ].instrument_token.values[0]
        except Exception:
            print("---Fail---{}".format(rec.symbol))
    model_object.objects.bulk_update(recs, ["instrument"], batch_size=1000)
    return redirect("config-view")


@login_required
def fetch_data(request, model_name, fetch_type=None):
    """Fetch supertrend data"""
    model_object = MODEL_NAME.get(model_name, False)
    if not model_object:
        raise Exception("Model name not found")
    kite = get_kite_client()
    if fetch_type == "all":
        recs = model_object.objects.all()
    else:
        recs = model_object.objects.filter(is_fetched=False).all()
    for rec in recs:
        print(rec.symbol)
        rec.generate_result(kite)
    return redirect("config-view")


@login_required
def supertrend_page(request):
    """Supertrend Hourly View"""
    qs = supertrend_hourly_queryset()
    cross_0_qs = qs.filter(cross_0=True)
    cross_2_qs = qs.filter(cross_2=True)
    cross_9_qs = qs.filter(cross_9=True)
    to_calculate = HourlyCandles.objects.filter(is_fetched=False).count()
    total_stock = HourlyCandles.objects.all().count()

    context = {
        "title": "Supertrend",
        "active_page": "supertrend-view",
        "cross_0_list": cross_0_qs,
        "cross_0_count": cross_0_qs.count(),
        "cross_2_list": cross_2_qs,
        "cross_2_count": cross_2_qs.count(),
        "cross_9_list": cross_9_qs,
        "cross_9_count": cross_9_qs.count(),
        "to_calculate": to_calculate,
        "total_stock": total_stock,
    }
    return render(request, "stock/supertrend_hourly_page.html", context)


@login_required
def stochastic_page(request):
    """Supertrend Hourly View"""
    qs = stoch_five_min_queryset()
    cross_above_50_qs = qs.filter(cross_above_50=True)
    cross_below_50_qs = qs.filter(cross_below_50=True)
    to_calculate = FiveMinuteCandles.objects.filter(is_fetched=False).count()
    total_stock = FiveMinuteCandles.objects.all().count()

    context = {
        "title": "Stochastic",
        "active_page": "stochastic-view",
        "cross_above_50_list": cross_above_50_qs,
        "cross_above_50_count": cross_above_50_qs.count(),
        "cross_below_50_list": cross_below_50_qs,
        "cross_below_50_count": cross_below_50_qs.count(),
        "to_calculate": to_calculate,
        "total_stock": total_stock,
    }
    return render(request, "stock/stochastic_5min_page.html", context)
