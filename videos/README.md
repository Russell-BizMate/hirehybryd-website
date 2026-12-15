# Videos

MP4s are hosted in the Hybryd app's Supabase storage bucket (`videos/`), not in this repo. Posters (1280x720 JPG, under 80 KB) live in `posters/<clip>.jpg`.

To publish a clip:
1. Upload `<clip>.mp4` to the bucket and `posters/<clip>.jpg` here.
2. Add an entry to `manifest.json`:
   "OW-3": {"sec": 33, "uploadDate": "2026-12-20", "transcript": "plain text from the editor's .srt"}
3. Run `python3 _build.py` and push. Every slot that uses that clip switches from the fallback quote to the video, with VideoObject markup.
