from odoo import models, fields, api, _
from odoo.exceptions import ValidationError

class AssetLocation(models.Model):
    _name = 'asset_location'
    _description = 'Asset Location'

    name = fields.Char(string='Location Name', required=True)

    @api.model
    def create(self, vals):
        if self.env["asset_location"].search([('name', '=', vals.get('name'))]):
            raise ValidationError(_("Location with this name already exists."))
        return super(AssetLocation, self).create(vals)


class AssetBuilding(models.Model):
    _name = 'asset_building'
    _description = 'Asset Building'

    name = fields.Char (string='Building Name', required=True)

    @api.model
    def create(self, vals):
        if self.env["asset_building"].search([('name', '=', vals.get('name'))]):
            raise ValidationError(_("Building with this name already exists."))
        return super(AssetBuilding, self).create(vals)


class AssetFloor(models.Model):
    _name = 'asset_floor'
    _description = 'Asset Floor'

    name = fields.Char(string='Floor Name/Number', required=True)

    @api.model
    def create(self, vals):
        if self.env["asset_floor"].search([('name', '=', vals.get('name'))]):
            raise ValidationError(_("Floor with this name already exists."))
        return super(AssetFloor, self).create(vals)


class AssetRoom(models.Model):
    _name = 'asset_room'
    _description = 'Asset Room'

    name = fields.Char(string='Room Name/Number', required=True)

    @api.model
    def create(self, vals):
        if self.env["asset_room"].search([('name', '=', vals.get('name'))]):
            raise ValidationError(_("Room with this name already exists."))
        return super(AssetRoom, self).create(vals)

class assetname(models.Model):
    _name = 'asset_name'
    _description = 'Asset Name'

    name = fields.Char(string='Asset Name', required=True)

    @api.model
    def create(self, vals):
        if self.env["asset_name"].search([('name', '=', vals.get('name'))]):
            raise ValidationError(_("Asset with this name already exists."))
        return super(assetname, self).create(vals)
    
class AssetBlock(models.Model):
    _name = 'asset_block'
    _description = 'Asset Block'

    name = fields.Char( string="Block",required=True)

    @api.model
    def create(self, vals): 
        if self.env["asset_block"].search([('name', '=', vals.get('name'))]):
            raise ValidationError(_("Block with this name already exists."))
        return super(AssetBlock, self).create(vals)
    

class AssetCategory(models.Model):
    _name = 'asset_category'
    _description = 'Asset Category'

    name = fields.Char(required=True)
    depreciation_rate = fields.Float(string="Depreciation Rate (%)")