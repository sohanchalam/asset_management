from odoo import models, fields, api, _
from odoo.exceptions import ValidationError



class Asset(models.Model):
    _name = 'asset_asset'
    _description = 'Asset'

    name = fields.Many2one('asset_name',required=True)
    asset_code = fields.Char(string="Asset Code", readonly=True, copy=False, default='')
    company_id = fields.Many2one('res.company',string="Company",default=lambda self: self.env.company,index=True)
    category_id = fields.Many2one('asset_category',string="Category")
    vendor_id = fields.Many2one('res.partner', string="Vendor")
    model_number = fields.Char(string="Model Number")
    serial_number = fields.Char(string="Serial Number")
    invoice_reference = fields.Char(string="Invoice Reference")
    location_id = fields.Many2one('asset_location',string="Location")
    building_id= fields.Many2one('asset_building',string="Building")
    block_id = fields.Many2one('asset_block',string='Block')
    floor_id = fields.Many2one('asset_floor',string="Floor")
    room_id = fields.Many2one('asset_room',string="Room")
    warranty_start = fields.Date(string="Warranty Start")
    warranty_end = fields.Date(string="Warranty End")
    value = fields.Float(string="Asset Value")
    purchase_date = fields.Date(default=fields.Date.today)
    notes = fields.Text(string="Notes")
    state = fields.Selection([
        ('draft', 'Draft'),
        ('active', 'Active'),
        ('assigned', 'Assigned'),
        ('returned', 'Returned'),
        ('scrapped', 'Scrapped'),
    ], default='draft')
    remarks = fields.Text(string="Remarks")
    allocation_ids = fields.One2many('asset_allocation', 'asset_id', string="Allocations")
    current_employee = fields.Many2one('res.users', compute="_compute_current_employee", store=True)
    no_due = fields.Boolean(string="No Due for Employee", compute="_compute_no_due", store=True)

    @api.depends('allocation_ids')
    def _compute_current_employee(self):
        for asset in self:
            current = asset.allocation_ids.filtered(lambda a: not a.return_date)
            asset.current_employee = current.employee_id if current else False


    @api.depends('allocation_ids.returned', 'allocation_ids.no_due_issued')
    def _compute_no_due(self):
        for asset in self:
            if asset.allocation_ids:
                last = asset.allocation_ids[0]
                asset.no_due = last.returned and not last.is_damaged
            else:
                asset.no_due = False

    def action_activate(self):
            for rec in self:
             rec.state = 'active'

    @api.model
    def create(self, vals):
        if vals.get('asset_code', 'New') == 'New':
            vals['asset_code'] = self.env['ir.sequence'].next_by_code('asset.code') or '/'
        return super().create(vals)


  


class AssetAllocation(models.Model):
    _name = 'asset_allocation'
    _description = 'Asset Allocation History'
    _order = 'allocation_date desc'

    asset_id = fields.Many2one('asset_asset', required=True, ondelete="cascade")
    employee_id = fields.Many2one('res.users', required=True)
    allocation_date = fields.Date(default=fields.Date.today)
    return_date = fields.Date()
    returned = fields.Boolean(string="Returned", compute="_compute_returned", store=True)
    is_damaged = fields.Boolean(string="Is Damaged?")
    damage_amount = fields.Float(string="Damage Compensation")
    no_due_issued = fields.Boolean(string="No Due Issued", default=False)

    @api.depends('return_date')
    def _compute_returned(self):
        for alloc in self:
            alloc.returned = bool(alloc.return_date)

    def mark_returned(self):
        for alloc in self:
            if alloc.return_date:
                raise ValidationError("Already marked as returned.")
            alloc.return_date = fields.Date.today()
            alloc.asset_id.state = 'returned'
            alloc.no_due_issued = not alloc.is_damaged



# class Asset(models.Model):
#     _name = 'asset.asset'
#     _description = 'Asset'

#     asset_code = fields.Char(string="Asset Code")
#     company_id = fields.Many2one(
#         'res.company',
#         string="Company",
#         default=lambda self: self.env.company.id
#     )