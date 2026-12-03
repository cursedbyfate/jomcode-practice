#Work example 2: Filter and transform

posts = [{"title": "Hello", "views": 2},
          {"title": "Launch", "views": 12},]
popular = [p["title"].upper() for p in posts
           if p["views"] >= 10]
print(popular)
