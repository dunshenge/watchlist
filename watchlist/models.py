from sqlalchemy import String
from watchlist.extensions import db
from flask_login import UserMixin
from sqlalchemy.orm import Mapped,mapped_column
from werkzeug.security import generate_password_hash,check_password_hash
from typing import Optional

class User(db.Model,UserMixin):
	__tablename__='user'
	id:Mapped[int]=mapped_column(primary_key=True)
	name:Mapped[str]=mapped_column(String(20))
	username:Mapped[str]=mapped_column(String(20),unique=True)
	password_hash:Mapped[Optional[str]]=mapped_column(String(256))

	def set_password_hash(self,password):
		self.password_hash=generate_password_hash(password)
		
	def validate_password_hash(self,password):
		return check_password_hash(self.password_hash,password)

class Movie(db.Model):
	__tablename__='movie'
	id:Mapped[int] = mapped_column(primary_key=True)
	title:Mapped[int] = mapped_column(String(200))
	year:Mapped[int] = mapped_column(String(4))
	
