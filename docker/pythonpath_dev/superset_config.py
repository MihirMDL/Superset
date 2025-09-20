# Licensed to the Apache Software Foundation (ASF) under one
# or more contributor license agreements.  See the NOTICE file
# distributed with this work for additional information
# regarding copyright ownership.  The ASF licenses this file
# to you under the Apache License, Version 2.0 (the
# "License"); you may not use this file except in compliance
# with the License.  You may obtain a copy of the License at
#
#   http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing,
# software distributed under the License is distributed on an
# "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
# KIND, either express or implied.  See the License for the
# specific language governing permissions and limitations
# under the License.
#
# This file is included in the final Docker image and SHOULD be overridden when
# deploying the image to prod. Settings configured here are intended for use in local
# development environments. Also note that superset_config_docker.py is imported
# as a final step as a means to override "defaults" configured here
#
from datetime import timedelta
import logging
import os
from celery.schedules import crontab
from flask_caching.backends.filesystemcache import FileSystemCache
logger = logging.getLogger()

# Import your custom security manager
from custom_security import CustomSecurityManager

# Tell Superset to use it
CUSTOM_SECURITY_MANAGER = CustomSecurityManager

# Database Configuration
DATABASE_DIALECT = os.getenv("DATABASE_DIALECT", "postgresql")  # Default dialect is 'postgresql'
DATABASE_USER = os.getenv("DATABASE_USER", "magistrala")
DATABASE_PASSWORD = os.getenv("DATABASE_PASSWORD", "magistrala")
DATABASE_HOST = os.getenv("DATABASE_HOST", "localhost")
DATABASE_PORT = os.getenv("DATABASE_PORT", "5433")
DATABASE_DB = os.getenv("DATABASE_DB", "magistrala")

EXAMPLES_USER = os.getenv("EXAMPLES_USER", "examples_user")
EXAMPLES_PASSWORD = os.getenv("EXAMPLES_PASSWORD", "examples_password")
EXAMPLES_HOST = os.getenv("EXAMPLES_HOST", "localhost")
EXAMPLES_PORT = os.getenv("EXAMPLES_PORT", "5433")
EXAMPLES_DB = os.getenv("EXAMPLES_DB", "examples")

SQLALCHEMY_DATABASE_URI = (
    f"{DATABASE_DIALECT}://"
    f"{DATABASE_USER}:{DATABASE_PASSWORD}@"
    f"{DATABASE_HOST}:{DATABASE_PORT}/{DATABASE_DB}"
)

SQLALCHEMY_EXAMPLES_URI = (
    f"{DATABASE_DIALECT}://"
    f"{EXAMPLES_USER}:{EXAMPLES_PASSWORD}@"
    f"{EXAMPLES_HOST}:{EXAMPLES_PORT}/{EXAMPLES_DB}"
)

REDIS_HOST = os.getenv("REDIS_HOST", "redis")
REDIS_PORT = os.getenv("REDIS_PORT", "6379")
REDIS_CELERY_DB = os.getenv("REDIS_CELERY_DB", "0")
REDIS_RESULTS_DB = os.getenv("REDIS_RESULTS_DB", "1")

RESULTS_BACKEND = FileSystemCache("/app/superset_home/sqllab")

CACHE_CONFIG = {
    "CACHE_TYPE": "RedisCache",
    "CACHE_DEFAULT_TIMEOUT": 300,
    "CACHE_KEY_PREFIX": "superset_",
    "CACHE_REDIS_HOST": REDIS_HOST,
    "CACHE_REDIS_PORT": REDIS_PORT,
    "CACHE_REDIS_DB": REDIS_RESULTS_DB,
}
DATA_CACHE_CONFIG = CACHE_CONFIG

class CeleryConfig:
    broker_url = f"redis://{REDIS_HOST}:{REDIS_PORT}/{REDIS_CELERY_DB}"
    imports = (
        "superset.sql_lab",
        "superset.tasks.scheduler",
        "superset.tasks.thumbnails",
        "superset.tasks.cache",
    )
    result_backend = f"redis://{REDIS_HOST}:{REDIS_PORT}/{REDIS_RESULTS_DB}"
    worker_prefetch_multiplier = 1
    task_acks_late = False
    worker_concurrency = 1
    beat_schedule = {
        "reports.scheduler": {
            "task": "reports.scheduler",
            "schedule": crontab(minute="*", hour="*"),
        },
        "reports.prune_log": {
            "task": "reports.prune_log",
            "schedule": crontab(minute=10, hour=0),
        },
    }


CELERY_CONFIG = CeleryConfig
FEATURE_FLAGS = {
    "DYNAMIC_PLUGINS": True,
    "ENABLE_TEMPLATE_PROCESSING": True,
    "VERSIONED_EXPORT": True,
    "ALERT_REPORTS": True
}
ALERT_REPORTS_NOTIFICATION_DRY_RUN = False
SCREENSHOT_LOCATE_WAIT = 1000
SCREENSHOT_LOAD_WAIT = 1600
ENABLE_ALERTS = True

WTF_CSRF_ENABLED = False

EMAIL_NOTIFICATIONS = True  # All the emails are sent using dryrun
SMTP_HOST = "smtp.gmail.com"
SMTP_STARTTLS = True  # Use STARTTLS for encryption
SMTP_SSL = False  # Do not use SSL, as STARTTLS will handle the encryption
SMTP_USER = "mihir.rayadurgam2002@gmail.com"
SMTP_PORT = 587  # Port 587 is used for STARTTLS
SMTP_PASSWORD = "flng qger blhv pnph"
SMTP_MAIL_FROM = "mihir.rayadurgam2002@gmail.com"
ENABLE_SCHEDULED_EMAIL_REPORTS = True

# A custom prefix to use on all Alerts & Reports emails
EMAIL_REPORTS_SUBJECT_PREFIX = "Report:"

# The text for call-to-action link in Alerts & Reports emails
EMAIL_REPORTS_CTA = ""

# Secret Key for Session Encryption
SECRET_KEY = os.getenv('SECRET_KEY', 'eAQQyx20alPYtHFzsEux74yDOnqUU2ns2F3OmpDDDKfm1Mm1aHP5qRNV')
CHROMEDRIVER_PATH = "/usr/bin/chromedriver"

from datetime import timedelta

# The base URL to query for accessing the user interface (Superset app running inside Docker)
WEBDRIVER_BASEURL = "http://192.168.1.15:8018"  # Modify this if necessary
WEBDRIVER_BASEURL_USER_FRIENDLY = "http://192.168.1.15:8018" 
EMAIL_PAGE_RENDER_WAIT = 60 # Adjust render wait as necessary

FAB_ADD_SECURITY_API = True