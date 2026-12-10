# from odoo import http


# class Akademia(http.Controller):
#     @http.route('/akademia/akademia', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/akademia/akademia/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('akademia.listing', {
#             'root': '/akademia/akademia',
#             'objects': http.request.env['akademia.akademia'].search([]),
#         })

#     @http.route('/akademia/akademia/objects/<model("akademia.akademia"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('akademia.object', {
#             'object': obj
#         })

