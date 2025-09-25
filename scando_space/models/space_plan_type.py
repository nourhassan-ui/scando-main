from odoo import models, fields, _
from odoo.exceptions import UserError

class PlanType(models.Model):
    _name = 'space.plan.type'
    _description = 'Plan Type'
    _inherit = ['mail.thread']

    name = fields.Char(string='Name', required=True, tracking=True)
    definition = fields.Text(string='Definition', tracking=True)
    active = fields.Boolean(string='Active', default=True, tracking=True)
    plan_ids = fields.One2many('space.plan', 'plan_type_id', string='Plans')
    
    def unlink(self):
        """Override unlink to prevent deletion if plan type is assigned to any plan"""
        for record in self:
            plans_count = self.env['space.plan'].search_count([('plan_type_id', '=', record.id)])
            if plans_count > 0:
                raise UserError(_('Cannot delete Plan Type "%s" because it is assigned to %d plan(s). Please reassign or delete the related plans first.') % (record.name, plans_count))
        return super().unlink()
