import os, sys
from django.core.management import execute_from_command_line
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "catalogue.settings")
execute_from_command_line(sys.argv)
