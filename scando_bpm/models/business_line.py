from odoo import models, fields, api

class BusinessLine(models.Model):
    _name = 'bpm.business.line'
    _description = 'Business Lines'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Name', required=True)
    enrolled_company_id = fields.Many2one(
        'bmp.enrolled.company', 
        string='Company',
        required=True,
        domain=[('active', '=', True)]
    )
    # Keep company_id as a related field for backward compatibility and easier access
    company_id = fields.Many2one(
        'res.partner',
        string='Partner Company',
        related='enrolled_company_id.partner_id',
        store=True,
        readonly=True
    )
    pcf_id = fields.Many2one('pcf', string='PCF', required=True, tracking=True)
    description = fields.Text(string='Description')

    operation_count = fields.Integer(
        string='Operation Count',
        compute='_compute_operation_count',
        store=False
    )

    business_line_operations = fields.Many2many(
        'bpm.business.line.operations',
        compute='_compute_business_line_operations',
        store=False
    )

    def _compute_operation_count(self):
        for record in self:
            record.operation_count = self.env['bpm.business.line.operations'].search_count([
                ('business_line_id', '=', record.id)
            ])

    def _compute_business_line_operations(self):
        for record in self:
            record.business_line_operations = self.env['bpm.business.line.operations'].search([
                ('business_line_id', '=', record.id)
            ])

    def open_operations(self):
        """Open the operations related to this business line."""
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': f'Operations for {self.name}',
            'res_model': 'bpm.business.line.operations',
            'view_mode': 'list',
            'domain': [('business_line_id', '=', self.id)],
            'context': {'default_business_line_id': self.id},
            'target': 'current',
            'view_id': self.env.ref('scando_bpm.view_business_line_operations_list').id,
        }

    def action_mass_add_operations(self):
        """Open the mass add operations wizard."""
        self.ensure_one()
        # Get existing operations
        existing_ops = self.env['bpm.business.line.operations'].search([
            ('business_line_id', '=', self.id)
        ]).mapped('operation_id.id')
        
        return {
            'name': 'Add Operations',
            'type': 'ir.actions.act_window',
            'res_model': 'mass.add.operations.wizard',
            'view_mode': 'form',
            'view_id': self.env.ref('scando_bpm.view_mass_add_operations_wizard_form').id,
            'target': 'new',
            'context': {
                'default_business_line_id': self.id,
                'business_line_operations': existing_ops,
                'pcf_id': self.pcf_id.id,
            }
        }

    def action_view_operations(self):
        self.ensure_one()
        return {
            'name': 'Operations',
            'type': 'ir.actions.act_window',
            'res_model': 'bpm.business.line.operations',
            'view_mode': 'list,form',
            'domain': [('business_line_id', '=', self.id)],
            'context': {'default_business_line_id': self.id},
        }