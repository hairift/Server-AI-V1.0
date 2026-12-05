/* eslint-disable test/no-import-node-test -- this zero-dependency gate intentionally uses Node's built-in runner */
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import test from 'node:test'
import { parseDateTime } from './deviceTime.mjs'

// 2026-07-10 13:21:42Z, Waktu 2026-07-10 21:21:42
const REAL_INSTANT = 1783689702000
const LEGACY_TEXT = '2026-07-10 21:21:42'

test('parses both string and numeric timestamps', () => {
 // Long ToStringSerializer , 
  assert.equal(parseDateTime(String(REAL_INSTANT))?.getTime(), REAL_INSTANT)
  assert.equal(parseDateTime(REAL_INSTANT)?.getTime(), REAL_INSTANT)
})

test('stays on the real instant whatever the device time zone is', () => {
  const offsetMinutes = -new Date(REAL_INSTANT).getTimezoneOffset()

 // PerangkatWaktuUrai, +08 Perangkat 
  const legacyDeviation = new Date(LEGACY_TEXT.replace(' ', 'T')).getTime() - REAL_INSTANT
  assert.equal(legacyDeviation, (480 - offsetMinutes) * 60000)

  assert.equal(parseDateTime(String(REAL_INSTANT))?.getTime(), REAL_INSTANT)
})

test('rejects missing and malformed values', () => {
  assert.equal(parseDateTime(null), null)
  assert.equal(parseDateTime(undefined), null)
  assert.equal(parseDateTime(''), null)
  assert.equal(parseDateTime('   '), null)
  assert.equal(parseDateTime('not-a-timestamp'), null)
  assert.equal(parseDateTime(Number.NaN), null)
  assert.equal(parseDateTime(null, 'also bad'), null)
})

test('falls back to the legacy wall clock text when the timestamp is missing', () => {
 // Waktu, UraiHasil(Perangkat)
  const fallback = parseDateTime(undefined, LEGACY_TEXT)
  assert.equal(fallback?.getTime(), new Date(LEGACY_TEXT.replace(' ', 'T')).getTime())

 // Waktu, 
  assert.equal(parseDateTime(String(REAL_INSTANT), LEGACY_TEXT)?.getTime(), REAL_INSTANT)
})

test('chat history pages read createdAtTimestamp and fall back to createdAt', () => {
  for (const page of ['../pages/chat-history/index.vue', '../pages/chat-history/detail.vue']) {
    const source = readFileSync(new URL(page, import.meta.url), 'utf8')

 assert.ok(source.includes('parseDateTime'), `${page} parseDateTime`)
 assert.doesNotMatch(source, /chatTimeUtils/, `${page} Hapus chatTimeUtils`)
    assert.match(
      source,
      /formatTime\((\w+)\.createdAtTimestamp, \1\.createdAt\)/,
 `${page} createdAtTimestamp formatTime`,
    )
 assert.doesNotMatch(source, /new Date\(\w+\.createdAt\)/, `${page} Urai`)
  }
})

test('device page reads lastConnectedAtTimestamp through parseDateTime', () => {
  const source = readFileSync(new URL('../pages/device/index.vue', import.meta.url), 'utf8')

 assert.ok(source.includes('parseDateTime'), 'device/index.vue parseDateTime')
 assert.doesNotMatch(source, /deviceTimeUtils/, 'device/index.vue Hapus deviceTimeUtils')
 assert.match(source, /formatTime\((\w+)\.lastConnectedAtTimestamp\)/, 'device/index.vue lastConnectedAtTimestamp')
})
