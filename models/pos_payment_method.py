from odoo import fields, models

class PosPaymentMethod(models.Model):
    _inherit = "pos.payment.method"

    is_geidea_terminal = fields.Boolean(string="Use Geidea Terminal")
    geidea_ip = fields.Char(
        string="Geidea Terminal IP",
        help="IP address of the Geidea terminal (e.g., 192.168.1.10).",
    )
    geidea_port = fields.Integer(
        string="Port",
        help="Port exposed by the Geidea terminal for payment requests (e.g., 9000).",
    )
    geidea_connection_type = fields.Selection(
        [
            ("tcp", "TCP/IP"),
            ("usb", "USB-over-TCP"),
        ],
        default="tcp",
        string="Connection Type",
    )
