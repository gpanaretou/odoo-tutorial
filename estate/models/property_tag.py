from odoo import fields, models

class PropertyTag(models.Model):
    _name = "estate.property.tag"
    _description = "Tags explaining a property"
    _order = "name"
    
    name = fields.Char('Tag', required=True, translate=True)
    color = fields.Integer('Color')

    _check_name = models.Constraint(
        'UNIQUE(name)',
        'Tag name must be unique'
    )