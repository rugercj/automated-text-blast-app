# -*- mode: python ; coding: utf-8 -*-


block_cipher = None


a = Analysis(
    ['project.py'],
    pathex=[],
    binaries=[],
    datas=[('warning.ui', 'warning.ui'), ('usersecurity.ui', 'usersecurity.ui'), ('updatepass.ui', 'updatepass.ui'), ('textblastinbox.ui', 'textblastinbox.ui'), ('textblast.ui', 'textblast.ui'), ('successfullyupdated.ui', 'successfullyupdated.ui'), ('successfullydeleted.ui', 'successfullydeleted.ui'), ('succesfullyadded.ui', 'succesfullyadded.ui'), ('smswindow.ui', 'smswindow.ui'), ('setuptable.ui', 'setuptable.ui'), ('sentsuccessful.ui', 'sentsuccessful.ui'), ('selectrecip.ui', 'selectrecip.ui'), ('selecterror.ui', 'selecterror.ui'), ('replyback.ui', 'replyback.ui'), ('recipientwindow.ui', 'recipientwindow.ui'), ('reallydelete.ui', 'reallydelete.ui'), ('project.ui', 'project.ui'), ('porterror.ui', 'porterror.ui'), ('messages.ui', 'messages.ui'), ('MessageboxnPopup.ui', 'MessageboxnPopup.ui'), ('groupslist.ui', 'groupslist.ui'), ('editrecipientcopy.ui', 'editrecipientcopy.ui'), ('editrecipient.ui', 'editrecipient.ui'), ('editmess.ui', 'editmess.ui'), ('editgroup1.ui', 'editgroup1.ui'), ('editgroup.ui', 'editgroup.ui'), ('deleteuser.ui', 'deleteuser.ui'), ('deletedsuccessfully.ui', 'deletedsuccessfully.ui'), ('changeuserpass.ui', 'changeuserpass.ui'), ('changeuserinput.ui', 'changeuserinput.ui'), ('changeruserinput.ui', 'changeruserinput.ui'), ('addrecipientcopy.ui', 'addrecipientcopy.ui'), ('addrecipient.ui', 'addrecipient.ui'), ('addnewuser.ui', 'addnewuser.ui'), ('addmess.ui', 'addmess.ui'), ('addgroup1.ui', 'addgroup1.ui'), ('warning.py', 'warning.py'), ('usersecurity.py', 'usersecurity.py'), ('updatesuccess.py', 'updatesuccess.py'), ('updatepass.py', 'updatepass.py'), ('textblastinbox.py', 'textblastinbox.py'), ('textblast.py', 'textblast.py'), ('successadd.py', 'successadd.py'), ('sms1.py', 'sms1.py'), ('sms.py', 'sms.py'), ('setup.py', 'setup.py'), ('sentsuccess.py', 'sentsuccess.py'), ('sendsms1.py', 'sendsms1.py'), ('sendsms.py', 'sendsms.py'), ('selectrecip.py', 'selectrecip.py'), ('selecterror.py', 'selecterror.py'), ('replyback.py', 'replyback.py'), ('recipient1.py', 'recipient1.py'), ('reallydelete.py', 'reallydelete.py'), ('portsave.py', 'portsave.py'), ('messageslist1.py', 'messageslist1.py'), ('groupslist1.py', 'groupslist1.py'), ('editrecipient1.py', 'editrecipient1.py'), ('editrecipcopy.py', 'editrecipcopy.py'), ('editmess.py', 'editmess.py'), ('editgroupreal.py', 'editgroupreal.py'), ('editgroup.py', 'editgroup.py'), ('deleteuser.py', 'deleteuser.py'), ('deletesuccessfull.py', 'deletesuccessfull.py'), ('deletesuccess.py', 'deletesuccess.py'), ('changeuserpass.py', 'changeuserpass.py'), ('changeuserinput.py', 'changeuserinput.py'), ('addrecipient1.py', 'addrecipient1.py'), ('addrecipcopy.py', 'addrecipcopy.py'), ('addnewuser.py', 'addnewuser.py'), ('addmess.py', 'addmess.py'), ('addgroup1.py', 'addgroup1.py'), ('transaction.png', '.'), ('setuptable.png', '.'), ('settings.png', '.'), ('remove.png', '.'), ('people.png', '.'), ('parcel.png', '.'), ('padlock.png', '.'), ('master.png', '.'), ('info.png', '.'), ('inbox.png', '.'), ('email.png', '.'), ('comment.png', '.'), ('locksmith.gif', '.'), ('user.db', '.'), ('selecteduser.db', '.'), ('realcipient.db', '.'), ('ports.db', '.'), ('messagelist.db', '.'), ('inbox.db', '.'), ('grouplist.db', '.')],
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
    name='project',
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
