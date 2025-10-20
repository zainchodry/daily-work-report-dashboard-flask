import os


class Config:
    SECRET_KEY = os.path.join('SECRET_KEY') or 'super-secret-key'
    SQLALCHEMY_DATABASE_URI = "sqlite:///report.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False


