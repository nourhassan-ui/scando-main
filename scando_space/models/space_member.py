from odoo import models, fields, api, _
from odoo.exceptions import ValidationError

class SpaceMember(models.Model):
    _name = 'space.member'
    _description = 'Space Member'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _rec_name = 'display_name'

    space_id = fields.Many2one('space.space', string='Space', required=True, ondelete='cascade')
    user_id = fields.Many2one('res.users', string='User', required=True)
    role_id = fields.Many2one('space.member.role', string='Role', required=True)
    join_date = fields.Date(string='Join Date', default=fields.Date.context_today)
    active = fields.Boolean(string='Active', default=True)
    
    # Related fields for easy display
    user_name = fields.Char(related='user_id.name', string='User Name', readonly=True, store=True)
    user_email = fields.Char(related='user_id.email', string='Email', readonly=True)
    role_name = fields.Char(related='role_id.name', string='Role Name', readonly=True, store=True)
    space_name = fields.Char(related='space_id.display_name', string='Space Name', readonly=True, store=True)
    
    _sql_constraints = [
        ('unique_user_space', 'UNIQUE(user_id, space_id)', 'A user can only be a member of a space once!'),
    ]
    
    @api.constrains('user_id', 'space_id')
    def _check_user_space_unique(self):
        for record in self:
            if record.user_id and record.space_id:
                existing = self.search([
                    ('user_id', '=', record.user_id.id),
                    ('space_id', '=', record.space_id.id),
                    ('id', '!=', record.id)
                ])
                if existing:
                    raise ValidationError(_('User "%s" is already a member of space "%s".') % (
                        record.user_id.name, record.space_id.display_name
                    ))
    
    @api.model
    def get_current_user_spaces(self):
        """Get spaces where current user is a member"""
        current_user = self.env.user
        member_records = self.search([
            ('user_id', '=', current_user.id),
            ('active', '=', True)
        ])
        return member_records.mapped('space_id')
