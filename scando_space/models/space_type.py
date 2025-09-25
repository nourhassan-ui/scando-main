from odoo import models, fields

class SpaceType(models.Model):
    _name = 'space.type'
    _description = 'Space Type'
    _inherit = ['mail.thread']

    name = fields.Char(string='Name', required=True, tracking=True)
    active = fields.Boolean(string='Active', default=True, tracking=True)
    space_ids = fields.One2many('space.space', 'type_id', string='Spaces')
