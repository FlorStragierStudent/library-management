from sqlalchemy import Column, Boolean, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()

class User(Base):
    __tablename__ = "Users"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    surname = Column(String)
    isAdmin = Column(Boolean, default=False)
    def __init__(self, name, surname, isAdmin, hashedPassword):
        self.name = name
        self.surname = surname
        self.isAdmin = isAdmin
        self.hashedPassword = hashedPassword

class book(Base):
    __tablename__= "Books"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    author = Column(String)
    publicationDate = Column(String)
    publisher = Column(String)

    def __init__(self, name, author, publicationDate, publisher):
        self.name = name
        self.author = author
        self.publicationDate = publicationDate
        self.publisher = publisher

engineBooks = create_engine("sqlite:///books.db")
engineUsers = create_engine("sqlite:///users.db")
Base.metadata.create_all(engineBooks)
Base.metadata.create_all(engineUsers)

# 3. Open a session and save the object directly
Session = sessionmaker(bind=engineBooks)
session = Session()

session.commit()
session.close()