from flask import render_template,flash,request,redirect,url_for,Blueprint
from flask_login import login_required,login_user,logout_user,current_user
from sqlalchemy import select

from watchlist.extensions import db 
from watchlist.models import User

auth_bp=Blueprint('auth',__name__)

@auth_bp.route('/login',methods=['POST','GET'])
def login():
        if current_user.is_authenticated:
                return redirect(url_for('main.index'))
        if request.method=='POST':
                username=request.form.get('username','').strip()
                password=request.form.get('password','').strip()
                if not username or not password:
                        flash('username or password input wrong')
                        return redirect(url_for('auth.login'))
                user=db.session.execute(select(User).filter_by(username=username)).scalar()
                if user is None:
                        flash('username or password input wrong')
                        return redirect(url_for('auth.login'))
                else:
                        if user.validate_password_hash(password):
                                login_user(user)
                                flash('login ok')
                                return redirect(url_for('main.index'))
                        else:
                                flash('username or password input wrong')
                                return redirect(url_for('auth.login'))
                
        return render_template('login.html')

@auth_bp.route('/logout',methods=['POST'])
@login_required
def logout():
        logout_user()
        return redirect(url_for('main.index'))
	
			
	
