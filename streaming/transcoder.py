"""Video transcoding for HLS/DASH."""

class VideoTranscoder:
    """Transcode videos to streaming formats."""
    
    def transcode_hls(self, input_file: str, output_dir: str) -> str:
        return f"{output_dir}/master.m3u8"
    
    def transcode_dash(self, input_file: str, output_dir: str) -> str:
        return f"{output_dir}/manifest.mpd"
