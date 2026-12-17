CREATE TABLE article (
	id INTEGER NOT NULL, 
	slug TEXT, 
	title VARCHAR(100) NOT NULL, 
	description TEXT NOT NULL, 
	body TEXT, 
	"createdAt" DATETIME NOT NULL, 
	"updatedAt" DATETIME NOT NULL, 
	author_id INTEGER NOT NULL, 
	PRIMARY KEY (id), 
	UNIQUE (slug), 
	FOREIGN KEY(author_id) REFERENCES userprofile (id)
)
CREATE TABLE article (
	id SERIAL NOT NULL, 
	slug TEXT, 
	title VARCHAR(100) NOT NULL, 
	description TEXT NOT NULL, 
	body TEXT, 
	"createdAt" TIMESTAMP WITHOUT TIME ZONE NOT NULL, 
	"updatedAt" TIMESTAMP WITHOUT TIME ZONE NOT NULL, 
	author_id INTEGER NOT NULL, 
	PRIMARY KEY (id), 
	UNIQUE (slug), 
	FOREIGN KEY(author_id) REFERENCES userprofile (id)
)
CREATE TABLE comment (
	id INTEGER NOT NULL, 
	body TEXT, 
	"createdAt" DATETIME NOT NULL, 
	"updatedAt" DATETIME NOT NULL, 
	author_id INTEGER NOT NULL, 
	article_id INTEGER NOT NULL, 
	PRIMARY KEY (id), 
	FOREIGN KEY(author_id) REFERENCES userprofile (id), 
	FOREIGN KEY(article_id) REFERENCES article (id)
)
CREATE TABLE comment (
	id SERIAL NOT NULL, 
	body TEXT, 
	"createdAt" TIMESTAMP WITHOUT TIME ZONE NOT NULL, 
	"updatedAt" TIMESTAMP WITHOUT TIME ZONE NOT NULL, 
	author_id INTEGER NOT NULL, 
	article_id INTEGER NOT NULL, 
	PRIMARY KEY (id), 
	FOREIGN KEY(author_id) REFERENCES userprofile (id), 
	FOREIGN KEY(article_id) REFERENCES article (id)
)
CREATE TABLE favoritor_assoc (
	favoriter INTEGER, 
	favorited_article INTEGER, 
	FOREIGN KEY(favoriter) REFERENCES userprofile (id), 
	FOREIGN KEY(favorited_article) REFERENCES article (id)
)
CREATE TABLE favoritor_assoc (
	favoriter INTEGER, 
	favorited_article INTEGER, 
	FOREIGN KEY(favoriter) REFERENCES userprofile (id), 
	FOREIGN KEY(favorited_article) REFERENCES article (id)
)
CREATE TABLE followers_assoc (
	follower INTEGER, 
	followed_by INTEGER, 
	FOREIGN KEY(follower) REFERENCES userprofile (user_id), 
	FOREIGN KEY(followed_by) REFERENCES userprofile (user_id)
)
CREATE TABLE followers_assoc (
	follower INTEGER, 
	followed_by INTEGER, 
	FOREIGN KEY(follower) REFERENCES userprofile (user_id), 
	FOREIGN KEY(followed_by) REFERENCES userprofile (user_id)
)
CREATE TABLE tag_assoc (
	tag INTEGER, 
	article INTEGER, 
	FOREIGN KEY(tag) REFERENCES tags (id), 
	FOREIGN KEY(article) REFERENCES article (id)
)
CREATE TABLE tag_assoc (
	tag INTEGER, 
	article INTEGER, 
	FOREIGN KEY(tag) REFERENCES tags (id), 
	FOREIGN KEY(article) REFERENCES article (id)
)
CREATE TABLE tags (
	id INTEGER NOT NULL, 
	tagname VARCHAR(100), 
	PRIMARY KEY (id)
)
CREATE TABLE tags (
	id SERIAL NOT NULL, 
	tagname VARCHAR(100), 
	PRIMARY KEY (id)
)
CREATE TABLE userprofile (
	id INTEGER NOT NULL, 
	user_id INTEGER NOT NULL, 
	PRIMARY KEY (id), 
	FOREIGN KEY(user_id) REFERENCES users (id)
)
CREATE TABLE userprofile (
	id SERIAL NOT NULL, 
	user_id INTEGER NOT NULL, 
	PRIMARY KEY (id), 
	FOREIGN KEY(user_id) REFERENCES users (id)
)
CREATE TABLE users (
	id INTEGER NOT NULL, 
	username VARCHAR(80) NOT NULL, 
	email VARCHAR(100) NOT NULL, 
	password BLOB, 
	created_at DATETIME NOT NULL, 
	updated_at DATETIME NOT NULL, 
	bio VARCHAR(300), 
	image VARCHAR(120), 
	PRIMARY KEY (id), 
	UNIQUE (username), 
	UNIQUE (email)
)
CREATE TABLE users (
	id SERIAL NOT NULL, 
	username VARCHAR(80) NOT NULL, 
	email VARCHAR(100) NOT NULL, 
	password BYTEA, 
	created_at TIMESTAMP WITHOUT TIME ZONE NOT NULL, 
	updated_at TIMESTAMP WITHOUT TIME ZONE NOT NULL, 
	bio VARCHAR(300), 
	image VARCHAR(120), 
	PRIMARY KEY (id), 
	UNIQUE (username), 
	UNIQUE (email)
)
