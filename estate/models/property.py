from odoo import fields, models

class Property(models.Model):
    _name = "estate.property"
    #_description = "Propery information"
    # _order = "sequence"

    # name = fields.Char('Plan Name', required=True, translate=True)
    # description = fields.Text('Description of the Estate', required=True, translate=True)
    # postcode = fields.Char(required=True)
    # date_availability = fields.Date(required=False)
    # expected_price = fields.Float('Expected Price', required=True)
    # selling_price = fields.Float('Selling Price', required=True)
    # bedrooms = fields.Integer('Bedrooms', required=True)
    # living_area = fields.Integer('Living Area Size', required=True)
    # facades = fields.Integer('Facades', required=False)
    # garage = fields.Boolean('Garage', required=True)
    # garden = fields.Boolean('Garden', required=True)
    # garden_area = fields.Integer('Garden area', required=False)
    # garden_orientation = fields.selection('Garden Orientation', 
    #                                       selection=[('north', 'North'), 
    #                                                  ('south', 'South'), 
    #                                                  ('east', 'East'), 
    #                                                  ('west', 'West')]
    #                                     )
    # sequence = fields.Integer('Sequence', default=10)
    
    # _sql_constraints = [
    #         ('check_price', 'CHECK(price > 0)', 'Price must be larger than 0.'),
    #     ]
