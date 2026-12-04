"""
URLs which this plugin injects into the LMS.

These are the same URLs which the LMS used to include itself, under the same
condition: they are only served when ``ENABLE_ENTERPRISE_INTEGRATION`` is on.
"""
from django.conf import settings
from django.urls import include, path, re_path

urlpatterns = []

if getattr(settings, 'ENABLE_ENTERPRISE_INTEGRATION', False):
    if getattr(settings, 'ENABLE_LEGACY_INTEGRATED_CHANNELS', True):
        # edx-enterprise is serving its legacy cornerstone/, canvas/ and blackboard/ URLs, which
        # are the same paths as ours. The LMS used to include the legacy URLs first, so that they
        # shadowed ours. Plugins cannot rely on being loaded in any particular order, so get the
        # same result by leaving those three out.
        urlpatterns += [
            re_path(r'^channel_integrations/api/', include('channel_integrations.api.urls')),
        ]
    else:
        urlpatterns += [
            path('', include('channel_integrations.urls')),
        ]
