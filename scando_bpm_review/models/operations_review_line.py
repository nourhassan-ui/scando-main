from odoo import models, fields, api
from odoo.exceptions import UserError

class OperationsReviewLine(models.Model):
    _name = 'bpm.operations_review.line'
    _description = 'Operations Review Line'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _rec_name = 'display_name'

    review_id = fields.Many2one('bpm.operations_review', string='Review',
                               ondelete='cascade', required=True)
    operation_id = fields.Many2one('bpm.business.line.operations', string='Operation',
                                  ondelete='restrict', required=True)
    notes = fields.Html(string='Review Notes')
    status = fields.Selection([
        ('pending', 'Pending Review'),
        ('in_progress', 'Under Review'),
        ('completed', 'Reviewed'),
    ], string='Status', default='pending')
    review_type_id = fields.Many2one(related='review_id.review_type_id', 
                                    string='Review Type', store=True, readonly=True)
    bpm_operations_review_line_metric_line_ids = fields.One2many(
        'bpm.operations_review_line.metric.line',
        'review_line_id',
        string='Metric Lines'
    )
    digital_tool_ids = fields.Many2many('bpm.digital.tools', string='Digital Tools',
                                       help="Digital tools used in this process")
    display_name = fields.Char(string='Display Name', compute='_compute_display_name', store=True)
    total_score = fields.Float('Total Score', compute='_compute_total_score', store=True)

    @api.depends('review_id.name', 'operation_id.display_name')
    def _compute_display_name(self):
        for record in self:
            if record.review_id and record.operation_id:
                record.display_name = f"{record.review_id.name} - {record.operation_id.display_name}"
            else:
                record.display_name = "Draft Review Line"

    @api.depends('bpm_operations_review_line_metric_line_ids.overall_score')
    def _compute_total_score(self):
        for record in self:
            record.total_score = sum(record.bpm_operations_review_line_metric_line_ids.mapped('overall_score'))

    def action_view_operation(self):
        """Opens the related operation in a form view."""
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'bpm.operations_review.line',
            'res_id': self.id,
            'view_mode': 'form',
            'view_id': self.env.ref('scando_bpm_review.view_operations_review_line_form').id,
            'target': 'current',
        }

    def action_start_review(self):
        """Set status to 'Under Review' and create metric lines based on review type."""
        for line in self:
            if not line.digital_tool_ids:
                raise UserError("Please select at least one Digital Tool before starting the review.")
            if line.status == 'pending':
                # Update status
                line.write({'status': 'in_progress'})
                # Create metric lines if they don’t exist
                existing_metrics = line.bpm_operations_review_line_metric_line_ids.mapped('metric_id')
                metrics_to_create = line.review_type_id.line_ids - existing_metrics
                if metrics_to_create:
                    metric_lines = [
                        {
                            'review_line_id': line.id,
                            'metric_id': metric.id,
                        }
                        for metric in metrics_to_create
                    ]
                    self.env['bpm.operations_review_line.metric.line'].create(metric_lines)

    def action_generate_context_notes(self):
        """Generates a context prompt for AI based on the review line details."""
        for line in self:
            # Fetch Process Details
            process_name = line.operation_id.operation_id.name or "N/A"
            process_description = line.operation_id.operation_id.description or "No description provided."

            # Fetch Digital Tools
            digital_tools = ", ".join(line.digital_tool_ids.mapped('name')) or "None specified"

            # Fetch Metrics Details
            metrics_details = []
            for metric_line in line.bpm_operations_review_line_metric_line_ids:
                metric_name = metric_line.metric_id.name or "Unnamed Metric"
                score = f"{metric_line.score * 100:.0f}%" # Assuming score is 0-1 float
                metric_notes = metric_line.notes or "No specific notes."
                metrics_details.append(
                    f"- Metric: {metric_name}\n  Score: {score}\n  Notes: {metric_notes}"
                )
            metrics_summary = "\n".join(metrics_details) if metrics_details else "No metrics assessed."

            # Construct the prompt
            prompt = f"""
## AI Prompt: Generate Assessment Report

**Objective:** Write a comprehensive assessment report based on the following context regarding the review of a business process operation and its associated digital tools.

**Context:**

**1. Process Information:**
   - **Process Name:** {process_name}
   - **Description:** {process_description}

**2. Digital Tools Used:**
   - {digital_tools}

**3. Assessment Metrics:**
{metrics_summary}

**Task:**
Based on the provided context, generate a detailed report summarizing the assessment findings. Focus on the performance indicated by the metrics, the role of the digital tools, and any observations noted. Structure the report clearly.
"""
            # Update the notes field
            line.write({'notes': prompt})

    def action_mark_as_done(self):
        """Sets the status of the review line to 'Reviewed'."""
        for line in self:
            if line.status == 'in_progress':
                line.write({'status': 'completed'})
