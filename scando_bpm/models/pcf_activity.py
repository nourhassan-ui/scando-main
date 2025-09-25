from odoo import models, fields, api


class PCFActivity(models.Model):
    _name = 'pcf.activity'
    _description = 'PCF Activity'
    _inherit = ['mail.thread', 'mail.activity.mixin']  # Restored - conflict was with pcf_process field names
    _rec_name = 'complete_name'

    name = fields.Char(string='Activity Name', required=True, tracking=True)
    process_id = fields.Many2one('pcf.process', string='Process', required=True, tracking=True)
    description = fields.Text(string='Description', tracking=True)
    reference = fields.Char(string='Reference', tracking=True, size=8,
                          help="Reference information for this activity (8 characters)")

    complete_name = fields.Char(
        'Complete Name', compute='_compute_complete_name', store=True)

    # Related fields for easier access
    group_id = fields.Many2one(
        'pcf.group', 
        string='Group', 
        related='process_id.group_id', 
        store=True, 
        readonly=True
    )
    
    category_id = fields.Many2one(
        'pcf.category', 
        string='Category', 
        related='process_id.group_id.category_id', 
        store=True, 
        readonly=True
    )
    
    pcf_id = fields.Many2one(
        'pcf', 
        string='PCF', 
        related='process_id.group_id.category_id.pcf_id', 
        store=True, 
        readonly=True
    )

    @api.depends('name', 'reference')
    def _compute_complete_name(self):
        for activity in self:
            if activity.reference:
                activity.complete_name = f"{activity.reference} | {activity.name}"
            else:
                activity.complete_name = activity.name
