import ipaddress

from odoo import _, fields, models
from odoo.exceptions import UserError

class PosPaymentMethod(models.Model):
    _inherit = "pos.payment.method"

    is_geidea_terminal = fields.Boolean(string="Use Geidea Terminal")
    geidea_ip = fields.Char(
        string="Geidea Terminal IP",
        help="IP address of the Geidea terminal (e.g., 192.168.1.10).",
    )
    geidea_port = fields.Char(
        string="Port",
        help="Port exposed by the Geidea terminal for payment requests (e.g., 9000).",
    )
    geidea_connection_type = fields.Selection(
        [
            ("wifi", "Wi-Fi"),
            ("usb", "USB"),
            ("lan", "LAN"),
        ],
        string="Connection Type",
        default="wifi",
    )

    def action_test_geidea_connection(self):
        self.ensure_one()
        if not self.geidea_ip or not self.geidea_port:
            raise UserError(_("Please set both Geidea IP and Port before testing."))
        try:
            ipaddress.ip_address(self.geidea_ip)
        except ValueError:
            raise UserError(_("Invalid Geidea IP address format."))

        return {
            "type": "ir.actions.client",
            "tag": "display_notification",
            "params": {
                "title": _("Geidea"),
                "message": _("Connection successful (mock)."),
                "type": "success",
                "sticky": False,
            },
        }
