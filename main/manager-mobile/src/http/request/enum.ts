export enum ResultEnum {
 Success = 0, // Berhasil
 Error = 400, // Kesalahan
 Unauthorized = 401, // 
 Forbidden = 403, // (forbidden)
 NotFound = 404, // (notFound)
 MethodNotAllowed = 405, // (methodNotAllowed)
 RequestTimeout = 408, // Permintaan habis waktu(requestTimeout)
 InternalServerError = 500, // ServerKesalahan(internalServerError)
 NotImplemented = 501, // (notImplemented)
 BadGateway = 502, // Kesalahan(badGateway)
 ServiceUnavailable = 503, // (serviceUnavailable)
 GatewayTimeout = 504, // Habis waktu(gatewayTimeout)
 HttpVersionNotSupported = 505, // HTTPtidak didukung(httpVersionNotSupported)
 MixedContent = 600, // Kesalahan(HTTPSPermintaanHTTP)
}
export enum ContentTypeEnum {
  JSON = 'application/json;charset=UTF-8',
  FORM_URLENCODED = 'application/x-www-form-urlencoded;charset=UTF-8',
  FORM_DATA = 'multipart/form-data;charset=UTF-8',
}
/**
 * Status, Kesalahan
 * @param {number|string} status Status
 * @returns {string} Kesalahan
 */
export function ShowMessage(status: number | string): string {
  let message: string
  switch (status) {
    case 400:
 message = 'PermintaanKesalahan(400)'
      break
    case 401:
 message = ', Silakan Masuk(401)'
      break
    case 403:
 message = '(403)'
      break
    case 404:
 message = 'Permintaan(404)'
      break
    case 408:
 message = 'Permintaan habis waktu(408)'
      break
    case 500:
 message = 'ServerKesalahan(500)'
      break
    case 501:
 message = '(501)'
      break
    case 502:
 message = 'Kesalahan(502)'
      break
    case 503:
 message = '(503)'
      break
    case 504:
 message = 'Habis waktu(504)'
      break
    case 505:
 message = 'HTTP(505)'
      break
    case 600:
 message = 'Kesalahan(600)'
      break
    default:
 message = `Koneksi(${status})!`
  }
 return `${message}, Silakan !`
}
