from odoo import models, fields, api

class PCF(models.Model):
    _name = 'pcf'
    _description = 'Process Classification Framework'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='PCF Name', required=True, tracking=True)
    version = fields.Char(string='Version', required=True, tracking=True)
    industry = fields.Char(string='Industry', required=True, tracking=True)
    issuer_id = fields.Many2one('res.partner', string='Issuer', tracking=True,
                               help="Organization that issues this PCF")
