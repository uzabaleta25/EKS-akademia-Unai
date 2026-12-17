from odoo import models, fields


class Ikastaroa(models.Model):
    _name = 'akademia.ikastaroa'
    _description = 'Akademiako ikastaroa'

    name = fields.Char(string='Izenburua', required=True)
    deskribapena = fields.Text(string='Deskribapena')