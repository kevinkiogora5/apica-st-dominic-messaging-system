from app.entry.__init__ import create_app

app = create_app("development")  # ✅ use the factory function

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)