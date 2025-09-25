from odoo import models, fields, api, _
from odoo.exceptions import UserError

class Plan(models.Model):
    _name = 'space.plan'
    _description = 'Plan'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Name', required=True, tracking=True)
    space_id = fields.Many2one('space.space', string='Space', required=True, ondelete='cascade', tracking=True)
    plan_type_id = fields.Many2one('space.plan.type', string='Plan Type', required=True, tracking=True)
    owner_id = fields.Many2one('res.users', string='Owner', required=True, default=lambda self: self.env.user, tracking=True)
    start_date = fields.Date(string='Start Date', tracking=True)
    end_date = fields.Date(string='End Date', tracking=True)
    project_id = fields.Many2one('project.project', string='Project', optional=True, tracking=True)
    project_stage_id = fields.Many2one(related='project_id.stage_id', string='Project Stage', readonly=True, store=False)
    # Helper field for domain filtering
    available_project_ids = fields.Many2many('project.project', compute='_compute_available_projects', string='Available Projects')
    state = fields.Selection([
        ('draft', 'Draft'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
    ], string='State', default='draft', tracking=True)
    content_html = fields.Html(string='Content', tracking=True)
    
    @api.depends('project_id')
    def _compute_available_projects(self):
        """Compute available projects for selection"""
        for record in self:
            # Get all projects that are not assigned to any plan
            unassigned_projects = self.env['project.project'].search([('plan_id', '=', False)])
            # If this plan has a project, include it in the available list
            if record.project_id:
                available_projects = unassigned_projects | record.project_id
            else:
                available_projects = unassigned_projects
            record.available_project_ids = available_projects
    
    @api.constrains('project_id')
    def _check_project_plan_uniqueness(self):
        """Ensure each project can only be assigned to one plan"""
        for record in self:
            if record.project_id:
                other_plans = self.search([
                    ('project_id', '=', record.project_id.id),
                    ('id', '!=', record.id)
                ])
                if other_plans:
                    raise UserError(_('Project "%s" is already assigned to plan "%s" in space "%s". Each project can only be assigned to one plan. Please choose a different project or unassign it from the other plan first.') % (
                        record.project_id.name, 
                        other_plans[0].name, 
                        other_plans[0].space_id.name
                    ))
    
    @api.model
    def create(self, vals):
        """Override create to set plan_id on project when project_id is set"""
        result = super().create(vals)
        if result.project_id:
            result.project_id.plan_id = result.id
        return result
    
    def write(self, vals):
        """Override write to maintain project-plan relationship"""
        if 'project_id' in vals:
            # Remove old relationship
            old_projects = self.mapped('project_id')
            for project in old_projects:
                if project.plan_id.id == self.id:
                    project.plan_id = False
            
            # Set new relationship
            result = super().write(vals)
            for record in self:
                if record.project_id:
                    record.project_id.plan_id = record.id
            return result
        return super().write(vals)
    
    def unlink(self):
        """Override unlink to clean up project relationship"""
        projects = self.mapped('project_id')
        for project in projects:
            if project.plan_id.id in self.ids:
                project.plan_id = False
        return super().unlink()
    
    def action_confirm(self):
        """Confirm the plan and set state to in_progress"""
        if not self.project_id:
            raise UserError(_('You cannot confirm a plan without assigning a project. Please set a project before confirming.'))
        self.write({'state': 'in_progress'})
        
    def action_done(self):
        """Mark the plan as completed"""
        self.write({'state': 'completed'})
        
    def action_cancel(self):
        """Cancel the plan and set state back to draft"""
        self.write({'state': 'draft'})
    
    @api.model
    def get_available_projects(self):
        """Get list of projects that are not assigned to any plan"""
        return self.env['project.project'].search([('plan_id', '=', False)])
    
    def get_project_domain(self):
        """Get domain for project field to show only available projects"""
        if self.id:
            # For existing records, show unassigned projects OR the currently assigned project
            return ['|', ('plan_id', '=', False), ('plan_id', '=', self.id)]
        else:
            # For new records, show only unassigned projects
            return [('plan_id', '=', False)]
