from yt_board.src import create_app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)