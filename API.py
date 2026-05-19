from flask import Flask, jsonify, request  # type: ignore[import]

 
class Person:
    def __init__(self, id: int, name: str, age: int, job: str, country: str):
        self.id      = id
        self.name    = name
        self.age     = age
        self.job     = job
        self.country = country
 
    def to_dict(self):
        return {
            "id":      self.id,
            "name":    self.name,
            "age":     self.age,
            "job":     self.job,
            "country": self.country,
        }
 

 
class PersonDatabase:
    def __init__(self):
        self._data: list[Person] = [
            Person(1, "Leonardo DiCaprio", 49, "Actor",             "USA"),
            Person(2, "Leonardo da Vinci",  67, "Artist & Inventor", "Italy"),
            Person(3, "Leonardo Fibonacci", 80, "Mathematician",     "Italy"),
            Person(4, "Bruno Mars",         38, "Singer",            "USA"),
            Person(5, "Cristiano Ronaldo",  39, "Footballer",        "Portugal"),
        ]
 
    def get_all(self) -> list[Person]:
        return self._data
 
    def find_by_name(self, name: str) -> list[Person]:
        return [p for p in self._data if name.lower() in p.name.lower()]
 
    def find_by_id(self, person_id: int) -> Person | None:
        return next((p for p in self._data if p.id == person_id), None)
 
    def add(self, person: Person) -> Person:
        person.id = max((p.id for p in self._data), default=0) + 1
        self._data.append(person)
        return person
 
 
 
class PersonService:
    def __init__(self, db: PersonDatabase):
        self.db = db
 
    def get_all(self):
        people = self.db.get_all()
        return {"total": len(people), "data": [p.to_dict() for p in people]}
 
    def search_by_name(self, name: str):
        if not name.strip():
            return {"error": "Vui lòng truyền query param 'name'"}, 400
 
        results = self.db.find_by_name(name)
        if not results:
            return {"message": f"Không tìm thấy ai tên '{name}'", "data": []}, 404
 
        return {"total": len(results), "query": name, "data": [p.to_dict() for p in results]}, 200
 
    def get_by_id(self, person_id: int):
        person = self.db.find_by_id(person_id)
        if not person:
            return {"error": f"Không tìm thấy người với ID {person_id}"}, 404
        return person.to_dict(), 200
 
    def create(self, data: dict):
        required = ["name", "age", "job", "country"]
        missing  = [f for f in required if f not in data]
        if missing:
            return {"error": f"Thiếu các trường: {', '.join(missing)}"}, 400
 
        person = Person(
            id      = 0,  # sẽ được gán lại trong db.add()
            name    = data["name"],
            age     = data["age"],
            job     = data["job"],
            country = data["country"],
        )
        created = self.db.add(person)
        return created.to_dict(), 201
 
 
 
class PersonController:
    def __init__(self, service: PersonService):
        self.service = service
 
    def register(self, app: Flask):
        app.add_url_rule("/api/people",           "get_all",    self.get_all,       methods=["GET"])
        app.add_url_rule("/api/people/search",    "search",     self.search,        methods=["GET"])
        app.add_url_rule("/api/people/<int:pid>", "get_by_id",  self.get_by_id,     methods=["GET"])
        app.add_url_rule("/api/people",           "create",     self.create_person, methods=["POST"])
 
    def get_all(self):
        return jsonify(self.service.get_all())
 
    def search(self):
        name = request.args.get("name", "")
        result, status = self.service.search_by_name(name)
        return jsonify(result), status
 
    def get_by_id(self, pid: int):
        result, status = self.service.get_by_id(pid)
        return jsonify(result), status
 
    def create_person(self):
        data = request.get_json()
        if not data:
            return jsonify({"error": "Body phải là JSON"}), 400
        result, status = self.service.create(data)
        return jsonify(result), status
 
 

 
def create_app() -> Flask:
    app = Flask(__name__)
 
    db         = PersonDatabase()
    service    = PersonService(db)
    controller = PersonController(service)
    controller.register(app)
 
    return app
 
 
 
if __name__ == "__main__":
    print("🚀 Server đang chạy tại http://127.0.0.1:5000")
    print("🔍 Tìm Leonardo: http://127.0.0.1:5000/api/people/search?name=leonardo")
    create_app().run(debug=True)

    @app.route("/")
    def home():
        return {
        "message": "API is running"
    }