from odoo import models, fields, api

class PCFGroup(models.Model):
    _name = 'pcf.group'
    _description = 'PCF Group'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _rec_name = 'complete_name'

    name = fields.Char(string='Group Name', required=True, tracking=True)
    category_id = fields.Many2one('pcf.category', string='Category', required=True, tracking=True)
    description = fields.Text(string='Description', tracking=True)
    reference = fields.Char(string='Reference', tracking=True, size=4,
                          help="Reference information for this group (4 characters)")

    complete_name = fields.Char(
        'Complete Name', compute='_compute_complete_name', store=True)

    @api.depends('name', 'reference')
    def _compute_complete_name(self):
        for group in self:
            if group.reference:
                group.complete_name = f"{group.reference} | {group.name}"
            else:
                group.complete_name = group.name
