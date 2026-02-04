/** @odoo-module **/

import { PaymentInterface } from "@point_of_sale/app/payment/payment_interface";
import { ErrorPopup } from "@point_of_sale/app/utils/popup/error_popup";
import { PosStore } from "@point_of_sale/app/store/pos_store";
import { registry } from "@web/core/registry";
import { patch } from "@web/core/utils/patch";

const paymentMethodRegistry = registry.category("pos_payment_method");

export class GeideaPayment extends PaymentInterface {
    async sendPaymentRequest() {
        const order = this.pos.get_order();
        const paymentLine = order.selected_paymentline;
        const amount = paymentLine?.amount ?? order.get_due();
        const { geidea_ip: ip, geidea_port: port } = this.paymentMethod;

        if (!ip || !port) {
            this._showError(
                this.env._t("Missing terminal configuration."),
                this.env._t("Please set the Geidea terminal IP and port on the payment method.")
            );
            paymentLine?.set_payment_status("retry");
            return false;
        }

        paymentLine?.set_payment_status("waiting");
        const controller = new AbortController();
        const timeoutId = setTimeout(() => controller.abort(), 45000);
        try {
            const response = await fetch(`http://${ip}:${port}/pay`, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                signal: controller.signal,
                body: JSON.stringify({
                    amount,
                    currency: this.pos.currency?.name,
                    order_uid: order.uid,
                }),
            });
            if (!response.ok) {
                throw new Error(
                    this.env._t("The Geidea terminal did not accept the payment request.")
                );
            }
            const data = await response.json();
            if (!data?.success) {
                throw new Error(data?.message || this.env._t("The payment was declined."));
            }
            paymentLine?.set_payment_status("done");
            return true;
        } catch (error) {
            paymentLine?.set_payment_status("retry");
            this._showError(
                this.env._t("Geidea payment failed."),
                error?.name === "AbortError"
                    ? this.env._t(
                          "The payment request timed out. Please retry or use another payment method."
                      )
                    : error?.message ||
                          this.env._t("Please try again or use another payment method.")
            );
            return false;
        } finally {
            clearTimeout(timeoutId);
        }
    }

    _showError(title, body) {
        this.env.services.popup.add(ErrorPopup, {
            title,
            body,
        });
    }
}

paymentMethodRegistry.add("geidea", GeideaPayment);

patch(PosStore.prototype, {
    async _processData(loadedData) {
        await super._processData(loadedData);
        for (const method of this.payment_methods) {
            if (method.is_geidea_terminal) {
                method.use_payment_terminal = true;
                method.payment_terminal = "geidea";
            }
        }
    },
});
