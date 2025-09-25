from odoo import models, fields, api, _
from odoo.exceptions import UserError

class SpaceMemberRole(models.Model):
    _name = 'space.member.role'
    _description = 'Space Member Role'
    _inherit = ['mail.thread']
    _order = 'sequence, name'

    name = fields.Char(string='Role Name', required=True, tracking=True)
    description = fields.Text(string='Description', tracking=True)
    sequence = fields.Integer(string='Sequence', default=10, tracking=True)
    active = fields.Boolean(string='Active', default=True, tracking=True)
    color = fields.Integer(string='Color', default=1)
    
    # Relations
    member_ids = fields.One2many('space.member', 'role_id', string='Members')
    member_count = fields.Integer(string='Member Count', compute='_compute_member_count', store=True)
    
    _sql_constraints = [
        ('unique_name', 'UNIQUE(name)', 'Role name must be unique!'),
    ]
    
    @api.depends('member_ids')
    def _compute_member_count(self):
        for record in self:
            record.member_count = len(record.member_ids)
    
    def unlink(self):
        """Override unlink to prevent deletion if role is assigned to any member"""
        for record in self:
            if record.member_count > 0:
                raise UserError(_('Cannot delete role "%s" because it is assigned to %d member(s). Please reassign or remove the members first.') % (record.name, record.member_count))
        return super().unlink()
    
    @api.model
    def create_default_roles(self):
        """Create default functional member roles"""
        default_roles = [
            {
                'name': 'Project Coordinator',
                'description': 'Coordinates project activities and ensures smooth execution',
                'sequence': 1,
                'color': 1,
            },
            {
                'name': 'Strategist',
                'description': 'Provides strategic direction and long-term planning',
                'sequence': 2,
                'color': 2,
            },
            {
                'name': 'Product Owner',
                'description': 'Defines product requirements and priorities',
                'sequence': 3,
                'color': 3,
            },
            {
                'name': 'Functional Consultant',
                'description': 'Provides domain expertise and functional guidance',
                'sequence': 4,
                'color': 4,
            },
            {
                'name': 'Technical Lead',
                'description': 'Leads technical implementation and architecture decisions',
                'sequence': 5,
                'color': 5,
            },
            {
                'name': 'Business Analyst',
                'description': 'Analyzes business requirements and processes',
                'sequence': 6,
                'color': 6,
            },
            {
                'name': 'Team Member',
                'description': 'General team member contributing to space activities',
                'sequence': 7,
                'color': 7,
            },
        ]
        
        for role_data in default_roles:
            existing = self.search([('name', '=', role_data['name'])], limit=1)
            if not existing:
                self.create(role_data)
        
        return True
    
    def action_view_members(self):
        """View members with this role"""
        return {
            'type': 'ir.actions.act_window',
            'name': f'Members with role: {self.name}',
            'res_model': 'space.member',
            'view_mode': 'list,form',
            'domain': [('role_id', '=', self.id)],
            'context': {'default_role_id': self.id},
        }
