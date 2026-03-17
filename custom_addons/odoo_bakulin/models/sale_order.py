from odoo import models, fields, api
from odoo.exceptions import ValidationError
import random
import string

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    responsible_employee_id = fields.Many2one(
        'hr.employee',
        string="Ответственный за выдачу товара",
        required=True
    )

    new_field = fields.Char(
        string="New Field"
    )

    @api.model
    def create(self, vals):
        if not vals.get('new_field'):
            vals['new_field'] = ''.join(random.choices(string.ascii_letters, k=10))
        return super().create(vals)

    @api.onchange('order_line', 'date_order')
    def _onchange_new_field(self):
        for rec in self:
            if rec.date_order:
                rec.new_field = f"{rec.date_order} + {rec.amount_total}"

    @api.constrains('new_field')
    def _check_new_field_length(self):
        for rec in self:
            if rec.new_field and len(rec.new_field) > 30:
                raise ValidationError("Длина текста должна быть меньше 30 символов!")