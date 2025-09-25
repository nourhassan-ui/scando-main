from odoo import models, fields, api

class PCFCategory(models.Model):
    _name = 'pcf.category'
    _description = 'PCF Category'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _rec_name = 'complete_name'

    name = fields.Char(string='Category Name', required=True, tracking=True)
    pcf_id = fields.Many2one('pcf', string='PCF', required=True, tracking=True)
    description = fields.Text(string='Description', tracking=True)
    reference = fields.Char(string='Reference', tracking=True, size=2,
                          help="Reference information for this category (2 characters)")

    complete_name = fields.Char(
        'Complete Name', compute='_compute_complete_name', store=True)

    @api.depends('name', 'reference')
    def _compute_complete_name(self):
        for category in self:
            if category.reference:
                category.complete_name = f"{category.reference} | {category.name}"
            else:
                category.complete_name = category.name
