import os
import sys
from pathlib import Path

BASE_DIR=Path(__file__).resolve().parent.parent
def pt():
	if sys.platform.startswith('win'):
		SQLITE_PREFIX='sqlite:///'

	else:
		SQLITE_PREFIX='sqlite:////'
	return SQLITE_PREFIX

class BaseConfig:
        SECRET_KEY=os.getenv('SECRET_KEY','aowmnxaiuyadsb2531639SAIDOIAHDO#*&^%*#<@')


class DevelopmentConfig(BaseConfig):
        SQLALCHEMY_DATABASE_URI=pt()+(BASE_DIR /'dev-data.db').as_posix()

class TestingConfig(BaseConfig):
        TESTING=True
        SQLALCHEMY_DATABASE_URI='sqlite:///:memory:'

class ProductionConfig(BaseConfig):
        SQLALCHEMY_DATABASE_URI=os.getenv('DATABASE_URL',pt()+(BASE_DIR /'data.db').as_posix())

config={
	'development':DevelopmentConfig,
	'testing':TestingConfig,
	'production':ProductionConfig
}
	
