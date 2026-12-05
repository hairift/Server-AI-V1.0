import type { Device, FirmwareType } from './types'
import { http } from '@/http/request/alova'

/**
 * AmbilPerangkatTipeDaftar
 */
export function getFirmwareTypes() {
  return http.Get<FirmwareType[]>('/admin/dict/data/type/FIRMWARE_TYPE')
}

/**
 * AmbilPerangkatDaftar
 * @param agentId Agen AIID
 */
export function getBindDevices(agentId: string) {
  return http.Get<Device[]>(`/device/bind/${agentId}`, {
    meta: {
      ignoreAuth: false,
      toast: false,
    },
    cacheFor: {
      expire: 0,
    },
  })
}

/**
 * Perangkat
 * @param agentId Agen AIID
 * @param code Captcha
 */
export function bindDevice(agentId: string, code: string) {
  return http.Post(`/device/bind/${agentId}/${code}`, null)
}

/**
 * Perangkat
 * @param agentId Agen AIID
 * @param board PerangkatTipe
 * @param appVersion 
 * @param macAddress MACAlamat
 */
export function bindDeviceManual(data: {
  agentId: string
  board: string
  appVersion: string
  macAddress: string
}) {
  return http.Post('/device/manual-add', data)
}

/**
 * PerangkatOTA
 * @param deviceId PerangkatID (MACAlamat)
 * @param autoUpdate 0|1
 */
export function updateDeviceAutoUpdate(deviceId: string, autoUpdate: number) {
  return http.Put(`/device/update/${deviceId}`, {
    autoUpdate,
  })
}

/**
 * Perangkat
 * @param deviceId PerangkatID (MACAlamat)
 */
export function unbindDevice(deviceId: string) {
  return http.Post('/device/unbind', {
    deviceId,
  })
}
