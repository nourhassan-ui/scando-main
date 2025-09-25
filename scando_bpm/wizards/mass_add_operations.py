from odoo import models, fields, api

# Define a transient model for the wizard (temporary model that gets cleared periodically)
class MassAddOperationsWizard(models.TransientModel):
    _name = 'mass.add.operations.wizard'
    _description = 'Mass Add Operations Wizard'

    # Define wizard fields
    business_line_id = fields.Many2one('bpm.business.line', string='Business Line', required=True)
    operation_ids = fields.Many2many('pcf.activity', string='Activities')
    business_line_operations = fields.Many2many(
        'pcf.activity',
        compute='_compute_business_line_operations',
        store=False
    )

    @api.depends('business_line_id')
    def _compute_business_line_operations(self):
        for wizard in self:
            wizard.business_line_operations = self.env['bpm.business.line.operations'].search([
                ('business_line_id', '=', wizard.business_line_id.id)
            ]).mapped('operation_id')

    def action_add_operations(self):
        # Find operations that are already linked to this business line
        existing_operations = self.env['bpm.business.line.operations'].search([
            ('business_line_id', '=', self.business_line_id.id),
            ('operation_id', 'in', self.operation_ids.ids)
        ]).mapped('operation_id')
        
        # Filter out existing operations to get only new ones
        new_operations = self.operation_ids - existing_operations
        operations_to_create = []
        
        # Prepare data for creating new operation links
        for operation in new_operations:
            operations_to_create.append({
                'business_line_id': self.business_line_id.id,
                'operation_id': operation.id,
            })
            
        # Create new operation links if any
        if operations_to_create:
            self.env['bpm.business.line.operations'].create(operations_to_create)
            
        # Prepare success message with operation counts
        skipped_count = len(self.operation_ids) - len(new_operations)
        message = f"Added {len(new_operations)} activities."
        if skipped_count:
            message += f" ({skipped_count} activities were already added and skipped)"
            
        # Return notification action to display the result
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Success',
                'message': message,
                'type': 'success',
                'sticky': False,
            }
        }
