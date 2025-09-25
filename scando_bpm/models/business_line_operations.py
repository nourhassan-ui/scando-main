from odoo import models, fields, api

class BusinessLineOperations(models.Model):
    _name = 'bpm.business.line.operations'
    _description = 'Business Line Operations'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _rec_name = 'display_name'

    business_line_id = fields.Many2one('bpm.business.line', string='Business Line', 
                                      required=True, tracking=True)
    operation_id = fields.Many2one('pcf.activity', string='Activity', 
                                  required=True, tracking=True)
    display_name = fields.Char(string='Display Name', compute='_compute_display_name', store=True)
    
    # Related fields for hierarchy context
    process_id = fields.Many2one(
        'pcf.process',
        string='Process',
        related='operation_id.process_id',
        store=True,
        readonly=True
    )
    
    process_group = fields.Many2one(
        'pcf.group',
        string='Process Group',
        related='operation_id.process_id.group_id',
        store=True,
        readonly=True
    )
    
    process_category = fields.Many2one(
        'pcf.category',
        string='Process Category',
        related='operation_id.process_id.group_id.category_id',
        store=True,
        readonly=True
    )
    
    pcf_version = fields.Char(
        string='PCF Version',
        related='operation_id.process_id.group_id.category_id.pcf_id.version',
        store=True,
        readonly=True
    )
    
    @api.depends('business_line_id.name', 'operation_id.name', 'operation_id.process_id.name')
    def _compute_display_name(self):
        for record in self:
            if record.business_line_id and record.operation_id:
                record.display_name = f"{record.business_line_id.name} - {record.operation_id.process_id.name} > {record.operation_id.name}"
            else:
                record.display_name = ''
    
    @api.model
    def action_mass_add_operations(self):
        """Open the mass add operations wizard"""
        action = {
            'name': 'Mass Add Activities',
            'type': 'ir.actions.act_window',
            'res_model': 'mass.add.operations.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': self._context,
        }
        return action
