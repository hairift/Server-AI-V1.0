import { describe, it, expect } from 'vitest'
import { readFileSync } from 'node:fs'
import { resolve } from 'node:path'
import { parseLegacyDate } from '@/utils/deviceTime.mjs'

const LEGACY_TEXT = '2026-07-10 21:21:42'

describe('ChatHistoryDialog Waktu', () => {
  const source = readFileSync(resolve(process.cwd(), 'src/components/ChatHistoryDialog.vue'), 'utf8')

 it('DaftarPesan timestampOf', () => {
    expect(source).toContain('this.formatTime(this.timestampOf(session))')
    expect(source).toContain('parseTimestamp(record.createdAtTimestamp)')
  })

 it('Pesan, ', () => {
    expect(source).toContain('this.timestampOf(this.messages[0])')
    expect(source).not.toContain('this.messages[this.messages.length - 1]')
  })

 it('Waktu, ', () => {
    expect(source).toContain('parseLegacyDate(record.createdAt)')

 // Urai, 
    expect(parseLegacyDate(LEGACY_TEXT)).toBe(new Date(LEGACY_TEXT).getTime())
  })
})
