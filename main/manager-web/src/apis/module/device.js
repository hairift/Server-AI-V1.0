import { getServiceUrl } from '../api';
import RequestService from '../httpRequest';

export default {
 // Perangkat
    getAgentBindDevices(agentId, callback, failCallback) {
        RequestService.sendRequest()
            .url(`${getServiceUrl()}/device/bind/${agentId}`)
            .method('GET')
            .success((res) => {
                RequestService.clearRequestTime();
                callback(res);
            })
            .fail((err) => {
                RequestService.clearRequestTime();
                if (failCallback) {
                    failCallback(err);
                }
            })
            .networkFail((err) => {
                console.error('Gagal memuat daftar perangkat:', err);
                RequestService.reAjaxFun(() => {
                    this.getAgentBindDevices(agentId, callback, failCallback);
                });
            }).send();
    },
 // Perangkat
    unbindDevice(device_id, callback, failCallback) {
        RequestService.sendRequest()
            .url(`${getServiceUrl()}/device/unbind`)
            .method('POST')
            .data({ deviceId: device_id })
            .success((res) => {
                RequestService.clearRequestTime();
                callback(res);
            })
            .fail((err) => {
                RequestService.clearRequestTime();
                if (failCallback) {
                    failCallback(err);
                }
            })
            .networkFail((err) => {
                console.error('Gagal melepas tautan perangkat:', err);
                RequestService.reAjaxFun(() => {
                    this.unbindDevice(device_id, callback, failCallback);
                });
            }).send();
    },
 // Perangkat
    bindDevice(agentId, deviceCode, callback, failCallback) {
        RequestService.sendRequest()
            .url(`${getServiceUrl()}/device/bind/${agentId}/${deviceCode}`)
            .method('POST')
            .success((res) => {
                RequestService.clearRequestTime();
                callback(res);
            })
            .fail((err) => {
                RequestService.clearRequestTime();
                if (failCallback) {
                    failCallback(err);
                }
            })
            .networkFail((err) => {
                console.error('Gagal menautkan perangkat:', err);
                RequestService.reAjaxFun(() => {
                    this.bindDevice(agentId, deviceCode, callback, failCallback);
                });
            }).send();
    },
    updateDeviceInfo(id, payload, callback, failCallback) {
        RequestService.sendRequest()
            .url(`${getServiceUrl()}/device/update/${id}`)
            .method('PUT')
            .data(payload)
            .success((res) => {
                RequestService.clearRequestTime()
                callback(res)
            })
            .fail((err) => {
                RequestService.clearRequestTime();
                if (failCallback) {
                    failCallback(err);
                }
            })
            .networkFail((err) => {
 console.error('PerbaruiOTAStatusGagal:', err)
 this.$message.error(err.msg || 'PerbaruiOTAStatusGagal')
                RequestService.reAjaxFun(() => {
                    this.updateDeviceInfo(id, payload, callback, failCallback)
                })
            }).send()
    },
 // Perangkat
    manualAddDevice(params, callback, failCallback) {
        RequestService.sendRequest()
            .url(`${getServiceUrl()}/device/manual-add`)
            .method('POST')
            .data(params)
            .success((res) => {
                RequestService.clearRequestTime();
                callback(res);
            })
            .fail((err) => {
                RequestService.clearRequestTime();
                if (failCallback) {
                    failCallback(err);
                }
            })
            .networkFail((err) => {
 console.error('PerangkatGagal:', err);
                RequestService.reAjaxFun(() => {
                    this.manualAddDevice(params, callback, failCallback);
                });
            }).send();
    },
 // AmbilPerangkatStatus
    getDeviceStatus(agentId, callback, failCallback) {
        RequestService.sendRequest()
            .url(`${getServiceUrl()}/device/bind/${agentId}`)
            .method('POST')
 .data({}) // KirimPermintaan
            .success((res) => {
                RequestService.clearRequestTime();
                callback(res);
            })
            .fail((err) => {
                RequestService.clearRequestTime();
                if (failCallback) {
                    failCallback(err);
                }
            })
            .networkFail((err) => {
 console.error('AmbilPerangkatStatusGagal:', err);
                RequestService.reAjaxFun(() => {
                    this.getDeviceStatus(agentId, callback, failCallback);
                });
            }).send();
    },
}
