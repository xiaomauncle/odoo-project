from odoo.tests.common import TransactionCase


class TestProjectTaskClosed(TransactionCase):
    def test_stage_flag_does_not_change_task_closed_state(self):
        project = self.env['project.project'].create({'name': 'Test project'})
        stage = self.env['project.task.type'].create({
            'name': 'Closed stage',
            'project_ids': [(4, project.id)],
            'is_closed': True,
        })
        task = self.env['project.task'].create({
            'name': 'Test task',
            'project_id': project.id,
            'stage_id': stage.id,
            'state': '01_in_progress',
        })
        self.assertTrue(stage.is_closed)
        self.assertFalse(task.is_closed)
        task.state = '1_done'
        self.assertTrue(task.is_closed)
        self.assertIn(task, self.env['project.task'].search([('id', '=', task.id), ('is_closed', '=', True)]))
