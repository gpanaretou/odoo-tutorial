from odoo import fields, models

class PropertyTag(models.Model):
    _name = "estate.property.tag"
    _description = "Tags explaining a property"
    
    name = fields.Char('Tag', required=True, translate=True)