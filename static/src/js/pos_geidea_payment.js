odoo.define('pos_geidea_integration.PaymentGeidea', function(require) {
    const PaymentInterface = require('point_of_sale.PaymentInterface');
    const registry = require('point_of_sale.payment_methods');

    const GeideaPayment = PaymentInterface.extend({
        send_payment_request: async function(cid) {
            const order = this.pos.get_order();
            const method = this.payment_method;
            const amount = order.get_due();
            const ip = method.geidea_ip;
            const port = method.geidea_port;

            try {
                const result = await fetch(`http://${ip}:${port}/pay`, {
                    method: 'POST',
                    body: JSON.stringify({ amount: amount }),
                    headers: { 'Content-Type': 'application/json' },
                });

                const response = await result.json();
                if (response.success) {
                    this.pos.get_order().set_payment_status('done');
                    this.resolve();
                } else {
                    this.reject();
                }
            } catch (error) {
                this.reject();
            }
        },
    });

    registry.add('geidea', GeideaPayment);
    return GeideaPayment;
});