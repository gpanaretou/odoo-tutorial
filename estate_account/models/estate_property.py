from odoo import models

class EstateProperty(models.Model):
    _inherit = ["estate.property"]

    def action_sold(self):
        for property in self:
            self.env['account.move'].sudo().create({
                'move_type': 'out_invoice',
                'partner_id': property.buyer_id.id,
                'invoice_line_ids': [
                    (0, 0, {
                        'name': 'Commission (6%)',
                        'quantity': 1,
                        'price_unit': property.selling_price * 0.06,
                    }),
                    (0, 0, {
                        'name': 'Administrative Fees',
                        'quantity': 1,
                        'price_unit': 100.00,
                    }),
                ],
            })
        return super().action_sold()