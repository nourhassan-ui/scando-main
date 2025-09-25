from odoo import models, fields, api
from odoo.exceptions import ValidationError

class OperationsReviewLineMetricLine(models.Model):
    _name = 'bpm.operations_review_line.metric.line'
    _description = 'Review Line Metric Line'
    _rec_name = 'metric_id'

    review_line_id = fields.Many2one('bpm.operations_review.line', string='Review Line', required=True)
    metric_id = fields.Many2one('review.type.line', string='Metric', required=True)
    score = fields.Float('Score', help="Score between 0 and 100")
    weight = fields.Float('Weight (%)', related='metric_id.weight', store=True, readonly=True)
    overall_score = fields.Float('Overall Score', compute='_compute_overall_score', store=True)
    notes = fields.Text('Notes')

    @api.constrains('score')
    def _check_score_range(self):
        for record in self:
            if record.score < 0 or record.score > 100:
                raise ValidationError("Score must be between 0 and 100.")

    @api.depends('score', 'weight')
    def _compute_overall_score(self):
        for record in self:
            record.overall_score = (record.score * record.weight) / 100
