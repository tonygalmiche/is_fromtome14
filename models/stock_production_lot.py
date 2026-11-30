# -*- coding: utf-8 -*-
from odoo import api, exceptions, fields, models, _


class ProductionLot(models.Model):
    _inherit = 'stock.production.lot'

    # Index absents en standard (recherche des lots par nom et par article)
    name       = fields.Char(index=True)
    product_id = fields.Many2one(index=True)

    is_type_tracabilite = fields.Selection(string='Traçabilité', related="product_id.is_type_tracabilite")
    product_qty         = fields.Float(digits="Product Unit of Measure")
