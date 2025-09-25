from odoo import models, fields, api, _
from odoo.exceptions import ValidationError

class ProjectProject(models.Model):
    _inherit = 'project.project'

    # Change to Many2one to enforce one plan per project
    plan_id = fields.Many2one('space.plan', string='Plan', tracking=True)
    space_id = fields.Many2one(related='plan_id.space_id', string='Space', readonly=True, store=True)
    
    # Keep the old fields for compatibility but mark as deprecated
    plan_ids = fields.One2many('space.plan', 'project_id', string='Plans (Deprecated)')
    space_ids = fields.One2many('space.space', compute='_compute_space_ids', string='Related Spaces (Deprecated)', store=False)
    
    @api.constrains('plan_id')
    def _check_plan_project_uniqueness(self):
        """Ensure each plan can only be assigned to one project"""
        for record in self:
            if record.plan_id:
                other_projects = self.search([
                    ('plan_id', '=', record.plan_id.id),
                    ('id', '!=', record.id)
                ])
                if other_projects:
                    raise ValidationError(_('Plan "%s" is already assigned to project "%s". Each plan can only be assigned to one project.') % (record.plan_id.name, other_projects[0].name))
    
    def _compute_space_ids(self):
        """Compute the spaces related to this project through plans (legacy)"""
        for project in self:
            spaces = project.plan_ids.mapped('space_id')
            project.space_ids = spaces
    
    def migrate_legacy_plans(self):
        """Migration method to convert One2many to Many2one relationship"""
        for project in self:
            if project.plan_ids and not project.plan_id:
                # Take the first plan as the primary one
                primary_plan = project.plan_ids[0]
                project.plan_id = primary_plan.id
    
    def unlink(self):
        """Override unlink to prevent deletion of projects assigned to plans"""
        for project in self:
            if project.plan_id:
                raise ValidationError(_('Cannot delete project "%s" because it is assigned to plan "%s" in space "%s". Please remove the plan assignment first or delete the plan.') % (
                    project.name, 
                    project.plan_id.name, 
                    project.plan_id.space_id.name
                ))
        return super().unlink()
    
    def can_be_deleted(self):
        """Check if project can be deleted (not assigned to any plan)"""
        return not bool(self.plan_id)
    
    def get_deletion_warning(self):
        """Get warning message for deletion attempt"""
        if self.plan_id:
            return _('This project is assigned to plan "%s" in space "%s" and cannot be deleted. Please remove the plan assignment first.') % (
                self.plan_id.name, 
                self.plan_id.space_id.name
            )
        return False
    
    def action_view_plan(self):
        """Open the assigned plan"""
        if self.plan_id:
            return {
                'type': 'ir.actions.act_window',
                'name': f'Plan - {self.plan_id.name}',
                'res_model': 'space.plan',
                'view_mode': 'form',
                'res_id': self.plan_id.id,
                'target': 'current',
            }
        return False
