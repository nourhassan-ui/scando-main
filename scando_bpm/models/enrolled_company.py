from odoo import models, fields, api


class EnrolledCompany(models.Model):
    _name = 'bmp.enrolled.company'
    _description = 'Enrolled Company'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'enrollment_date desc, name'

    name = fields.Char(
        string='Company Name',
        related='partner_id.name',
        store=True,
        readonly=True
    )
    
    partner_id = fields.Many2one(
        'res.partner',
        string='Company',
        required=True,
        domain=[('is_company', '=', True)],
        ondelete='cascade',
        tracking=True
    )
    
    enrollment_date = fields.Date(
        string='Enrollment Date',
        required=True,
        default=fields.Date.context_today,
        tracking=True
    )
    
    description = fields.Html(
        string='Description',
        help='Description of the company and enrollment details'
    )
    
    active = fields.Boolean(
        string='Active',
        default=True,
        tracking=True
    )
    
    # Additional useful fields
    email = fields.Char(
        string='Email',
        related='partner_id.email',
        readonly=True
    )
    
    phone = fields.Char(
        string='Phone',
        related='partner_id.phone',
        readonly=True
    )
    
    website = fields.Char(
        string='Website',
        related='partner_id.website',
        readonly=True
    )
    
    country_id = fields.Many2one(
        'res.country',
        string='Country',
        related='partner_id.country_id',
        readonly=True
    )
    
    # Statistics and relationships
    business_line_ids = fields.One2many(
        'bpm.business.line',
        'enrolled_company_id',
        string='Business Lines'
    )
    
    business_line_count = fields.Integer(
        string='Business Lines',
        compute='_compute_business_line_count'
    )
    
    @api.depends('business_line_ids')
    def _compute_business_line_count(self):
        for record in self:
            record.business_line_count = len(record.business_line_ids)
    
    @api.constrains('partner_id')
    def _check_unique_partner(self):
        for record in self:
            if record.partner_id:
                existing = self.search([
                    ('partner_id', '=', record.partner_id.id),
                    ('id', '!=', record.id)
                ])
                if existing:
                    raise models.ValidationError(
                        f"Company '{record.partner_id.name}' is already enrolled in the program."
                    )
    
    def action_view_business_lines(self):
        """Smart button action to view business lines for this company"""
        return {
            'name': 'Business Lines',
            'type': 'ir.actions.act_window',
            'res_model': 'bpm.business.line',
            'view_mode': 'list,form',
            'domain': [('enrolled_company_id', '=', self.id)],
            'context': {'default_enrolled_company_id': self.id},
        }
