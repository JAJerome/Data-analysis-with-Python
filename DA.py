# from spotipy.oauth2 import SpotifyClientCredentials
# import spotipy
# import pandas as pd
# import matplotlib.pyplot as plt
# import re

# # Set up Client Credentials
# sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(
#     client_id='793e21eb3a5c447881b244866202d64c',  # Replace with your Client ID
#     client_secret='b064d8d32f124496859cb755fc5ab271'  # Replace with your Client Secret
# ))

# # Full track URL (example: Shape of You by Ed Sheeran)
# track_url = "https://open.spotify.com/track/0MTdYgTZ25sLCO6kVnDoje?si=5712be5c3a4e4322"

# # Extract track ID directly from URL using regex
# track_id = re.search(r'track/([a-zA-Z0-9]+)', track_url).group(1)

# # Fetch track details
# track = sp.track(track_id)
# print(track)
# # Extract metadata
# track_data = {
#     'Track Name': track['name'],
#     'Artist': track['artists'][0]['name'],
#     'Album': track['album']['name'],
#     'Popularity': track['popularity'],
#     'Duration (minutes)': track['duration_ms'] / 60000
# }

# # Display metadata
# print(f"\nTrack Name: {track_data['Track Name']}")
# print(f"Artist: {track_data['Artist']}")
# print(f"Album: {track_data['Album']}")
# print(f"Popularity: {track_data['Popularity']}")
# print(f"Duration: {track_data['Duration (minutes)']:.2f} minutes")

# # Convert metadata to DataFrame
# df = pd.DataFrame([track_data])
# print("\nTrack Data as DataFrame:")
# print(df)

# # Save metadata to CSV
# df.to_csv('spotify_track_data.csv', index=False)

# # Visualize track data
# features = ['Popularity', 'Duration (minutes)']
# values = [track_data['Popularity'], track_data['Duration (minutes)']]

# plt.figure(figsize=(8, 5))
# plt.bar(features, values, color='skyblue', edgecolor='black')
# plt.title(f"Track Metadata for '{track_data['Track Name']}'")
# plt.ylabel('Value')
# plt.show() 



import pandas as pd 
import matplotlib.pyplot as plt 
import re 
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
import mysql.connector 

#spotify client credentials
sp = spotipy.Spotify(
    auth_manager=SpotifyClientCredentials(
        client_id= '793e21eb3a5c447881b244866202d64c',
        client_secret='b064d8d32f124496859cb755fc5ab271'
    )
)

#db_config
db_config ={
    'host':'localhost',
    'user' : 'root',
    'password':'jerome20',
    'database':'spotify'
}


#connecting to db
connection = mysql.connector.connect(**db_config)
cursor = connection.cursor()

#reading the track urls
file_path = 'path_urls.txt'
with open(file_path,'r') as file:
    track_urls = file.readlines()

#processing the urls
for track_url in track_urls:
    track_url = track_url.strip()
    try:
        #extract track id
        track_id = re.search(r'track/([a-zA-Z0-9]+)', track_url).group(1)
        
        # Fetch track details from Spotify API
        track = sp.track(track_id)
        
        # Extract metadata
        track_data = {
            'Track Name': track['name'],
            'Artist': track['artists'][0]['name'],
            'Album': track['album']['name'],
            'Popularity': track['popularity'],
            'Duration_minutes': track['duration_ms'] / 60000
        }
        
        # Insert data into MySQL
        insert_query = """
        INSERT INTO spotify_track (track_name, artist, album, popularity, duration_minutes)
        VALUES (%s, %s, %s, %s, %s)
        """
        cursor.execute(insert_query, (
            track_data['Track Name'],
            track_data['Artist'],
            track_data['Album'],
            track_data['Popularity'],
            track_data['Duration_minutes']
        ))
        connection.commit()

        print(f"Inserted: {track_data['Track Name']} by {track_data['Artist']}")

    except Exception as e:
        print(f"Error processing URL: {track_url}, Error: {e}")

# Close the connection
cursor.close()
connection.close()

print("All tracks have been processed and inserted into the database.")
