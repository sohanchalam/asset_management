# -*- coding: utf-8 -*-

# from odoo import models, fields, api


# class asset_management(models.Model):
#     _name = 'asset_management.asset_management'
#     _description = 'asset_management.asset_management'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100
