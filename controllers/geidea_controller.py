from odoo import http


class GeideaController(http.Controller):
    @http.route(
        "/pos_geidea/test_connection",
        type="json",
        auth="user",
        methods=["POST"],
        csrf=False,
    )
    def test_connection(self):
        return {"success": True}

    @http.route(
        "/pos_geidea/test",
        type="json",
        auth="user",
        methods=["POST"],
        csrf=False,
    )
    def test_connection_mock(self):
        return {"success": True, "message": "Connection successful (mock)"}
