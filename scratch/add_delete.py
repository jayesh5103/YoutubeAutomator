import sqlite3
import os

def delete_pipeline(pipeline_id: int):
    # Fetch paths to delete files
    from database import DB_PATH
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT video_path, thumbnail_path FROM video_pipeline WHERE id = ?", (pipeline_id,))
    row = cursor.fetchone()
    
    if row:
        video_path, thumbnail_path = row
        if video_path and os.path.exists(video_path):
            try:
                os.remove(video_path)
            except:
                pass
        if thumbnail_path and os.path.exists(thumbnail_path):
            try:
                os.remove(thumbnail_path)
            except:
                pass

    # Delete related records
    cursor.execute("DELETE FROM script_edit_history WHERE pipeline_id = ?", (pipeline_id,))
    cursor.execute("DELETE FROM beat_versions WHERE pipeline_id = ?", (pipeline_id,))
    cursor.execute("DELETE FROM timeline_edits WHERE pipeline_id = ?", (pipeline_id,))
    cursor.execute("DELETE FROM pipeline_log WHERE pipeline_id = ?", (pipeline_id,))
    cursor.execute("DELETE FROM video_pipeline WHERE id = ?", (pipeline_id,))

    conn.commit()
    conn.close()
