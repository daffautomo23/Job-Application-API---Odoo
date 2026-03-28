from odoo import http
from odoo.http import request, Response
import json


class JobApplicationController(http.Controller):

    @http.route(
        '/api/job/apply',
        type='json',
        auth='public',
        methods=['POST'],
        csrf=False
    )
    def job_apply(self, **kwargs):
        """
        Accepts a job application and saves it to hr.applicant.

        Expected JSON-RPC params: name, email, phone, job_id, cover_letter
        """
        params = kwargs

        # Validate required fields
        required_fields = ['name', 'email', 'phone', 'job_id', 'cover_letter']
        missing = [f for f in required_fields if not params.get(f)]

        if missing:
            return {
                'status': 'error',
                'message': f'Missing required fields: {", ".join(missing)}'
            }

        # Validate job_id is an integer
        try:
            job_id = int(params.get('job_id'))
        except (ValueError, TypeError):
            return {
                'status': 'error',
                'message': 'job_id must be an integer'
            }

        # Verify job position exists
        job = request.env['hr.job'].sudo().search([('id', '=', job_id)], limit=1)
        if not job:
            return {
                'status': 'error',
                'message': f'Job position with ID {job_id} not found'
            }

        try:
            applicant = request.env['hr.applicant'].sudo().create({
                'partner_name': params.get('name'),
                'email_from': params.get('email'),
                'partner_phone': params.get('phone'),
                'job_id': job_id,
                'description': params.get('cover_letter'),
                'name': f"Application from {params.get('name')} - {job.name}",
            })

            return {
                'status': 'success',
                'message': 'Application submitted successfully',
                'data': {
                    'applicant_id': applicant.id,
                    'applicant_name': applicant.partner_name,
                    'job': job.name,
                }
            }

        except Exception as e:
            return {
                'status': 'error',
                'message': f'Failed to save application: {str(e)}'
            }