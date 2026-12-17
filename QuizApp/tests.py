from django.test import TestCase


class QuizApiTests(TestCase):
	def test_questions_api_returns_complete_quiz(self):
		response = self.client.get('/api/questions/')

		self.assertEqual(response.status_code, 200)
		payload = response.json()
		self.assertEqual(len(payload['sets']), 12)
		self.assertEqual(payload['sets'][0]['id'], 'general-knowledge')
		self.assertEqual(payload['sets'][-1]['id'], 'india-insights')
		self.assertEqual(len(payload['questions']), 5)
		self.assertEqual(payload['questions'][0]['answer'], 'New Delhi')
		self.assertEqual(len(payload['questions'][0]['options']), 4)

	def test_quiz_page_renders_react_mount(self):
		response = self.client.get('/quiz/')

		self.assertContains(response, 'id="quiz-root"')
