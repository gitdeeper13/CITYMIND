#!/usr/bin/env python3

"""CITYMIND v1.0.0 Upload - PyPI"""

import requests
import hashlib
import os
import glob

TOKEN = "YOUR_PYPI_TOKEN_HERE"

print("="*60)
print("🏙️ CITYMIND v1.0.0 Upload - PyPI")
print("="*60)
print("Urban Human Systems Intelligence Framework")
print("Independent Subsystem Modeling with AI-Enhanced Aggregation")
print("CITY-INTEL-01 · Version 1.0.0 · May 2026")
print("="*60)

# قراءة README.md
try:
    with open('README.md', 'r', encoding='utf-8') as f:
        readme = f.read()
    print(f"\n📄 README.md: {len(readme)} characters")
except FileNotFoundError:
    print("\n⚠️ README.md not found, using fallback description")
    readme = """CITYMIND: Urban Human Systems Intelligence Framework — Independent Subsystem Modeling with AI-Enhanced Aggregation.

Five independent urban subsystems: Transport Flow, Population Density, Energy Consumption, Mobility Behavior, and Infrastructure Load. Each subsystem is modeled independently and aggregated into the Urban Health Index (UHI) with AI serving strictly as an optimization and enhancement layer.

Features:
- TFS: Transport Flow Subsystem with BPR congestion function
- PDS: Population Density Subsystem with spatial distribution
- ECS: Energy Consumption Subsystem with supply-demand balance
- MBS: Mobility Behavior Subsystem with mode share analysis
- ILS: Infrastructure Load Subsystem with geometric mean (k=6)
- AI-assisted dynamic weight calibration (Σwᵢ = 1.0)
- Mahalanobis anomaly detection
- Four-level governance thresholds (UHI ≥ 0.85, 0.70, 0.55)
- Real-time monitoring dashboard"""

# البحث عن ملفات التوزيع
wheel_files = glob.glob("dist/*.whl")
tar_files = glob.glob("dist/*.tar.gz")

if not wheel_files and not tar_files:
    print("\n❌ No distribution files found. Building package...")
    os.system("python -m build")
    
    wheel_files = glob.glob("dist/*.whl")
    tar_files = glob.glob("dist/*.tar.gz")

print(f"\n📦 Distribution files:")
for f in wheel_files + tar_files:
    print(f"   • {os.path.basename(f)}")

upload_success = False

for filepath in wheel_files + tar_files:
    filename = os.path.basename(filepath)
    print(f"\n📤 Uploading: {filename}")

    # تحديد نوع الملف
    if filename.endswith('.tar.gz'):
        filetype = 'sdist'
        pyversion = 'source'
    else:
        filetype = 'bdist_wheel'
        pyversion = 'py3'

    # حساب الهاشات
    with open(filepath, 'rb') as f:
        content = f.read()
    md5_hash = hashlib.md5(content).hexdigest()
    sha256_hash = hashlib.sha256(content).hexdigest()

    # بيانات الرفع لـ CITYMIND
    data = {
        ':action': 'file_upload',
        'metadata_version': '2.1',
        'name': 'citymind-engine',
        'version': '1.0.0',
        'filetype': filetype,
        'pyversion': pyversion,
        'md5_digest': md5_hash,
        'sha256_digest': sha256_hash,
        'description': readme,
        'description_content_type': 'text/markdown',
        'author': 'Samir Baladi',
        'author_email': 'gitdeeper@gmail.com',
        'license': 'MIT',
        'summary': 'CITYMIND: Urban Human Systems Intelligence Framework — Independent Subsystem Modeling with AI-Enhanced Aggregation',
        'home_page': 'https://citymind-v1.netlify.app',
        'requires_python': '>=3.9',
        'keywords': 'urban-systems, human-intelligence, transport-flow, population-density, energy-consumption, mobility-behavior, infrastructure-load, urban-health-index, ai-enhancement'
    }

    # رفع الملف
    try:
        with open(filepath, 'rb') as f:
            response = requests.post(
                'https://upload.pypi.org/legacy/',
                files={'content': (filename, f, 'application/octet-stream')},
                data=data,
                auth=('__token__', TOKEN),
                timeout=90,
                headers={'User-Agent': 'CITYMIND-Uploader/1.0.0'}
            )

        print(f"   Status: {response.status_code}")

        if response.status_code == 200:
            print("   ✅✅✅ SUCCESS!")
            upload_success = True
        else:
            print(f"   ❌ Error: {response.text[:300]}")
    except Exception as e:
        print(f"   ❌ Exception: {str(e)}")

print("\n" + "="*60)
if upload_success:
    print("✅ CITYMIND v1.0.0 uploaded successfully!")
    print("🔗 https://pypi.org/project/citymind-engine/1.0.0/")
else:
    print("⚠️ Upload completed with some issues.")
    print("🔗 https://pypi.org/project/citymind-engine/")
print("="*60)

print("\n📦 Install CITYMIND:")
print("   pip install citymind-engine")
print("")
print("📖 Documentation:")
print("   https://citymind-v1.netlify.app")
print("")
print("📊 Governance Dashboard:")
print("   https://citymind-v1.netlify.app/dashboard")
print("")
print("🔬 Cite:")
print("   DOI: 10.5281/zenodo.20444647")
print("   OSF: 10.17605/OSF.IO/AN2HV")
