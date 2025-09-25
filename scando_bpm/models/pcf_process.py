from odoo import models, fields, api

class PCFProcess(models.Model):
    _name = 'pcf.process'
    _description = 'PCF Process'
    _inherit = ['mail.thread', 'mail.activity.mixin']  # Restored with renamed fields to avoid conflict
    _rec_name = 'complete_name'

    name = fields.Char(string='Process Name', required=True, tracking=True)
    group_id = fields.Many2one('pcf.group', string='Group', required=True, tracking=True)
    description = fields.Text(string='Description', tracking=True)
    reference = fields.Char(string='Reference', tracking=True, size=6,
                          help="Reference information for this process (6 characters)")

    complete_name = fields.Char(
        'Complete Name', compute='_compute_complete_name', store=True)

    pcf_id = fields.Many2one(
        'pcf', 
        string='PCF', 
        related='group_id.category_id.pcf_id', 
        store=True, 
        readonly=True
    )
    
    # Relationship to activities
    pcf_activity_ids = fields.One2many(
        'pcf.activity',
        'process_id',
        string='PCF Activities'
    )
    
    pcf_activity_count = fields.Integer(
        string='PCF Activity Count',
        compute='_compute_pcf_activity_count'
    )
    
    @api.depends('pcf_activity_ids')
    def _compute_pcf_activity_count(self):
        for process in self:
            process.pcf_activity_count = len(process.pcf_activity_ids)

    @api.depends('name', 'reference')
    def _compute_complete_name(self):
        for process in self:
            if process.reference:
                process.complete_name = f"{process.reference} | {process.name}"
            else:
                process.complete_name = process.name

    def action_view_activities(self):
        """Action to view activities for this process"""
        self.ensure_one()
        return {
            'name': f'Activities for {self.complete_name}',
            'type': 'ir.actions.act_window',
            'res_model': 'pcf.activity',
            'view_mode': 'list,form',
            'domain': [('process_id', '=', self.id)],
            'context': {'default_process_id': self.id},
        }
