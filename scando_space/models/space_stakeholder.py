from odoo import models, fields

class Stakeholder(models.Model):
    _name = 'space.stakeholder'
    _description = 'Stakeholder'
    _inherit = ['mail.thread']

    space_id = fields.Many2one('space.space', string='Space', required=True, ondelete='cascade', tracking=True)
    partner_id = fields.Many2one('res.partner', string='Partner', required=True, tracking=True)
    job_position = fields.Char(related='partner_id.function', readonly=True)
    project_role = fields.Char(string='Project Role', required=True, tracking=True)
    email = fields.Char(related='partner_id.email', readonly=True)
    phone = fields.Char(related='partner_id.phone', readonly=True)
