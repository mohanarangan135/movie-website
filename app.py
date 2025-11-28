from flask import Flask, render_template, url_for, jsonify, request, session, redirect, flash
import json
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'mmr_movies_secret_key_2025'

# ---------------- MOVIE DATA ---------------- #

movies_data = {
    "Avengers Endgame": {
        "img": "images/avengers.jpeg",
        "video": "videos/avengg.mp4",
        "480p": "videos/avengg.mp4",
        "720p": "videos/avengg.mp4",
        "1080p": "videos/avengg.mp4"
    },
        "Titanic": {
        "img": "images/titanic.jpg",
        "video": "videos/titanic.mp4",
        "480p": "videos/titanic.mp4",
        "720p": "videos/titanic.mp4",
        "1080p": "videos/titanic.mp4"
    },
        "The Shawshank Redemption": {
        "img": "images/sr.jpg",
        "video": "videos/san.mp4",
        "480p": "videos/san.mp4",
        "720p": "videos/san.mp4",
        "1080p": "videos/san.mp4"
    },
    "Spider-Man No Way Home": {
        "img": "images/spider.jpeg",
        "video": "videos/spider.mp4",
        "480p": "videos/spider.mp4",
        "720p": "videos/spider.mp4",
        "1080p": "videos/spider.mp4"
    },
    "Black Panther": {
        "img": "images/black.jpeg",
        "video": "videos/black.mp4",
        "480p": "videos/black.mp4",
        "720p": "videos/black.mp4",
        "1080p": "videos/black.mp4"
    },
    "Interstellar": {
        "img": "images/interstellar.jpeg",
        "video": "videos/inters.mp4",
        "480p": "videos/inters.mp4",
        "720p": "videos/inters.mp4",
        "1080p": "videos/inters.mp4"
    },
    "Joker": {
        "img": "images/joker.jpeg",
        "video": "videos/joker.mp4",
        "480p": "videos/joker.mp4",
        "720p": "videos/joker.mp4",
        "1080p": "videos/joker.mp4"
    },
    "Avatar 2 – The Way of Water": {
        "img": "images/avatar.jpeg",
        "video": "videos/ava.mp4",
        "480p": "videos/ava.mp4",
        "720p": "videos/ava.mp4",
        "1080p": "videos/ava.mp4"
    },
    "Fast & Furious 9": {
        "img": "images/fsf.jpeg",
        "video": "videos/black_720p.mp4",
        "480p": "videos/black_480p.mp4",
        "720p": "videos/black_720p.mp4",
        "1080p": "videos/black_1080p.mp4"
    },
    "KGF Chapter 2": {
        "img": "images/kgf2.jpeg",
        "video": "videos/black_720p.mp4",
        "480p": "videos/black_480p.mp4",
        "720p": "videos/black_720p.mp4",
        "1080p": "videos/black_1080p.mp4"
    },
    "Oppenheimer": {
        "img": "images/open.jpeg",
        "video": "videos/black_720p.mp4",
        "480p": "videos/black_480p.mp4",
        "720p": "videos/black_720p.mp4",
        "1080p": "videos/black_1080p.mp4"
    },
    "Dune Part Two": {
        "img": "images/Dune.jpeg",
        "video": "videos/dunn.mp4",
        "480p": "videos/black_480p.mp4",
        "720p": "videos/black_720p.mp4",
        "1080p": "videos/black_1080p.mp4"
    },
    "Superman": {
        "img": "images/superman.jpg",
        "video": "videos/inters.mp4",
        "480p": "videos/black_480p.mp4",
        "720p": "videos/black_720p.mp4",
        "1080p": "videos/black_1080p.mp4"
    },
    "Jurassic World Rebirth": {
        "img": "images/jw.jpg",
        "video": "videos/inters.mp4",
        "480p": "videos/black_480p.mp4",
        "720p": "videos/black_720p.mp4",
        "1080p": "videos/black_1080p.mp4"
    },
     "Thalapathi": {
        "img": "images/tp.jpg",
        "video": "videos/thala.mp4",
        "480p": "videos/thala.mp4",
        "720p": "videos/thala.mp4",
        "1080p": "videos/thala.mp4"
    },
    "Anbe Sivam": {
        "img": "images/ab.jpg",
        "video": "videos/black_720p.mp4",
        "480p": "videos/black_480p.mp4",
        "720p": "videos/black_720p.mp4",
        "1080p": "videos/black_1080p.mp4"
    },
    "Meiyazhagan": {
        "img": "images/mee.jpg",
        "video": "videos/me.mp4",
        "480p": "videos/me.mp4",
        "720p": "videos/me.mp4",
        "1080p": "videos/me.mp4"
    },
    "Thuppaki": {
        "img": "images/thup.jpeg",
        "video": "videos/black_720p.mp4",
        "480p": "videos/black_480p.mp4",
        "720p": "videos/black_720p.mp4",
        "1080p": "videos/black_1080p.mp4"
    },
    "Vikram": {
        "img": "images/vik.jpeg",
        "video": "videos/black_720p.mp4",
        "480p": "videos/black_480p.mp4",
        "720p": "videos/black_720p.mp4",
        "1080p": "videos/black_1080p.mp4"
    },
    "Soorarai Pottru": {
        "img": "images/sp.jpg",
        "video": "videos/black_720p.mp4",
        "480p": "videos/black_480p.mp4",
        "720p": "videos/black_720p.mp4",
        "1080p": "videos/black_1080p.mp4"
    },
    "Jailer": {
        "img": "images/jailer.jpeg",
        "video": "videos/black_720p.mp4",
        "480p": "videos/black_480p.mp4",
        "720p": "videos/black_720p.mp4",
        "1080p": "videos/black_1080p.mp4"
    },
    "Kandukondain Kandukondain": {
        "img": "images/kkk.jpeg",
        "video": "videos/black_720p.mp4",
        "480p": "videos/black_480p.mp4",
        "720p": "videos/black_720p.mp4",
        "1080p": "videos/black_1080p.mp4"
    },
    "La La Land": {
        "img": "images/lala.jpg",
        "video": "videos/la.mp4",
        "480p": "videos/la.mp4",
        "720p": "videos/la.mp4",
        "1080p": "videos/la.mp4"
    },
    "Fight Club": {
        "img": "images/fc.jpg",
        "video": "videos/black_720p.mp4",
        "480p": "videos/black_480p.mp4",
        "720p": "videos/black_720p.mp4",
        "1080p": "videos/black_1080p.mp4"
    },
    "Inception": {
        "img": "images/ins.jpeg",
        "video": "videos/black_720p.mp4",
        "480p": "videos/black_480p.mp4",
        "720p": "videos/black_720p.mp4",
        "1080p": "videos/black_1080p.mp4"
    },
    
       "The Dark Knight": {
        "img": "images/dark.jpeg",
        "video": "videos/black_720p.mp4",
        "480p": "videos/black_480p.mp4",
        "720p": "videos/black_720p.mp4",
        "1080p": "videos/black_1080p.mp4"
    },
    "Mission Impossible 7": {
        "img": "images/imp7.jpeg",
        "video": "videos/black_720p.mp4",
        "480p": "videos/black_480p.mp4",
        "720p": "videos/black_720p.mp4",
        "1080p": "videos/black_1080p.mp4"
    },
    "John Wick 4": {
        "img": "images/john.jpeg",
        "video": "videos/black_720p.mp4",
        "480p": "videos/black_480p.mp4",
        "720p": "videos/black_720p.mp4",
        "1080p": "videos/black_1080p.mp4"
    },
    "Tenet": {
        "img": "images/tnt.jpeg",
        "video": "videos/black_720p.mp4",
        "480p": "videos/black_480p.mp4",
        "720p": "videos/black_720p.mp4",
        "1080p": "videos/black_1080p.mp4"
    },
}

# Your original movie lists -------------------
popularMovies = [
    {"title": "Avengers Endgame", "img": "images/avengers.jpeg"},
    {"title": "Interstellar", "img": "images/interstellar.jpeg"},
    {"title": "Joker", "img": "images/joker.jpeg"},
    {"title": "Titanic", "img": "images/titanic.jpg"},
    {"title": "The Shawshank Redemption", "img": "images/sr.jpg"},
    {"title": "Spider-Man No Way Home", "img": "images/spider.jpeg"},
    {"title": "Black Panther", "img": "images/black.jpeg"},
]

newReleases = [
    {"title": "Avatar 2 – The Way of Water", "img": "images/avatar.jpeg"},
    {"title": "Fast & Furious 9", "img": "images/fsf.jpeg"},
    {"title": "Oppenheimer", "img": "images/open.jpeg"},
    {"title": "Dune Part Two", "img": "images/Dune.jpeg"},
    {"title": "Superman", "img": "images/superman.jpg"},
    {"title": "Jurassic World Rebirth", "img": "images/jw.jpg"},
    {"title": "KGF Chapter 2", "img": "images/kgf2.jpeg"}
]

tamilMovies = [
    {"title": "Thalapathi", "img": "images/tp.jpg"},
    {"title": "Anbe Sivam", "img": "images/ab.jpg"},
    {"title": "Kandukondain Kandukondain", "img": "images/kkk.jpeg"},
    {"title": "Meiyazhagan", "img": "images/mee.jpg"},
    {"title": "Vikram", "img": "images/vik.jpeg"},
    {"title": "Soorarai Pottru ", "img": "images/sp.jpg"},
    {"title": "Jailer", "img": "images/jailer.jpeg"},
]

hollywoodMovies = [
    {"title": "La La Land", "img": "images/lala.jpg"},
    {"title": "Fight Club", "img": "images/fc.jpg"},
    {"title": "Inception", "img": "images/ins.jpeg"},
    {"title": "The Dark Knight", "img": "images/dark.jpeg"},
    {"title": "John Wick 4", "img": "images/john.jpeg"},
    {"title": "Mission Impossible 7", "img": "images/imp7.jpeg"},
    {"title": "Tenet", "img": "images/tnt.jpeg"},
]


# -------------- DOWNLOAD PAGE ROUTE ---------------- #

@app.route("/download/<movie>")
def download(movie):
    if movie not in movies_data:
        return f"<h1>❌ ERROR: No video found for {movie}</h1>"

    movie_info = movies_data[movie]

    video_links = {
        "480p": url_for("static", filename=movie_info["480p"]),
        "720p": url_for("static", filename=movie_info["720p"]),
        "1080p": url_for("static", filename=movie_info["1080p"]),
    }

    poster = url_for("static", filename=movie_info["img"])
    reference_video = url_for("static", filename=movie_info["video"])

    return render_template(
        "download.html",
        movie=movie,
        poster=poster,
        video=reference_video,  # playable reference video
        video_links=video_links
    )


# ---------------- API ENDPOINTS ---------------- #

@app.route("/api/movies")
def api_movies():
    """Get all movies as JSON"""
    all_movies = popularMovies + newReleases + tamilMovies + hollywoodMovies
    return jsonify({"movies": all_movies, "total": len(all_movies)})

@app.route("/api/search/<query>")
def api_search(query):
    """Search movies via API"""
    all_movies = popularMovies + newReleases + tamilMovies + hollywoodMovies
    results = [m for m in all_movies if query.lower() in m["title"].lower()]
    return jsonify({"results": results, "count": len(results)})

@app.route("/api/stats")
def api_stats():
    """Get movie statistics"""
    return jsonify({
        "popular": len(popularMovies),
        "new_releases": len(newReleases), 
        "tamil": len(tamilMovies),
        "hollywood": len(hollywoodMovies),
        "total": len(popularMovies + newReleases + tamilMovies + hollywoodMovies)
    })

# ---------------- SEARCH FUNCTIONALITY ---------------- #

@app.route("/search")
def search():
    """Search page with results"""
    query = request.args.get('q', '')
    if not query:
        return redirect('/')
    
    all_movies = popularMovies + newReleases + tamilMovies + hollywoodMovies
    results = [m for m in all_movies if query.lower() in m["title"].lower()]
    
    return render_template('search_results.html', 
                         query=query, 
                         results=results, 
                         count=len(results))

# ---------------- MOVIE DETAILS ---------------- #

@app.route("/movie/<title>")
def movie_details(title):
    """Individual movie details page"""
    if title in movies_data:
        movie_info = movies_data[title]
        return render_template('movie_details.html', 
                             title=title, 
                             movie=movie_info)
    return "Movie not found", 404

# ---------------- FAVORITES SYSTEM ---------------- #

@app.route("/favorites")
def favorites():
    """User favorites page"""
    user_favorites = session.get('favorites', [])
    return render_template('favorites.html', favorites=user_favorites)

@app.route("/add_favorite", methods=['POST'])
def add_favorite():
    """Add movie to favorites"""
    movie_title = request.json.get('title')
    if 'favorites' not in session:
        session['favorites'] = []
    
    if movie_title not in session['favorites']:
        session['favorites'].append(movie_title)
        session.modified = True
        return jsonify({"success": True, "message": "Added to favorites"})
    
    return jsonify({"success": False, "message": "Already in favorites"})

@app.route("/remove_favorite", methods=['POST'])
def remove_favorite():
    """Remove movie from favorites"""
    movie_title = request.json.get('title')
    if 'favorites' in session and movie_title in session['favorites']:
        session['favorites'].remove(movie_title)
        session.modified = True
        return jsonify({"success": True, "message": "Removed from favorites"})
    
    return jsonify({"success": False, "message": "Not in favorites"})



# ---------------- UTILITY FUNCTIONS ---------------- #

@app.route("/health")
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "version": "1.0.0"
    })

@app.route("/sitemap")
def sitemap():
    """Generate sitemap"""
    urls = []
    for movie in movies_data.keys():
        urls.append(f"/download/{movie}")
        urls.append(f"/movie/{movie}")
    
    return jsonify({"urls": urls, "total": len(urls)})



# ---------------- HOME PAGE ---------------- #

@app.route("/")
def home():
    return render_template(
        "index.html",
        popular=popularMovies,
        new=newReleases,
        tamil=tamilMovies,
        holly=hollywoodMovies
    )

# ---------------- ERROR HANDLERS ---------------- #

@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def server_error(error):
    return render_template('500.html'), 500

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)
