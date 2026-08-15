from .models import StoreSettings

def store_settings(request):
    """
    Context processor to make StoreSettings available in all templates.
    """
    settings = StoreSettings.load()
    return {'store_settings': settings}
