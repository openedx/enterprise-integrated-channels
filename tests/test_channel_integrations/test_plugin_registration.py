"""
Tests for how this package registers itself as a set of Open edX plugins.
"""
import importlib
from importlib.metadata import entry_points

import ddt
from django.test import TestCase, override_settings
from edx_django_utils.plugins import get_plugin_apps, get_plugin_url_patterns

from channel_integrations.integrated_channel import plugin_urls

CHANNEL_INTEGRATIONS_APPS = [
    'channel_integrations.integrated_channel',
    'channel_integrations.degreed2',
    'channel_integrations.sap_success_factors',
    'channel_integrations.cornerstone',
    'channel_integrations.xapi',
    'channel_integrations.blackboard',
    'channel_integrations.canvas',
    'channel_integrations.moodle',
]


def _included_urlconf_names(urlpatterns):
    """Return the names of the URL modules included by the given patterns."""
    return [pattern.urlconf_name.__name__ for pattern in urlpatterns]


@ddt.ddt
class TestPluginApps(TestCase):
    """
    Tests for the apps which the LMS installs on our behalf.
    """

    def test_lms_installs_every_app(self):
        # Plugin apps are listed as "<app name>.apps.<AppConfig class name>".
        plugin_app_names = {
            app_config_path.rsplit('.', 2)[0]
            for app_config_path in get_plugin_apps('lms.djangoapp')
        }

        assert set(CHANNEL_INTEGRATIONS_APPS) <= plugin_app_names

    def test_entry_point_names_are_namespaced(self):
        """
        Entry point names are shared by every installed plugin, and edx-enterprise's legacy
        integrated_channels apps have the same short names as ours.
        """
        names = {
            entry_point.name
            for entry_point in entry_points(group='lms.djangoapp')
            if entry_point.value.startswith('channel_integrations.')
        }

        assert names == set(CHANNEL_INTEGRATIONS_APPS)

    def test_cms_installs_nothing(self):
        assert not [
            entry_point for entry_point in entry_points(group='cms.djangoapp')
            if entry_point.value.startswith('channel_integrations.')
        ]


class TestPluginUrls(TestCase):
    """
    Tests for the URLs which this plugin injects into the LMS.
    """

    def _reload_urlpatterns(self):
        """Re-evaluate the plugin URL module under the current settings."""
        return importlib.reload(plugin_urls).urlpatterns

    def tearDown(self):
        super().tearDown()
        importlib.reload(plugin_urls)

    @override_settings(ENABLE_ENTERPRISE_INTEGRATION=False)
    def test_no_urls_when_enterprise_is_disabled(self):
        assert self._reload_urlpatterns() == []

    @override_settings(ENABLE_ENTERPRISE_INTEGRATION=True)
    def test_only_api_urls_while_legacy_channels_are_enabled_by_default(self):
        """
        The cornerstone, canvas and blackboard URLs are left to edx-enterprise's legacy apps.
        """
        assert _included_urlconf_names(self._reload_urlpatterns()) == ['channel_integrations.api.urls']

    @override_settings(ENABLE_ENTERPRISE_INTEGRATION=True, ENABLE_LEGACY_INTEGRATED_CHANNELS=False)
    def test_all_urls_once_legacy_channels_are_disabled(self):
        assert _included_urlconf_names(self._reload_urlpatterns()) == ['channel_integrations.urls']

    def test_lms_mounts_plugin_urls_without_a_namespace(self):
        """
        These URLs have always been reversed by their bare names, so the plugin
        framework must not wrap them in a namespace.
        """
        our_patterns = [
            pattern for pattern in get_plugin_url_patterns('lms.djangoapp')
            if getattr(pattern.urlconf_name, '__name__', None) == plugin_urls.__name__
        ]

        assert len(our_patterns) == 1
        assert our_patterns[0].namespace is None
        assert our_patterns[0].pattern.regex.pattern == ''
