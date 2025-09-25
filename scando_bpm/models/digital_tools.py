from odoo import models, fields, api

class DigitalTools(models.Model):
    _name = 'bpm.digital.tools'
    _description = 'Digital Tools Master Data'
    
    name = fields.Char(string='Tool Name', required=True)
    developer_id = fields.Many2one('res.partner', string='Developer/Publisher', required=True)
    release_date = fields.Date(string='Initial Release Date')
    
    category = fields.Selection([
        ('erp', 'ERP System'),
        ('crm', 'Customer Relationship Management'),
        ('pm', 'Project Management'),
        ('doc', 'Document Management'),
        ('collab', 'Collaboration Tools'),
        ('auto', 'Process Automation'),
        ('bi', 'Business Intelligence'),
        ('other', 'Other')
    ], string='Category', required=True)
    
    technology = fields.Selection([
        ('desktop', 'Desktop Application'),
        ('web', 'Web Based'),
        ('mobile', 'Mobile App'),
        ('hybrid', 'Hybrid'),
    ], string='Technology Type', required=True)
    
    description = fields.Text(string='Description')
    active = fields.Boolean(default=True)