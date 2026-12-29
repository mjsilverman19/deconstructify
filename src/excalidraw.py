"""Excalidraw, from the code that it sends to every browser. Each line is copied from the file index-9_ZP4zcW.js."""
import json
from pathlib import Path
from hinge import L

FILE = ('Its shipped code, index-9_ZP4zcW.js', 'https://excalidraw.com/')

EXCALIDRAW = dict(
    v=4, title='Excalidraw', url='https://excalidraw.com/',
    what='It turns one number into the same wobbly lines on every screen, and locks shared drawings with a key that the server never gets.',
    easy='Friends draw together, and the server in the middle cannot see the drawing.',
    tech='Seeded stroke noise, fractional order keys, a version and nonce rule for conflicts, and AES-GCM with the key in the URL fragment.',
    model='The drawings are examples.',
    scan=json.loads((Path(__file__).parent / 'excalidraw.json').read_text()),
    parts=[
        L('Draws the same wobble twice', 'Seeded random numbers', 'return this.seed?(2**31-1&(this.seed=Math.imul(48271,this.seed)))/2**31:Math.random()',
          ['this.seed?', 'Math.imul(48271,this.seed)', '/2**31'], [.4, 3, 5.8], 'ex-seed', FILE, 'The numbers come from this exact function.', [
              (0, 'Each shape keeps one number, called a seed.', 'Every element stores an integer seed.'),
              (3, 'The other screen gets the number, not the lines.', 'Only the seed is synced. The generator is a Lehmer stream with multiplier 48271, modulo 2³¹.'),
              (5.8, 'The function turns that number into the same wobbly lines on both.', 'Equal seeds give equal streams, so each client redraws identical jitter.')],
          'Each screen makes its own lines. They never match.'),
        L('Orders shapes with text', 'Fractional indexing', 'const r=Math.round(.5*(i+o));return n[r]', ['(i+o)', '.5*', 'return n[r]'], [.4, 3.2, 6.6], 'ex-layers', FILE, 'The three shapes are examples.', [
              (0, 'Each shape has a label. The labels set what is in front.', 'Each element holds a base-62 string key, and the keys sort in drawing order.'),
              (3.2, 'You move one shape between two others.', 'A move needs a key between two neighbors.'),
              (6.6, 'It gets a label halfway between them. The others keep theirs.', 'The midpoint digit makes a new key, so one move writes one element.')],
          'With plain numbers, one move gives new numbers to other shapes too.'),
        L('Locks each change', 'End-to-end encryption', '{encryptedBuffer:l,iv:c}=await l1(this.roomKey,a)', ['a)', 'this.roomKey', 'encryptedBuffer:l,iv:c'], [.4, 3.4, 6.6], 'ex-lock', FILE, 'The scrambled text is an example.', [
              (0, 'You move a shape. The page writes the change as text.', 'The change is serialized with JSON.stringify and encoded as bytes.'),
              (3.4, 'The page scrambles the text with the room’s key.', 'AES-GCM encrypts it under roomKey with a fresh initialization vector.'),
              (6.6, 'Only the scrambled text goes to the server.', 'The socket sends the ciphertext and the vector. The key is not in the message.')],
          'The server can read every change.'),
        L('Picks one winner', 'Version and nonce rule', 't.version>n.version||t.version===n.version&&t.versionNonce<=n.versionNonce', ['t.version===n.version', 't.versionNonce<=n.versionNonce'], [2.9, 4.8], 'ex-winner', FILE, 'The two numbers are examples.', [
              (0, 'Two people move the same box at the same time.', 'Concurrent edits give two copies of one element.'),
              (2.9, 'Each screen compares the two versions. Here they are equal.', 'The higher version wins. A tie falls through to versionNonce.'),
              (6.6, 'The lower random number wins. Both screens pick the same box.', 'The lower nonce wins, so every client reaches the same result with no server decision.')],
          'Each screen keeps its own box. The drawings stop matching.'),
        L('Saves without loss', 'Merge in a transaction', 'p=Dc(Io(await t9(m,i),null)),b=Dc(wI(t,p,n)),U=await LP(b,i);return f.update(c,U)', ['await t9(m,i)', 'wI(t,p,n)', 'await LP(b,i)', 'f.update(c,U)'], [3.6, 5.3, 6.6, 7.6], 'ex-save', FILE, 'The shapes are examples.', [
              (0, 'The server holds a locked copy. Your computer gets it and opens it.', 'A Firestore transaction reads the stored scene, and the client decrypts it.'),
              (5.2, 'It adds your shape to the shapes that are already there.', 'It reconciles the stored elements with the local ones.'),
              (7.2, 'It locks the copy again and sends it back.', 'It encrypts the merged scene and writes it in the same transaction.')],
          'Your save replaces the copy. Shapes from other people are lost.'),
        L('Hides the key in the link', 'Key in the URL fragment', '#room=${e.roomId},${e.roomKey}', ['#room=', '${e.roomId}', '${e.roomKey}'], [.4, 3.3, 6.4], 'ex-link', FILE, 'The link is an example.', [
              (0, 'The link holds a room name and a key.', 'The fragment carries roomId and a 22-character key.'),
              (3.3, 'Your browser sends only the part before the # sign.', 'A browser does not put the fragment in the HTTP request.'),
              (6.4, 'The page reads the key on your computer.', 'The script reads location.hash and imports the key in the browser.')],
          'The web server gets the key with every visit.'),
    ],
    end=dict(trick='The server can help without knowing', easy='The people have the key and the server has only locked text. So it can pass drawings around that it cannot read.',
             how='Both screens follow the same small rules, so they agree without asking the server. It only stores and forwards locked text.',
             tech='Deterministic rendering and a deterministic conflict rule let clients converge alone. The server relays and stores ciphertext.',
             also='A sealed letter', why='The post office reads the address, moves the letter and never sees the words.'))
