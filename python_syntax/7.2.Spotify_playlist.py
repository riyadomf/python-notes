playlist = {
    'title' : 'eargasm',
    'author': 'Riyad',
    'songs' : [
        {
            'title'   : 'Ghorgari',
            'artist'  : ["Highway" ],
            'duration': 4.7
        },
        {
            'title'   : 'Odhora',
            'artist'  : ["Vibe" ],
            'duration': 6.18
        },
        {
            'title'   : 'Heaven knows I\'m miserable now',
            'artist'  : ["The smiths" ],
            'duration': 4.20
        }
    ]
}

for song in playlist['songs']:
    print(song['title'])

total_length = 0

for song in playlist['songs']:
    total_length+= song['duration']

print(total_length)

