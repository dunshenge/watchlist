import unittest
from watchlist import create_app
from watchlist.extensions import db 
from watchlist.models import User,Movie


class WatchlistTestCase(unittest.TestCase):
        def setUp(self):
                self.app=create_app('testing')
                self.context=self.app.app_context()
                self.context.push()

                db.create_all()
                user=User(username='test',name='Test')
                user.set_password_hash('123')
                movie=Movie(title='test title',year='2019')
                db.session.add_all([user,movie])
                db.session.commit()

                self.client=self.app.test_client()
                self.runner=self.app.test_cli_runner()

        def tearDown(self):
                db.session.remove()
                db.drop_all()
                self.context.pop()
        def login(self):
                response=self.client.post('/login',data=dict(
                        username='test',
                        password='123'
                        ),follow_redirects=True)
        def test_app_exists(self):
                self.assertIsNotNone(self.app)


        def test_app_is_testing(self):
                self.assertTrue(self.app.config['TESTING'])
        def test_errors_404_page(self):
                response=self.client.get('/dada')
                data=response.get_data(as_text=True)
                self.assertIn('Page Not Found - 404',data)
                self.assertEqual(response.status_code,404)
                self.assertIn('Home',data)
        def test_index_page(self):
                response=self.client.get('/')
                data=response.get_data(as_text=True)
                self.assertIn('delete',data)
                self.assertIn('edit',data)
                self.assertNotIn('logout',data)
                self.assertIn('login',data)
                self.assertNotIn('Add',data)
                self.assertNotIn('edit name',data)
                self.assertIn('test title',data)
                self.assertIn('2019',data)
                response=self.client.post('/',data=dict(),follow_redirects=True)
                data=response.get_data(as_text=True)
                self.assertIn('need login',data)
        def test_movie_delete(self):
                self.login()
                response=self.client.post('/movie/delete/1',follow_redirects=True)
                data=response.get_data(as_text=True)
                self.assertNotIn('test year',data)
                self.assertNotIn('2019',data)
                self.assertIn('Test',data)
        def test_movie_edit(self):
                self.login()
                response=self.client.post('/movie/edit/1',data=dict(
                        title='Test title',
                        year='2018'
                        ),follow_redirects=True)
                data=response.get_data(as_text=True)
                self.assertIn('Test title',data)
                self.assertIn('2018',data)
                response=self.client.post('/movie/edit/1',data=dict(
                        ),follow_redirects=True)
                data=response.get_data(as_text=True)
                self.assertIn('input wrong',data)
        def test_new_movie(self):
                self.login()
                response=self.client.post('/',data=dict(
                        title='test title 2',
                        year='2017'
                        ),follow_redirects=True)
                data=response.get_data(as_text=True)
                self.assertIn('test title 2',data)
                self.assertIn('test title',data)
                self.assertIn('2017',data)
                self.assertIn('2019',data)
                response=self.client.post('/',data=dict(),follow_redirects=True)
                data=response.get_data(as_text=True)
                self.assertIn('input wrong',data)
        def test_login_protect(self):
                response=self.client.post('/login',data=dict(
                        ),follow_redirects=True)
                data=response.get_data(as_text=True)
                self.assertIn('username or password input wrong',data)
                response=self.client.post('/login',data=dict(
                        username='test',
                        password='123'
                        ),follow_redirects=True)
                data=response.get_data(as_text=True)
                self.assertIn('login ok',data)
        def test_init_db_command(self):
                result=self.runner.invoke(args=['init-db'])
                self.assertIn('init database ok',result.output)
        def test_generate_data_command(self):
                result=self.runner.invoke(args=['test'])
                self.assertIn('init test data ok',result.output)
        def test_admin_command(self):
                db.drop_all()
                db.create_all()
                result=self.runner.invoke(args=['admin','--username','Max','--password','657'])
                self.assertIn('create user ok',result.output)
                self.assertIn('Done.',result.output)
                self.assertEqual(User.query.count(),1)
                self.assertEqual(User.query.first().username,'Max')
                self.assertTrue(User.query.first().validate_password_hash('657'))
        def test_admin_update_command(self):
                db.create_all()
                result=self.runner.invoke(args=['admin','--username','Uffg','--password','689'])
                self.assertIn('update user ok',result.output)
                self.assertIn('Done.',result.output)
                self.assertIn(User.query.first().username,'Uffg')
                self.assertTrue(User.query.first().validate_password_hash('689'))
                
                
        
if __name__=='__main__':
        unittest.main()
        
       
        
