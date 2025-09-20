from odoo import fields, models, api, exceptions, _
# from datetime import datetime
import datetime
from datetime import date, datetime
from dateutil.relativedelta import relativedelta
from odoo.exceptions import UserError, ValidationError
from odoo.exceptions import RedirectWarning, UserError, ValidationError
from ast import literal_eval
from random import choice
from string import digits
from pytz import timezone, UTC, utc
from datetime import timedelta

from odoo import models, fields, api, _
from odoo.exceptions import UserError
from odoo.tools import format_time
from odoo.addons.employee_attendance_export.wizard.fetch_barrier import FetchBarrier

class Employee(models.Model):
    _inherit = "hr.employee"
    _description = "Employee"

