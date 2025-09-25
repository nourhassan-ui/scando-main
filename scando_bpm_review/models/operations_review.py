from odoo import models, fields, api, _
from odoo.exceptions import UserError

class OperationsReview(models.Model):
    _name = 'bpm.operations_review'
    _description = 'Operations Review'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Review Name', required=True, tracking=True)
    scheduled_date = fields.Date(string='Scheduled Date', tracking=True)
    review_date = fields.Date(string='Actual Review Date', tracking=True)
    responsible_id = fields.Many2one('res.users', string='Responsible', tracking=True,
                                   default=lambda self: self.env.user)
    status = fields.Selection([
        ('draft', 'Draft'),
        ('scheduled', 'Scheduled'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed')
    ], string='Status', default='draft', tracking=True)
    review_lines = fields.One2many('bpm.operations_review.line', 'review_id', 
                                  string='Review Lines')
    business_line_id = fields.Many2one('bpm.business.line', string='Business Line',
                                      tracking=True)
    review_type_id = fields.Many2one('review.type', string='Review Type', 
                                    tracking=True, required=True)

    def action_schedule(self):
        """Change status to scheduled and validate required fields."""
        for record in self:
            if not record.scheduled_date:
                raise UserError(_("Scheduled date is required to schedule the review."))
            if not record.responsible_id:
                raise UserError(_("Responsible person is required to schedule the review."))
            if not record.business_line_id:
                raise UserError(_("Business Line is required to schedule the review."))
            
            # Get all operations for this business line
            operations = self.env['bpm.business.line.operations'].search([
                ('business_line_id', '=', record.business_line_id.id)
            ])
            
            # Create review lines for each operation
            review_line_vals = []
            for operation in operations:
                review_line_vals.append({
                    'review_id': record.id,
                    'operation_id': operation.id,  # Changed: Use the business_line_operations record id
                })
            
            if review_line_vals:
                self.env['bpm.operations_review.line'].create(review_line_vals)
            
            record.write({'status': 'scheduled'})
        return True

    def action_reset_draft(self):
        """Reset the review back to draft status and clear all review lines."""
        for record in self:
            # Allow reset from 'scheduled' or 'in_progress'
            if record.status not in ('scheduled', 'in_progress'):
                raise UserError(_("Only scheduled or in-progress reviews can be reset to draft."))
            
            # Explicitly delete metric lines first, then review lines
            for line in record.review_lines:
                line.bpm_operations_review_line_metric_line_ids.unlink()
            record.review_lines.unlink() # Now this should work

            record.write({'status': 'draft'})
        return True

    def action_start_review(self):
        """Change status to In Progress and set the actual review date."""
        for record in self:
            if record.status != 'scheduled':
                raise UserError(_("Only scheduled reviews can be started."))
            record.write({
                'status': 'in_progress',
                'review_date': fields.Date.today()
            })
        return True

    def action_complete_review(self):
        """Mark the review as completed if all lines are reviewed."""
        for record in self:
            if record.status != 'in_progress':
                raise UserError(_("Only in-progress reviews can be completed."))

            all_lines_completed = True
            if not record.review_lines:
                 raise UserError(_("There are no review lines to complete."))
                 
            for line in record.review_lines:
                # Assuming the status field in bpm.operations_review.line 
                # uses 'completed' for the completed state.
                if line.status != 'completed': 
                    all_lines_completed = False
                    break
            
            if all_lines_completed:
                record.write({'status': 'completed'})
            else:
                raise UserError(_("Not all review lines are completed. Please review all lines before completing."))
        return True
