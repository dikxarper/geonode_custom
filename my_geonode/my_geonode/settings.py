import os
import ast
from geonode.settings import *
from django.utils.translation import gettext_lazy as _
from urllib.parse import urlparse, urlunparse
from urllib.request import urlopen, Request
# Load more settings from a file called local_settings.py if it exists
try:
    from my_geonode.local_settings import *
#    from geonode.local_settings import *
except ImportError:
    pass

#
# General Django development settings
#
PROJECT_NAME = "my_geonode"

# add trailing slash to site url. geoserver url will be relative to this
SITEURL = os.getenv("SITEURL", "http://localhost/")

if not SITEURL.endswith("/"):
    SITEURL = f"{SITEURL}/"

SITENAME = os.getenv("SITENAME", "my_geonode")

# Defines the directory that contains the settings file as the LOCAL_ROOT
# It is used for relative settings elsewhere.
LOCAL_ROOT = os.path.abspath(os.path.dirname(__file__))

WSGI_APPLICATION = "{}.wsgi.application".format(PROJECT_NAME)

# Language code for this installation. All choices can be found here:
# http://www.i18nguy.com/unicode/language-identifiers.html
LANGUAGE_CODE = os.getenv("LANGUAGE_CODE", "ru")

if PROJECT_NAME not in INSTALLED_APPS:
    INSTALLED_APPS += (PROJECT_NAME,)

# Location of url mappings
ROOT_URLCONF = os.getenv("ROOT_URLCONF", "{}.urls".format(PROJECT_NAME))

# Additional directories which hold static files
# - Give priority to local geonode-project ones
STATICFILES_DIRS = [
    os.path.join(LOCAL_ROOT, "static"),
] + STATICFILES_DIRS

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

LOCALE_PATHS = (
    os.path.join(BASE_DIR, 'my_geonode', 'locale'),  # твой перевод первым
    os.path.join(os.path.dirname(BASE_DIR), 'geonode', 'locale'),  # потом базовый
)

TEMPLATES[0]["DIRS"].insert(0, os.path.join(LOCAL_ROOT, "templates"))
loaders = TEMPLATES[0]["OPTIONS"].get("loaders") or [
    "django.template.loaders.filesystem.Loader",
    "django.template.loaders.app_directories.Loader",
]
# loaders.insert(0, 'apptemplates.Loader')
TEMPLATES[0]["OPTIONS"]["loaders"] = loaders
TEMPLATES[0].pop("APP_DIRS", None)

