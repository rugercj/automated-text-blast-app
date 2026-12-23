# -*- mode: python ; coding: utf-8 -*-


block_cipher = None


a = Analysis(
    ['realproj.py', 'addgroup1.py', 'addmess.py', 'addnewuser.py', 'addrecipcopy.py', 'addrecipient1.py', 'changeuserinput.py', 'changeuserpass.py', 'deletesuccess.py', 'deletesuccessfull.py', 'deleteuser.py', 'editgroup.py', 'editgroupreal.py', 'editmess.py', 'editrecipcopy.py', 'editrecipient1.py', 'groupslist1.py', 'messageslist1.py', 'portsave.py', 'project.py', 'projectwin1.py', 'readreply.py', 'reallydelete.py', 'recipient1.py', 'replyback.py', 'selecterror.py', 'selectrecip.py', 'sendsms1.py', 'sentsuccess.py', 'successadd.py', 'test.py', 'test1.py', 'textblast.py', 'textblastinbox.py', 'updatepass.py', 'updatesuccess.py', 'usersecurity.py', 'warning.py'],
    pathex=[],
    binaries=[],
    datas=[('user.db', '.'), ('selecteduser.db', '.'), ('realcipient.db', '.'), ('ports.db', '.'), ('messagelist.db', '.'), ('inbox.db', '.'), ('grouplist.db', '.')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)
pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='realproj',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
