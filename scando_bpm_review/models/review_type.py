from odoo import api, fields, models, _
from odoo.exceptions import ValidationError

class ReviewType(models.Model):
    _name = 'review.type'
    _description = 'Review Type'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char('Name', required=True)
    version = fields.Char('Version')
    line_ids = fields.One2many('review.type.line', 'review_type_id', 'Metrics')
    total_weight = fields.Float('Total Weight (%)', compute='_compute_total_weight', store=True)

    @api.depends('line_ids.weight')
    def _compute_total_weight(self):
        for record in self:
            record.total_weight = sum(record.line_ids.mapped('weight'))

    @api.constrains('line_ids', 'line_ids.weight')
    def _check_total_weight(self):
        for record in self:
            total = sum(record.line_ids.mapped('weight'))
            if record.line_ids and abs(total - 100) > 0.01:  # Using small epsilon for float comparison
                raise ValidationError(_('The total weight of all metrics must equal 100% (current: %.2f%)') % total)

class ReviewTypeLine(models.Model):
    _name = 'review.type.line'
    _description = 'Review Type Line'

    name = fields.Char('Metric Name', required=True)
    weight = fields.Float('Weight (%)', required=True, help="Weight percentage for this metric. The sum of all weights must equal 100%.")
    review_type_id = fields.Many2one('review.type', 'Review Type', required=True, ondelete='cascade')
