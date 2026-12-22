from flask import Blueprint,flash,render_template,request,redirect,url_for
from flask_login import current_user,login_required
from sqlalchemy import select

from watchlist.models import User,Movie
from watchlist.extensions import db



main_bp=Blueprint('main',__name__)

@main_bp.route('/',methods=['GET','POST'])
def index():
	movies=db.session.execute(select(Movie)).scalars().all()
	if request.method=='POST':
		if current_user.is_authenticated:
			title=request.form.get('title','').strip()
			year=request.form.get('year','').strip()
			if not title or not year or len(year)!=4 or len(title)>60:
				flash('input wrong')
				return redirect(url_for('main.index'))
			else:
				movie=Movie(title=title,year=year)
				db.session.add(movie)
				db.session.commit()
				flash('Add ok')
				return redirect(url_for('main.index'))
		else:
			flash('need login')
			return redirect(url_for('auth.login'))
	return render_template('index.html',movies=movies)

@main_bp.route('/movie/edit/<int:movie_id>',methods=['POST','GET'])
@login_required
def edit(movie_id):
	movie=db.get_or_404(Movie,movie_id)
	if request.method=='POST':
		title=request.form.get('title','').strip()
		year=request.form.get('year','').strip()
		if not title or not year or len(year)!=4 or len(title)>60:
			flash('input wrong')
			return redirect(url_for('main.edit',movie_id=movie_id))
		else:
			movie.title=title
			movie.year=year
			db.session.commit()
			flash('edit ok')
			return redirect(url_for('main.index'))
	return render_template('edit.html',movie=movie)

@main_bp.route('/movie/delete/<int:movie_id>',methods=['POST'])
@login_required
def delete(movie_id):
	movie=db.get_or_404(Movie,movie_id)
	db.session.delete(movie)
	db.session.commit()
	flash('delete ok')
	return redirect(url_for('main.index'))

@main_bp.route('/settings',methods=['GET','POST'])
@login_required
def settings():
	if request.method=='POST':
		name=request.form.get('name','').strip()
		if not name or len(name)>20:
			flash('input wrong')
			return redirect(url_for('main.settings'))
		user=db.get_or_404(User,current_user.id)
		user.name=name
		db.session.commit()
		flash('settings name ok')
		return redirect(url_for('main.index'))		 
	return render_template('settings.html')		

