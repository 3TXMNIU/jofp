from flask import Flask, request, send_file, after_this_request
import yt_dlp
import os
import uuid

app = Flask(__name__)

@app.route('/download')
def download():
    video_url = request.args.get('url')
    if not video_url:
        return "يرجى وضع رابط فيديو!", 400

    # توليد اسم ملف عشوائي لتجنب التداخل
    filename = f"audio_{uuid.uuid4().hex}"
    
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': filename + '.%(ext)s',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(video_url, download=True)
            final_filename = filename + ".mp3"

        @after_this_request
        def remove_file(response):
            try:
                os.remove(final_filename)
            except Exception as e:
                print(f"Error deleting file: {e}")
            return response

        return send_file(final_filename, as_attachment=True, download_name="Baron_Music.mp3")

    except Exception as e:
        return str(e), 500

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
