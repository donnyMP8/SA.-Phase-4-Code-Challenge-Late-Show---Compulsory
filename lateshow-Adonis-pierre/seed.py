#!/usr/bin/env python3

from app import app
from models import db, Episode, Guest, Appearance

def seed_database():
    with app.app_context():
        print("Clearing existing data...")
        Appearance.query.delete()
        Episode.query.delete()
        Guest.query.delete()
        
        print("Seeding episodes...")
        episodes_data = [
            {"date": "1/11/99", "number": 1},
            {"date": "1/12/99", "number": 2},
            {"date": "1/13/99", "number": 3},
            {"date": "1/14/99", "number": 4},
            {"date": "1/15/99", "number": 5},
            {"date": "1/18/99", "number": 6},
            {"date": "1/19/99", "number": 7},
            {"date": "1/20/99", "number": 8},
        ]
        
        episodes = []
        for ep_data in episodes_data:
            episode = Episode(**ep_data)
            episodes.append(episode)
            db.session.add(episode)
        
        print("Seeding guests...")
        guests_data = [
            {"name": "Michael J. Fox", "occupation": "actor"},
            {"name": "Sandra Bernhard", "occupation": "Comedian"},
            {"name": "Tracey Ullman", "occupation": "television actress"},
            {"name": "Gillian Anderson", "occupation": "actor"},
            {"name": "David Duchovny", "occupation": "actor"},
            {"name": "Jerry Seinfeld", "occupation": "Comedian"},
            {"name": "Oprah Winfrey", "occupation": "television host"},
            {"name": "Tom Hanks", "occupation": "actor"},
        ]
        
        guests = []
        for guest_data in guests_data:
            guest = Guest(**guest_data)
            guests.append(guest)
            db.session.add(guest)
        
        db.session.commit()
        
        print("Seeding appearances...")
        appearances_data = [
            {"rating": 4, "episode_id": 1, "guest_id": 1},
            {"rating": 5, "episode_id": 1, "guest_id": 2},
            {"rating": 3, "episode_id": 2, "guest_id": 3},
            {"rating": 5, "episode_id": 2, "guest_id": 4},
            {"rating": 4, "episode_id": 3, "guest_id": 5},
            {"rating": 5, "episode_id": 3, "guest_id": 6},
            {"rating": 4, "episode_id": 4, "guest_id": 7},
            {"rating": 5, "episode_id": 5, "guest_id": 8},
            {"rating": 3, "episode_id": 6, "guest_id": 1},
            {"rating": 4, "episode_id": 7, "guest_id": 3},
        ]
        
        for app_data in appearances_data:
            appearance = Appearance(**app_data)
            db.session.add(appearance)
        
        db.session.commit()
        print("✅ Database seeded successfully!")

if __name__ == '__main__':
    seed_database()
