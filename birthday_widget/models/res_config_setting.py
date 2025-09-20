from odoo import fields, models, api
from odoo import api, fields, models, _, Command
from odoo.osv import expression
from odoo.tools.float_utils import float_round
from odoo.exceptions import UserError, ValidationError
from odoo.tools.misc import formatLang
from odoo.tools import frozendict

from collections import defaultdict
import math
import re



class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    birthday_text = fields.Char(string='Birthday Text')



