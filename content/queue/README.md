# Queue

Finished card-news posts waiting to go live. `build.py` does not read this folder.
The scheduled blog run publishes from here first (oldest card date first), within the 2-posts-per-run limit:
`git mv content/queue/<file>.json content/posts/` then `./deploy.sh`.
A drive_folder listed here counts as already handled (don't write it again).
