from odoo import models, fields, api

class Space(models.Model):
    _name = 'space.space'
    _description = 'Space'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    # Removed name field; display_name will be computed
    description = fields.Text(string='Description', tracking=True)
    type_id = fields.Many2one('space.type', string='Type', required=True, tracking=True)
    plan_ids = fields.One2many('space.plan', 'space_id', string='Plans')
    stakeholder_ids = fields.One2many('space.stakeholder', 'space_id', string='Stakeholders')
    member_ids = fields.One2many('space.member', 'space_id', string='Members')
    # Removed owner field
    company_id = fields.Many2one('res.partner', string='Company', required=True, tracking=True, domain=[('is_company', '=', True)])
    display_name = fields.Char(string='Display Name', compute='_compute_display_name', store=True)
    
    # Computed fields for members
    member_count = fields.Integer(string='Member Count', compute='_compute_member_count')
    current_member_count = fields.Integer(string='Current Member Count', compute='_compute_member_count')

    @api.depends('company_id', 'type_id')
    def _compute_display_name(self):
        for rec in self:
            company_name = rec.company_id.name if rec.company_id else ''
            type_name = rec.type_id.name if rec.type_id else ''
            rec.display_name = f"{company_name} - {type_name}" if company_name and type_name else company_name or type_name

    @api.depends('member_ids')
    def _compute_member_count(self):
        for record in self:
            record.member_count = len(record.member_ids)
            record.current_member_count = len(record.member_ids.filtered('active'))

    def action_view_plans(self):
        """Open the list of plans for this space"""
        return {
            'type': 'ir.actions.act_window',
            'name': f'Plans - {self.display_name}',
            'res_model': 'space.plan',
            'view_mode': 'list,form',
            'domain': [('space_id', '=', self.id)],
            'context': {'default_space_id': self.id},
        }

    def action_view_stakeholders(self):
        """Open the list of stakeholders for this space"""
        return {
            'type': 'ir.actions.act_window',
            'name': f'Stakeholders - {self.display_name}',
            'res_model': 'space.stakeholder',
            'view_mode': 'list,form',
            'domain': [('space_id', '=', self.id)],
            'context': {'default_space_id': self.id},
        }

    def action_view_members(self):
        """Open the list of members for this space"""
        return {
            'type': 'ir.actions.act_window',
            'name': f'Members - {self.display_name}',
            'res_model': 'space.member',
            'view_mode': 'list',
            'domain': [('space_id', '=', self.id)],
            'context': {'default_space_id': self.id},
        }
    
    def is_user_member(self, user=None):
        """Check if a user is a member of this space"""
        if not user:
            user = self.env.user
        return bool(self.member_ids.filtered(lambda m: m.user_id.id == user.id and m.active))
    
    def get_user_member_role(self, user=None):
        """Get the role of a user in this space"""
        if not user:
            user = self.env.user
        member = self.member_ids.filtered(lambda m: m.user_id.id == user.id and m.active)
        return member.role_id if member else False
