import sys
from sqlalchemy.orm import Session
from models import engine, User, Application, ApplicationAccess

def make_admin(email):
    with Session(engine) as db:
        user = db.query(User).filter_by(email=email).first()
        if not user:
            sys.exit("No such user. Register first.")
        demo = db.query(Application).filter_by(name="demo").first()
        if not demo:
            demo = Application(name="demo")
            db.add(demo)
            db.flush()
        link = {"user_id": user.id, "application_id": demo.id}
        access = db.query(ApplicationAccess).filter_by(**link).first()
        if not access:
            access = ApplicationAccess(**link)
            db.add(access)
        access.role = "admin"
        db.commit()

if __name__ == "__main__":
    make_admin(sys.argv[1])
    print("Done")
