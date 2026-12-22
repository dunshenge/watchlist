import click
from watchlist.extensions import db
from watchlist.models import User,Movie


def register_commands(app):
        
        @app.cli.command('init-db')
        @click.option('--drop',is_flag=True,help='init database')
        def init_db(drop):
                if drop:
                        db.drop_all()
                db.create_all()
                click.echo('init database ok')
        @app.cli.command('test')
        @click.option('--test',is_flag=True,help='test data')
        def test_data(test):
                db.create_all()
                name='Test'
                movies = [
        {'title': 'My Neighbor Totoro', 'year': '1988'},
        {'title': 'Dead Poets Society', 'year': '1989'},
        {'title': 'A Perfect World', 'year': '1993'},
        {'title': 'Leon', 'year': '1994'},
        {'title': 'Mahjong', 'year': '1996'},
        {'title': 'Swallowtail Butterfly', 'year': '1996'},
        {'title': 'King of Comedy', 'year': '1999'},
        {'title': 'Devils on the Doorstep', 'year': '1999'},
        {'title': 'WALL-E', 'year': '2008'},
        {'title': 'The Pork of Music', 'year': '2012'},
   	    ]
                user=User(name=name,username='Admin')
                user.set_password_hash('123456')
                db.session.add(user)
                for m in movies:
                        movie=Movie(title=m['title'],year=m['year'])
                        db.session.add(movie)
                db.session.commit()
                click.echo('init test data ok')

        @app.cli.command('admin')
        @click.option('--username',prompt=True,help='The username to used login')
        @click.option('--password',prompt=True,hide_input=True,confirmation_prompt=True,help='The password to used login')
        def admin(username,password):
                db.create_all()

                user=User.query.first()
                if user is None:
                        click.echo('create user ok')
                        user=User(username=username,name='Admin')
                        user.set_password_hash(password)
                        db.session.add(user)
                else:
                        click.echo('update user ok')
                        user.username=username
                        user.set_password_hash(password)
                        db.session.add(user)
                db.session.commit()
                click.echo('Done.')

	
			
