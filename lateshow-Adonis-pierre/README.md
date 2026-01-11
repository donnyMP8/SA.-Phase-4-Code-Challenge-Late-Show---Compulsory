# Late Show API

A Flask REST API for managing episodes, guests, and their appearances on a late-night talk show.

## Author
[Adonis pierre]

## Description

This API allows users to:
- View all episodes and individual episode details with guest appearances
- View all guests
- Create new guest appearances on episodes with ratings
- Delete episodes (which cascades to delete associated appearances)

## Technologies Used

- Python 3.8.13
- Flask - Web framework
- SQLAlchemy - ORM
- Flask-Migrate - Database migrations
- SQLAlchemy-Serializer - JSON serialization
- SQLite - Database

