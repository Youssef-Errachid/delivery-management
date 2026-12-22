from odoo import fields, models


class Shipment(models.Model):
    _name = "delivery.shipment"
    _description = "Shipment"

    name = fields.Char(string="Tracking Number", required=True)
    recipient_name = fields.Char(required=True)
    phone = fields.Char()
    city = fields.Char()
    address = fields.Text()
    cod_amount = fields.Float(string="Cash on Delivery")
    state = fields.Selection(
        [
            ("new", "New"),
            ("in_transit", "In Transit"),
            ("delivered", "Delivered"),
            ("returned", "Returned"),
        ],
        default="new",
        required=True,
    )

    _name_unique = models.Constraint(
        "UNIQUE(name)",
        "The tracking number must be unique.",
    )
