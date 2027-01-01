import pandas as pd
from django.conf import settings
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from kiteconnect import KiteConnect

from orange.forms import UploadFileForm
from orange.models import ConfigData, DayCandles, HrCandles, M30Candles, TrackHrCandles
from orange.stock_fetch import (
    stochastic_queryset,
    stochasticrsi_queryset,
    supertrend_queryset,
)
from orange.tools import get_kite_client, upload_stock_list_file

MODEL_NAME: dict = {
    "m30": M30Candles,
    "hourly": HrCandles,
    "track_hr": TrackHrCandles,
    "daily": DayCandles,
}
MODEL_DISPLAY_NAME: dict = {
    "m30": "30 Minute",
    "hourly": "Hourly",
    "track_hr": "Track Hourly",
    "daily": "Daily",
}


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
        return redirect("config-view")

    return render(request, "login.html", {})


@login_required
def ogoo_logout(request):
    logout(request)
    return redirect("home-view")


@login_required
def home_page(request):
    """Config page view"""
    return None


@login_required
def configuration_page(request):
    """Config page view"""
    kite = KiteConnect(api_key=settings.ORANGE_API_KEY)
    configs = ConfigData.objects.all()

    # 30 Minute
    m30_qs = M30Candles.objects.filter(is_fetched=True).count()
    m30_to_calculate = M30Candles.objects.filter(is_fetched=False).count()
    m30_total_stock = M30Candles.objects.all().count()

    # Track Hourly
    track_hr_qs = TrackHrCandles.objects.filter(is_fetched=True).count()
    track_hr_to_calculate = TrackHrCandles.objects.filter(is_fetched=False).count()
    track_hr_total_stock = TrackHrCandles.objects.all().count()

    # Hourly
    hr_qs = HrCandles.objects.filter(is_fetched=True).count()
    hr_to_calculate = HrCandles.objects.filter(is_fetched=False).count()
    hr_total_stock = HrCandles.objects.all().count()

    # Daily
    day_qs = DayCandles.objects.filter(is_fetched=True).count()
    day_to_calculate = DayCandles.objects.filter(is_fetched=False).count()
    day_total_stock = DayCandles.objects.all().count()
    context = {
        "active_page": "config-view",
        "active_path": None,
        "configs": configs,
        "m30_count": m30_qs,
        "m30_to_calculate": m30_to_calculate,
        "m30_total_stock": m30_total_stock,
        "track_hr_count": track_hr_qs,
        "track_hr_to_calculate": track_hr_to_calculate,
        "track_hr_total_stock": track_hr_total_stock,
        "hr_count": hr_qs,
        "hr_to_calculate": hr_to_calculate,
        "hr_total_stock": hr_total_stock,
        "day_count": day_qs,
        "day_to_calculate": day_to_calculate,
        "day_total_stock": day_total_stock,
        "login_url": kite.login_url(),
    }
    return render(request, "configuration/configure_settings.html", context=context)


@login_required
def upload_stocks(request):
    """Upload supertrend stocks symbols"""
    if request.method == "POST":
        form = UploadFileForm(request.POST, request.FILES)
        if form.is_valid():
            model_object = MODEL_NAME.get(form.cleaned_data["model_name"])
            upload_stock_list_file(form.cleaned_data["file"], model_object)
            return redirect("config-view")
    else:
        form = UploadFileForm()
    return render(
        request,
        "configuration/stock_file_upload.html",
        {"form": form, "title": "Upload Stocks List"},
    )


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
def supertrend_page(request, model_name):
    """Supertrend View"""
    model_object = MODEL_NAME.get(model_name, False)
    if not model_object:
        raise Exception("Model name not found")

    model_display_name = MODEL_DISPLAY_NAME.get(model_name, False)
    qs = supertrend_queryset(model_object)
    cross_0_qs = qs.filter(cross_0=True)
    cross_2_qs = qs.filter(cross_2=True)
    bullish_qs = qs.filter(bullish=True)
    bearish_qs = qs.filter(bearish=True)
    to_calculate = model_object.objects.filter(is_fetched=False).count()
    total_stock = model_object.objects.all().count()

    context = {
        "title_prefix": model_display_name,
        "cross_0_list": cross_0_qs,
        "cross_0_count": cross_0_qs.count(),
        "cross_2_list": cross_2_qs,
        "cross_2_count": cross_2_qs.count(),
        "bullish_list": bullish_qs,
        "bullish_count": bullish_qs.count(),
        "bearish_list": bearish_qs,
        "bearish_count": bearish_qs.count(),
        "to_calculate": to_calculate,
        "total_stock": total_stock,
    }
    return render(request, "stock/supertrend/page.html", context)


@login_required
def stochastic_page(request, model_name):
    """Stochastic View"""
    model_object = MODEL_NAME.get(model_name, False)
    if not model_object:
        raise Exception("Model name not found")

    model_display_name = MODEL_DISPLAY_NAME.get(model_name, False)
    st_qs = stochastic_queryset(model_object)
    cross_above_40_st_qs = st_qs.filter(cross_above_40=True)
    cross_below_50_st_qs = st_qs.filter(cross_below=True)
    to_calculate = model_object.objects.filter(is_fetched=False).count()
    total_stock = model_object.objects.all().count()

    context = {
        "title_prefix": model_display_name,
        "cross_above_40_st_list": cross_above_40_st_qs,
        "cross_above_40_st_count": cross_above_40_st_qs.count(),
        "cross_below_50_st_list": cross_below_50_st_qs,
        "cross_below_50_st_count": cross_below_50_st_qs.count(),
        "to_calculate": to_calculate,
        "total_stock": total_stock,
    }
    return render(request, "stock/stochastic/page.html", context)


@login_required
def track_supertrend_page(request, model_name):
    """Track Supertrend View"""
    model_object = MODEL_NAME.get(model_name, False)
    if not model_object:
        raise Exception("Model name not found")

    model_display_name = MODEL_DISPLAY_NAME.get(model_name, False)
    sup_qs = supertrend_queryset(model_object)
    cross_below_sup_qs = sup_qs.filter(cross_below=True)
    strsi_qs = stochasticrsi_queryset(model_object)
    cross_below_strsi_qs = strsi_qs.filter(cross_below=True)
    st_qs = stochastic_queryset(model_object)
    cross_below_st_qs = st_qs.filter(cross_below=True)
    to_calculate = model_object.objects.filter(is_fetched=False).count()
    total_stock = model_object.objects.all().count()

    context = {
        "title_prefix": model_display_name,
        "cross_below_sup_list": cross_below_sup_qs,
        "cross_below_sup_count": cross_below_sup_qs.count(),
        "cross_below_strsi_list": cross_below_strsi_qs,
        "cross_below_strsi_count": cross_below_strsi_qs.count(),
        "cross_below_st_list": cross_below_st_qs,
        "cross_below_st_count": cross_below_st_qs.count(),
        "to_calculate": to_calculate,
        "total_stock": total_stock,
    }
    return render(request, "stock/track_supertrend/page.html", context)


@login_required
def stochasticrsi_page(request, model_name):
    """Stochastic RSI View"""
    model_object = MODEL_NAME.get(model_name, False)
    if not model_object:
        raise Exception("Model name not found")

    model_display_name = MODEL_DISPLAY_NAME.get(model_name, False)
    qs = stochasticrsi_queryset(model_object)
    cross_0_qs = qs.filter(cross_0=True)
    cross_1_qs = qs.filter(cross_1=True)
    to_calculate = model_object.objects.filter(is_fetched=False).count()
    total_stock = model_object.objects.all().count()

    context = {
        "title_prefix": model_display_name,
        "cross_0_list": cross_0_qs,
        "cross_0_count": cross_0_qs.count(),
        "cross_1_list": cross_1_qs,
        "cross_1_count": cross_1_qs.count(),
        "to_calculate": to_calculate,
        "total_stock": total_stock,
    }
    return render(request, "stock/stochasticrsi/page.html", context)


@login_required
def standard_page(request, model_name):
    """Standard View"""
    model_object = MODEL_NAME.get(model_name, False)
    if not model_object:
        raise Exception("Model name not found")

    model_display_name = MODEL_DISPLAY_NAME.get(model_name, False)
    qs = model_object.objects.all()
    to_calculate = model_object.objects.filter(is_fetched=False).count()
    total_stock = model_object.objects.all().count()

    context = {
        "title_prefix": model_display_name,
        "qs_list": qs,
        "qs_count": qs.count(),
        "to_calculate": to_calculate,
        "total_stock": total_stock,
    }
    return render(request, "stock/standard_page.html", context)
