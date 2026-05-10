from datetime import timedelta
from odoo import api, fields, models
from odoo.exceptions import UserError

class PropertyOffer(models.Model):
    _name = "estate.property.offer"
    _description = "Offers on properties"
    _order = "price desc"

    price = fields.Float("Price", required=True)
    status = fields.Selection(
        selection=[
            ('accepted', 'Accepted'),
            ('refused', 'Refused'),
        ],
        copy=False
    )

    validity = fields.Integer("Validity", default=7)
    date_deadline = fields.Date("Deadline",
                                 compute="_compute_date_deadline",
                                 inverse="_inverse_date_deadline")

    # relationships
    partner_id = fields.Many2one("res.partner", string="Partner")
    property_id = fields.Many2one("estate.property", string="Property")
    property_type_id = fields.Many2one(related="property_id.property_type_id", store=True)

    _check_price = models.Constraint(
        'CHECK(price >= 0)',
        'Offer price must be greater than 0'
    )

    @api.depends("validity", "create_date")
    def _compute_date_deadline(self):
        for record in self:
            base = record.create_date.date() if record.create_date else fields.Date.today()
            record.date_deadline = base + timedelta(days=record.validity)

    def _inverse_date_deadline(self):
        for record in self:
            base = record.create_date.date() if record.create_date else fields.Date.today()
            record.validity = (record.date_deadline - base).days

    def action_accept_offer(self):
        self.ensure_one()
        if 'accepted' in self.property_id.offer_ids.mapped('status'):
            raise UserError("An offer was already accepted")
        self.status = 'accepted'
        self.property_id.state = 'offer_accepted'
        self.property_id.selling_price = self.price
        self.property_id.buyer_id = self.partner_id
        return True

    def action_refuse_offer(self):
        self.ensure_one()
        self.status = 'refused'
        self.property_id.selling_price = 0
        self.property_id.buyer_id = None
        return True
    
    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            property_id = vals.get('property_id')
            if not property_id:
                continue
            prop = self.env['estate.property'].browse(property_id)
            max_price = max(prop.offer_ids.mapped('price'), default=0)
            if vals.get('price', 0) < max_price:
                raise UserError('Cannot create an offer with a lower price than the current highest price')
            if prop.state == 'new':
                prop.state = 'offer_received'
        return super().create(vals_list)