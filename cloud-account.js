(() => {
  'use strict';
  const get = id => document.getElementById(id);
  const dialog = get('account-dialog');
  const form = get('account-form');
  const config = window.bearFirebaseConfig;
  const enabled = Boolean(config?.apiKey && config?.projectId && config?.authDomain && config?.appId);
  const sessionKey = 'bb.cloud.uid';
  const buttons = document.querySelectorAll('[data-account]');
  let services, uid = '', owner = false, label = '', raw = '', revision = 0;
  let dirty = false, syncing = false, conflict = false, registering = false;
  let message = 'Sign in to save your game across devices.';
  function status(value, attention = false) {
    message = value;
    get('account-status').textContent = value;
    for (const button of buttons) button.textContent = attention ? 'Cloud save needs attention' : label || 'Cloud account';
  }
  function render() {
    form.hidden = get('account-mode').hidden = get('account-owner').hidden = Boolean(uid);
    get('account-exit').hidden = !uid;
    get('account-retry').hidden = !uid || !dirty || conflict;
    get('account-conflict').hidden = !conflict;
    get('account-status').textContent = message;
  }
  async function connect() {
    if (!services) {
      services = (async () => {
        const cdn = 'https://www.gstatic.com/firebasejs/11.10.0/';
        const [app, authSdk, dbSdk] = await Promise.all([
          import(cdn + 'firebase-app.js'), import(cdn + 'firebase-auth.js'), import(cdn + 'firebase-firestore.js')
        ]);
        const instance = app.initializeApp(config);
        const auth = authSdk.initializeAuth(instance, {
          persistence: authSdk.browserSessionPersistence,
          popupRedirectResolver: authSdk.browserPopupRedirectResolver
        });
        await auth.authStateReady();
        return {auth, authSdk, dbSdk, db: dbSdk.getFirestore(instance)};
      })().catch(error => { services = null; throw error; });
    }
    return services;
  }
  const draftKey = () => 'bb.cloud.draft.' + uid;
  function remember() {
    sessionStorage.setItem(draftKey(), JSON.stringify({revision, raw}));
  }
  async function sync() {
    if (!uid || !dirty || syncing || conflict) return;
    syncing = true;
    try {
      const {db, dbSdk, auth} = await connect();
      const ref = dbSdk.doc(db, 'bearSaves', uid);
      while (dirty) {
        if (auth.currentUser?.uid !== uid) throw Error('Session expired.');
        const payload = raw;
        revision = await dbSdk.runTransaction(db, async tx => {
          const snap = await tx.get(ref);
          const current = snap.exists() ? snap.data() : {revision:0, payload:''};
          if (current.payload === payload) return current.revision;
          if (current.revision !== revision) {
            conflict = true;
            throw Error('Another device saved a newer game.');
          }
          const next = revision + 1;
          tx.set(ref, {revision:next, payload});
          return next;
        });
        dirty = payload !== raw;
        if (dirty) remember();
        else sessionStorage.removeItem(draftKey());
      }
      status('Your progress is saved to the cloud.');
    } catch {
      status(conflict ? 'Another device saved a newer game. Your changes are still in this tab.' :
        'Cloud save paused. Keep this tab open and retry when connected.', true);
    } finally {
      syncing = false;
      render();
    }
  }
  async function restore(expected) {
    const {db, dbSdk, auth} = await connect();
    const user = auth.currentUser;
    if (!user || expected !== user.uid) throw Error('Please sign in again.');
    const snap = await dbSdk.getDocFromServer(dbSdk.doc(db, 'bearSaves', expected));
    const cloud = snap.exists() ? snap.data() : {payload:'', revision:0};
    if (cloud.payload) JSON.parse(cloud.payload);
    const draft = JSON.parse(sessionStorage.getItem('bb.cloud.draft.' + expected) || 'null');
    const token = await user.getIdTokenResult();
    if (token.signInProvider === 'google.com') {
      try { owner = (await dbSdk.getDocFromServer(dbSdk.doc(db, 'bearSettings', 'developer'))).exists(); }
      catch (error) { if (error.code !== 'permission-denied') throw error; }
    }
    uid = expected;
    label = owner ? 'Developer account' : user.email?.endsWith('@players.invalid') ? user.email.split('@')[0] : 'Cloud account';
    revision = cloud.revision;
    raw = cloud.payload;
    if (draft && draft.raw !== raw) {
      conflict = draft.revision !== revision;
      dirty = true;
      raw = draft.raw;
      revision = draft.revision;
    } else sessionStorage.removeItem(draftKey());
    status(conflict ? 'Another device saved a newer game. Your changes are still in this tab.' : 'Signed in. Your game saves here automatically.', conflict);
    render();
    if (dirty && !conflict) void sync();
  }
  async function start() {
    if (!enabled) return;
    for (const button of buttons) {
      button.hidden = false;
      button.onclick = () => {
        render(); dialog.showModal();
        void connect().catch(() => status('Could not connect. Check your connection and try again.'));
      };
    }
    const expected = sessionStorage.getItem(sessionKey);
    if (!expected) return;
    try { await restore(expected); }
    catch {
      uid = ''; owner = false;
      sessionStorage.removeItem(sessionKey);
      status('Could not open your cloud save. You are playing locally. Sign in again to retry.', true);
    }
  }
  async function authenticate(action) {
    if (dialog.dataset.busy) return;
    dialog.dataset.busy = 'true';
    try {
      const {auth, authSdk} = await connect();
      let result;
      if (action === 'google') {
        result = await authSdk.signInWithPopup(auth, new authSdk.GoogleAuthProvider());
        const {db, dbSdk} = await connect();
        let allowed = false;
        try { allowed = (await dbSdk.getDocFromServer(dbSdk.doc(db,'bearSettings','developer'))).exists(); }
        finally { if (!allowed) await authSdk.signOut(auth); }
        if (!allowed) throw Error('Developer sign-in unavailable.');
      } else {
        const name = form.elements.username.value.trim().toLowerCase();
        if (!/^[a-z0-9_]{3,20}$/.test(name)) return;
        const address = name + '@players.invalid';
        const password = form.elements.password.value;
        result = registering ? await authSdk.createUserWithEmailAndPassword(auth,address,password) :
          await authSdk.signInWithEmailAndPassword(auth,address,password);
      }
      sessionStorage.setItem(sessionKey,result.user.uid);
      form.reset();
      location.reload();
    } catch (error) {
      const errors = {'auth/email-already-in-use':'That username is taken.', 'auth/weak-password':'Choose a stronger password.', 'auth/too-many-requests':'Too many attempts. Try again later.'};
      status(errors[error.code] || (action === 'google' ? 'Could not verify the developer account.' : 'Could not sign in. Check your username, password and connection.'));
    } finally { delete dialog.dataset.busy; }
  }
  form.onsubmit = event => { event.preventDefault(); void authenticate('player'); };
  get('account-mode').onclick = () => {
    registering = !registering;
    get('account-submit').textContent = registering ? 'Create account' : 'Sign in';
    get('account-mode').textContent = registering ? 'Use an existing account' : 'Create an account';
    form.elements.password.autocomplete = registering ? 'new-password' : 'current-password';
    form.elements.password.minLength = registering ? 8 : 1;
    status(registering ? 'Choose a username (3–20 letters, digits or underscores) and a password of at least 8 characters. Save your password somewhere safe.' : 'Sign in to your game.');
  };
  get('account-owner').onclick = () => void authenticate('google');
  get('account-close').onclick = () => dialog.close();
  get('account-retry').onclick = () => void sync();
  get('account-conflict').onclick = () => {
    if (!confirm('Discard this tab’s unsynced changes and load the newer cloud save?')) return;
    sessionStorage.removeItem(draftKey()); dirty = false; location.reload();
  };
  get('account-exit').onclick = async () => {
    if (dirty || syncing) { status('Finish syncing or resolve your conflicting save before signing out.',true); return; }
    try {
      const {auth, authSdk} = await connect();
      await authSdk.signOut(auth);
      sessionStorage.removeItem(sessionKey); location.reload();
    } catch { status('Could not sign out. Try again.'); }
  };
  for (const kind of ['keydown','keyup','keypress','mousedown','mouseup','touchstart','touchend']) dialog.addEventListener(kind,e => e.stopPropagation());
  window.addEventListener('online', () => void sync());
  window.addEventListener('beforeunload', event => { if (dirty) { event.preventDefault(); event.returnValue = ''; } });
  window.bearAccount = Object.freeze({
    get isOwner() { return Boolean(uid && owner); },
    get scope() { return uid ? 'account.' + uid + '.' : ''; },
    get playerName() { return uid ? (owner ? 'Developer' : label) : ''; },
    readSave(key) { return uid ? raw : localStorage.getItem(key); },
    writeSave(key, value) {
      if (!uid) { localStorage.setItem(key,value); return; }
      if (value === raw) return;
      sessionStorage.setItem(draftKey(),JSON.stringify({revision, raw:value}));
      raw = value; dirty = true; void sync();
    },
    ready: start()
  });
})();
