from odoo import api, fields, models, exceptions

class Property(models.Model):
    _name = "estate.property"
    _description = "Estate Property"
    _order = "sequence"

    name = fields.Char('Title', required=True, translate=True)
    description = fields.Text('Description of the Estate', required=True, translate=True)
    postcode = fields.Char(required=True)
    date_availability = fields.Date(required=False, copy=False, default=fields.Date.today())
    expected_price = fields.Float('Expected Price', required=True)
    selling_price = fields.Float('Selling Price', readonly=True, copy=False)
    bedrooms = fields.Integer('Bedrooms', required=True, default=2)
    living_area = fields.Integer('Living Area Size', required=True)
    facades = fields.Integer('Facades', required=False)
    garage = fields.Boolean('Garage', required=True)
    garden = fields.Boolean('Garden', required=True)
    garden_area = fields.Integer('Garden area', required=False)
    garden_orientation = fields.Selection(selection=[('north', 'North'), 
                                                     ('south', 'South'), 
                                                     ('east', 'East'), 
                                                     ('west', 'West')]
                                        )
    sequence = fields.Integer('Sequence', default=10)

    state = fields.Selection(selection=[('new', 'New'),
                                        ('offer', 'Offer'),
                                        ('received', 'Received'),
                                        ('offer_accepted', 'Offer Accepted'),
                                        ('sold', 'Sold'),
                                        ('cancelled', 'Cancelled')],
                                        required=True, copy=False, default='new')
    active = fields.Boolean(default=False)

    total_area = fields.Integer("Total area", 
                                compute="_compute_total_area")

    best_price = fields.Float("Best price", 
                              compute="_compute_best_price")

    # compute fields
    @api.depends("living_area", "garden_area")
    def _compute_total_area(self):
        for record in self:
            self.total_area = self.living_area + self.garden_area


    # relations
    property_type_id = fields.Many2one("estate.property.type", string="Property Type")
    buyer_id = fields.Many2one("res.partner", string="Buyer", copy=False)
    salesperson_id = fields.Many2one("res.users", string="Salesperson", default=lambda self: self.env.user)

    tag_ids = fields.Many2many("estate.property.tag", string="Tags")
    offer_ids = fields.One2many("estate.property.offer", "property_id", string="Offers")


    @api.depends("offer_ids.price")
    def _compute_best_price(self):
        for record in self:
            record.best_price = max([p.price for p in record.offer_ids], default=0)

    @api.onchange("garden")
    def _onchange_garden(self):
        if self.garden is True:
            self.garden_area = 10
            self.garden_orientation = 'north'
        else:
            self.garden_area = 0
            self.garden_orientation = None

    def action_sold(self):
        if self.state == "cancelled":
            raise exceptions.UserError("A cancelled property cannot be sold")
        elif self.offer_ids is None:
            raise exceptions.UserError("No offers exist for this property")
        else:
            self.state = "sold"
        return True

    def action_cancelled(self):
        if self.state == "sold" or self.offer_ids is None:
            raise exceptions.UserError("A sold property cannot be cancelled")
        else:
            self.state = "cancelled"

        return True

    _sql_constraints = [
            ('check_price', 'CHECK(price > 0)', 'Price must be larger than 0.'),
        ]
