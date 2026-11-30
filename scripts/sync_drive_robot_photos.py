import os
import subprocess
import shutil
import json

ROBOT_PHOTOS = {
    'asterion': {
        'id': '1fqEKiHR-MPActpQH2dQIFaEsMKtFp-NC',
        'ext': 'jpg',
        'target': 'assets/robos/asterion.jpg'
    },
    'cronos': {
        'id': '12gFeLsPRWnROQV2y7iMAbTfpDu97JJww',
        'ext': 'jpg',
        'target': 'assets/robos/cronos.jpg'
    },
    'caragor': {
        'id': '13CmAgHkaXNpTlgw-VmBX2bc8xtUCBFxu',
        'ext': 'jpg',
        'target': 'assets/robos/caragor.jpg'
    },
    'f18': {
        'id': '1hTqneHTUcG1mH-E2WynwQZ1tU3KgjkSA',
        'ext': 'png',
        'target': 'assets/robos/f18.png'
    },
    'orthus': {
        'id': '1IL1x4JH18DtnBlFMwCkb4lKAgNZRFWDp',
        'ext': 'jpg',
        'target': 'assets/robos/orthus.jpg'
    },
    'muzamboy': {
        'id': '1_aw4dAx__IhpQO0uf9diMCJn61QjL6ew',
        'ext': 'jpg',
        'target': 'assets/robos/muzamboy.jpg'
    },
    'drumsday': {
        'id': '1cMAyBV4atGzVNHNfK9quRlkwySOcHItE',
        'ext': 'jpg',
        'target': 'assets/robos/drumsday.jpg'
    },
    'tomahawk': {
        'id': '1woKgpk3mWHoLYApRuDgY5f3ICMPLFBqP',
        'ext': 'jpg',
        'target': 'assets/robos/tomahawk.jpg'
    },
    'asterin': {
        'id': '1yOFkOyDVUnKj-GV8SfXvoD3QWieqDgIi',
        'ext': 'jpg',
        'target': 'assets/robos/asterin.jpg'
    },
    'sirius': {
        'id': '1UvETaRvFTO7f4DKludPuKpqhxwx5suTJ',
        'ext': 'jpg',
        'target': 'assets/robos/sirius.jpg'
    },
    'plankton': {
        'id': '1V5bvi42wj6OhiOxJLWX-DOLaRG_01zVr',
        'ext': 'jpg',
        'target': 'assets/robos/plankton.jpg'
    },
    'stonks': {
        'id': '1QUO2_FI-QYYKMdw58-qh9UgVD9Z-7swH',
        'ext': 'jpg',
        'target': 'assets/robos/stonks.jpg'
    },
    'antares': {
        'id': '1gfH2q9DziPc9dWw0QCcVo84eyvmcNyk9',
        'ext': 'jpg',
        'target': 'assets/robos/antares.jpg'
    },
    'nb': {
        'id': '1QMSE73mDoLHFaSTwR_NqeacwQ4fdgTFe',
        'ext': 'jpg',
        'target': 'assets/robos/nb.jpg'
    },
    'artemis': {
        'id': '1h-lJJVIQl6XSf1ILP3XzxY8gZe_ACeeo',
        'ext': 'jpg',
        'target': 'assets/robos/artemis.jpg'
    },
    'nemesis': {
        'id': '1CaXn_eaY89QGbPmcqaX2Dc51xzna1ZcV',
        'ext': 'jpg',
        'target': 'assets/robos/nemesis.jpg'
    },
    'icarus': {
        'id': '1oON_DAQjnqs8aINRLragE8Uk2hKba7Wa',
        'ext': 'jpg',
        'target': 'assets/robos/icarus.jpg'
    },
    'micromouse': {
        'id': '1i_CZ15hPJD5NccCGO9Dq62kJ1n6FRPdU',
        'ext': 'jpg',
        'target': 'assets/robos/micromouse.jpg'
    },
    'raiden': {
        'id': '1VpN3Y3dPsyYU7TapwyylXSNSSrOay5Dp',
        'ext': 'jpg',
        'target': 'assets/robos/raiden.jpg'
    },
    'furia_da_noite': {
        'id': '1VnsGMBSb_wZBMkMziwq6eq3qP9Dzyv4H',
        'ext': 'jpg',
        'target': 'assets/robos/furia_da_noite.jpg'
    },
    'frankie': {
        'id': '1nGbUEpUxJF1IFkUYdJoSTYLtXu5DAT6a',
        'ext': 'jpg',
        'target': 'assets/robos/frankie.jpg'
    },
    'legoberto': {
        'id': '1OT6ETLUvcMjhJa6V6tyX9eyzmA6zNed2',
        'ext': 'jpg',
        'target': 'assets/robos/legoberto.jpg'
    },
    'hockey_pro': {
        'id': '1oZn9W5t4Qds4SJiQtHGZ0EkZ5Jp75cat',
        'ext': 'jpg',
        'target': 'assets/robos/hockey_pro.jpg'
    },
    'placa_hades': {
        'id': '1FXRDSEe8YZ9hkE1UrDfzAGaVImBDdlgR',
        'ext': 'jpg',
        'target': 'assets/robos/placa_hades.jpg'
    },
    'placa_medusa': {
        'id': '1EQwUulSrNiVHsm5TfewF_-WA5S6C6FWi',
        'ext': 'jpg',
        'target': 'assets/robos/placa_medusa.jpg'
    }
}

os.makedirs('assets/robos', exist_ok=True)
os.makedirs('public/assets/robos', exist_ok=True)

tmp_dir = '/tmp/gdrive_robos'
os.makedirs(tmp_dir, exist_ok=True)

for key, item in ROBOT_PHOTOS.items():
    raw_path = f"{tmp_dir}/{key}.{item['ext']}"
    target_path = item['target']
    public_target_path = f"public/{target_path}"
    
    # Check if target already exists and is non-empty
    if os.path.exists(target_path) and os.path.getsize(target_path) > 10000 and key in ['asterion']:
        print(f"Skipping already downloaded {key}")
        continue

    print(f"--> Downloading {key} (ID: {item['id']})...")
    res = subprocess.run(['gdrive', 'readonly', 'download', item['id'], '--out', raw_path], capture_output=True, text=True)
    if res.returncode != 0:
        print(f"Error downloading {key}: {res.stderr}")
        continue
    
    # Resize and optimize using sips
    print(f"--> Optimizing {key}...")
    if item['ext'] == 'png':
        subprocess.run(['sips', '-Z', '1200', raw_path, '--out', target_path], capture_output=True)
    else:
        subprocess.run(['sips', '-Z', '1200', '-s', 'formatOptions', '85', raw_path, '--out', target_path], capture_output=True)
    
    # Copy to public/
    shutil.copy2(target_path, public_target_path)
    print(f"✓ Saved {target_path} ({os.path.getsize(target_path) // 1024} KB)")

print("All robot photos processed successfully!")
