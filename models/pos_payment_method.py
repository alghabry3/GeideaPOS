from odoo import models, fields

class PosPaymentMethod(models.Model):
    _inherit = 'pos.payment.method'

    is_geidea_terminal = fields.Boolean("Use Geidea Terminal")
    geidea_ip = fields.Char("Geidea Terminal IP")
    geidea_port = fields.Integer("Port")
    geidea_connection_type = fields.Selection([
        ('tcp', 'TCP/IP'),
        ('usb', 'USB-over-TCP')
    ], default='tcp', string="Connection Type")
