from odoo import models, fields

class ClientInterne(models.Model):
    _name = 'client.interne'
    _description = 'Client Interne'

    name = fields.Char(string="Nom du client", required=True)
    service = fields.Char(string="Service")
    email = fields.Char(string="Email")
    telephone = fields.Char(string="Téléphone")
    responsable_id = fields.Many2one(
        'res.users',
        string="Responsable",
        default=lambda self: self.env.user
    )
    statut = fields.Selection(
        [
            ('actif', 'Actif'),
            ('inactif', 'Inactif')
        ],
        string="Statut",
        default='actif'
    )
