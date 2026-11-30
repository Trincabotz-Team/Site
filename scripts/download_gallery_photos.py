import os
import subprocess
import shutil

GALLERY_PHOTOS = {
    # Asterion
    'asterion_arena': {'id': '1Dp-BI_5tXdOUysByvtI5wzG5siXRbUL5', 'out': 'assets/robos/gallery/asterion_arena.jpg'},
    'asterion_pit': {'id': '1uSAKSzDkt77xndMF-xhhgjbA01ec5C2G', 'out': 'assets/robos/gallery/asterion_pit.jpg'},
    'asterion_vs_caragor': {'id': '1jCxBsro5GPcwbD3K0ije3sS7XdC0DPjb', 'out': 'assets/robos/gallery/asterion_vs_caragor.jpg'},
    
    # Caragor
    'caragor_arena': {'id': '1g7yVao3Ht9_kNtuhgxtPvtG31lu6Qcl6', 'out': 'assets/robos/gallery/caragor_arena.jpg'},
    'caragor_pit': {'id': '13ComKLMSM05BHW_IRXaycy04AXzb268f', 'out': 'assets/robos/gallery/caragor_pit.jpg'},
    
    # Cronos
    'cronos_bench': {'id': '12gQ23ANuKsfT3v83NFbuWvcgGQ0rKqmF', 'out': 'assets/robos/gallery/cronos_bench.jpg'},
    'cronos_chassis': {'id': '12XXQ2Xsc057EM9MvIgEq7ConwHKc5KL7', 'out': 'assets/robos/gallery/cronos_chassis.jpg'},
    
    # Orthus
    'orthus_angle': {'id': '1VJK_-V1OT0BrXu_zKM7uc8UXDOccedp5', 'out': 'assets/robos/gallery/orthus_angle.jpg'},
    'orthus_pit': {'id': '1C5BpEb_G7jXR7EVP7I7hI4WH7NR8nTCO', 'out': 'assets/robos/gallery/orthus_pit.jpg'},
    
    # Muzamboy
    'muzamboy_detail': {'id': '1qk9essdOQsPcMuNLE7ReiQf098JMVg0a', 'out': 'assets/robos/gallery/muzamboy_detail.jpg'},
    'muzamboy_arena': {'id': '17ppbGQUu34jjTPiDq6BoztEWb28yi5N0', 'out': 'assets/robos/gallery/muzamboy_arena.jpg'},
    
    # Drumsday
    'drumsday_pit': {'id': '1Gt44uvn5UoD27CILZCFp9UqnA7-3NRmQ', 'out': 'assets/robos/gallery/drumsday_pit.jpg'},
    'drumsday_combat': {'id': '1ZHKisMOUv8tm7CWMIueO5dqVlH4PU2hD', 'out': 'assets/robos/gallery/drumsday_combat.jpg'},
    
    # Tomahawk
    'tomahawk_blade': {'id': '1KdL8IB9TUfVDFd-UzAHqSw9ItbW0UjZV', 'out': 'assets/robos/gallery/tomahawk_blade.jpg'},
    'tomahawk_pit': {'id': '1kMZMOOTPhIkUevTjlNc4nhNY8MUsAsYB', 'out': 'assets/robos/gallery/tomahawk_pit.jpg'},
    
    # Asterin
    'asterin_front': {'id': '1oyvWGp6XjTeEi8xDfj9iQI8Jy0mOLDyj', 'out': 'assets/robos/gallery/asterin_front.jpg'},
    'asterin_pit': {'id': '1BwIui3tMimsIjZrCPPU9BUTR3R2yrbzR', 'out': 'assets/robos/gallery/asterin_pit.jpg'},
    
    # Sirius
    'sirius_bench': {'id': '1V8w5EH60s45IFEEGbNk4zR4GAqTZTKRO', 'out': 'assets/robos/gallery/sirius_bench.jpg'},
    'sirius_pit': {'id': '1c3FrzJSRYpGBxc6lw9-TnFtVPysaH8Bb', 'out': 'assets/robos/gallery/sirius_pit.jpg'},
    
    # Plankton
    'plankton_detail': {'id': '1wWYRY5zWO4zkvQE0c0od3U-lxNpROzvn', 'out': 'assets/robos/gallery/plankton_detail.jpg'},
    'plankton_pit': {'id': '1GBvTwtmXKWAnO5v7-Ywj_W7xlMbBZbuE', 'out': 'assets/robos/gallery/plankton_pit.jpg'},
    
    # Ártemis
    'artemis_bench': {'id': '1HoGCw5L5XcWyQ0phVuacTOBazVcs2EVf', 'out': 'assets/robos/gallery/artemis_bench.jpg'},
    
    # Nêmesis
    'nemesis_sensors': {'id': '1lVK_9-C5_3ROjT3bXfQBJ7H81wgC2kZr', 'out': 'assets/robos/gallery/nemesis_sensors.jpg'},
    'nemesis_pit': {'id': '1mhuftI7L5tJFD2KAs9iAGDHLlIMyqgZF', 'out': 'assets/robos/gallery/nemesis_pit.jpg'},
    
    # Ícarus
    'icarus_track': {'id': '1NEi7_wZhuATicM-VIiq6D1tI32QzNlIu', 'out': 'assets/robos/gallery/icarus_track.jpg'},
    'icarus_chassis': {'id': '1bIsIiCTmHK2GW4OytxRDdzrlrG24n1mf', 'out': 'assets/robos/gallery/icarus_chassis.jpg'},
    
    # Micromouse
    'micromouse_maze': {'id': '12ga2uy9l2frcWkNvcKpyWxVsxZXs4B9x', 'out': 'assets/robos/gallery/micromouse_maze.jpg'},
    'micromouse_pcb': {'id': '1yCgUR_3fs7HWudQAKFepzd8uwi7TkGFS', 'out': 'assets/robos/gallery/micromouse_pcb.jpg'},
    
    # Fúria da Noite (Sumô 3kg)
    'furia_blade': {'id': '1BvrPdFwBIabXuZk6BlwIoTTjeD9vqNlL', 'out': 'assets/robos/gallery/furia_blade.jpg'},
    'furia_dohyo': {'id': '1ZgX8ksquz2FuBj0s0stNK2P3FLYF5Uec', 'out': 'assets/robos/gallery/furia_dohyo.jpg'},
    
    # Raiden (Mini Sumô)
    'raiden_side': {'id': '1W7Lcp3W2p1Uj9cipc9xJ6iJG_ZdijPEG', 'out': 'assets/robos/gallery/raiden_side.jpg'},
    'raiden_bench': {'id': '1WNG5MMEQB0OuzDkSd18w4IK5A5y1n5P7', 'out': 'assets/robos/gallery/raiden_bench.jpg'},
    
    # Frankie / Hockey
    'frankie_match': {'id': '1-L6mHAZ8Rb8f-_vuthmdnUzVhzKsO5mO', 'out': 'assets/robos/gallery/frankie_match.jpg'},
    'frankie_rink': {'id': '1jaPi5_Oig3pzR-lGfLlbKJtsbVxV79NY', 'out': 'assets/robos/gallery/frankie_rink.jpg'},
    
    # RCX 2026 Arena
    'rcx_2026_arena1': {'id': '1MmugRfKo_bUID66lZYkvYsRaFtmDEG-3', 'out': 'assets/robos/gallery/rcx_2026_arena1.jpg'},
    'rcx_2026_arena2': {'id': '1Nh8dUSXSQvrrfULMYlB5i-Y9AmRkQdIB', 'out': 'assets/robos/gallery/rcx_2026_arena2.jpg'},
    
    # Iron Cup 2025 Instagram Highlights
    'ironcup_insta_1': {'id': '1bZ8l5nm3z0lnJRBDKQmeILPabMnNRnsb', 'out': 'assets/robos/gallery/ironcup_insta_1.jpg'},
    'ironcup_insta_2': {'id': '1cdfcgQ9OQ-n-AXFXUH_EIsWeRcMYwhp0', 'out': 'assets/robos/gallery/ironcup_insta_2.jpg'},
    'ironcup_insta_3': {'id': '1K8g8ALdSxlWglsyApEPK0b6gMr6pWMFS', 'out': 'assets/robos/gallery/ironcup_insta_3.jpg'}
}

os.makedirs('assets/robos/gallery', exist_ok=True)
os.makedirs('public/assets/robos/gallery', exist_ok=True)

tmp_dir = '/tmp/gdrive_gallery_raw'
os.makedirs(tmp_dir, exist_ok=True)

for key, item in GALLERY_PHOTOS.items():
    raw_path = f"{tmp_dir}/{key}.jpg"
    target_path = item['out']
    public_target_path = f"public/{target_path}"
    
    if os.path.exists(target_path) and os.path.getsize(target_path) > 10000:
        print(f"Skipping already processed {key}")
        continue

    print(f"--> Downloading {key} ({item['id']})...")
    res = subprocess.run(['gdrive', 'readonly', 'download', item['id'], '--out', raw_path], capture_output=True, text=True)
    if res.returncode != 0:
        print(f"Error downloading {key}: {res.stderr}")
        continue
    
    # Resize to max 1100px and compress to ~82%
    subprocess.run(['sips', '-Z', '1100', '-s', 'formatOptions', '82', raw_path, '--out', target_path], capture_output=True)
    shutil.copy2(target_path, public_target_path)
    print(f"✓ Saved {target_path} ({os.path.getsize(target_path) // 1024} KB)")

print("\nAll gallery photos downloaded and optimized successfully!")
