# -*- coding: utf-8 -*-

from odoo import fields, models


class ResUsers(models.Model):
    _inherit = 'res.users'

    allowed_journal_ids = fields.Many2many(
        'account.journal',
        'user_journal_access_rel',
        'user_id',
        'journal_id',
        string='Allowed Journals',
        help='Select specific journals this user can access. '
             'If empty, user has access to all journals. '
             'If populated, user is restricted to only these journals.'
    )
