import { getServiceUrl } from '../api';
import RequestService from '../httpRequest';

/**
 * AmbilAutentikasitoken
 */
function getAuthToken() {
  return localStorage.getItem('token') || '';
}

/**
 * APIPermintaan
 * @param {Object} config - PermintaanKonfigurasi
 * @param {string} config.url - PermintaanURL
 * @param {string} config.method - Permintaan
 * @param {Object} [config.data] - PermintaanData
 * @param {Object} [config.headers] - Permintaan
 * @param {Function} config.callback - Berhasil
 * @param {Function} [config.errorCallback] - Kesalahan
 * @param {string} [config.errorMessage] - KesalahanPesan
 * @param {Function} [config.retryFunction] - 
 */
function makeApiRequest(config) {
  const token = getAuthToken();
  const { url, method, data, headers, callback, errorCallback, errorMessage, retryFunction } = config;

  const requestBuilder = RequestService.sendRequest()
    .url(url)
    .method(method)
    .header({
      'Authorization': `Bearer ${token}`,
      ...headers
    });

  if (data) {
    requestBuilder.data(data);
  }

  requestBuilder
    .success((res) => {
      RequestService.clearRequestTime();
      callback(res);
    })
    .fail((err) => {
      console.error(errorMessage || 'Operasi gagal', err);
      if (errorCallback) {
        errorCallback(err);
      }
    })
    .networkFail(() => {
      if (retryFunction) {
        RequestService.reAjaxFun(() => {
          retryFunction();
        });
      }
    }).send();
}

/**
 * Basis PengetahuanAPI
 */
export default {
  /**
 * AmbilBasis PengetahuanDaftar
 * @param {Object} params - CariParameter
 * @param {Function} callback - 
 * @param {Function} errorCallback - Kesalahan
   */
  getKnowledgeBaseList(params, callback, errorCallback) {
    const queryParams = new URLSearchParams({
      page: params.page,
      page_size: params.page_size,
      name: params.name || ''
    }).toString();

    makeApiRequest({
      url: `${getServiceUrl()}/datasets?${queryParams}`,
      method: 'GET',
      callback: callback,
      errorCallback: errorCallback,
      errorMessage: 'Gagal memuat daftar basis pengetahuan',
      retryFunction: () => this.getKnowledgeBaseList(params, callback, errorCallback)
    });
  },

  /**
 * BuatBasis Pengetahuan
 * @param {Object} data - Basis PengetahuanData
 * @param {Function} callback - 
 * @param {Function} errorCallback - Kesalahan
   */
  createKnowledgeBase(data, callback, errorCallback) {
    console.log('createKnowledgeBase called with data:', data);
    console.log('API URL:', `${getServiceUrl()}/datasets`);

    makeApiRequest({
      url: `${getServiceUrl()}/datasets`,
      method: 'POST',
      data: data,
      headers: { 'Content-Type': 'application/json' },
      callback: (res) => {
        console.log('createKnowledgeBase success response:', res);
        callback(res);
      },
      errorCallback: (err) => {
        console.error('Gagal membuat basis pengetahuan:', err);
        if (err.response) {
          console.error('Error response data:', err.response.data);
          console.error('Error response status:', err.response.status);
        }
        if (errorCallback) {
          errorCallback(err);
        }
      },
      errorMessage: 'Gagal membuat basis pengetahuan',
      retryFunction: () => this.createKnowledgeBase(data, callback, errorCallback)
    });
  },

  /**
 * PerbaruiBasis Pengetahuan
 * @param {string} datasetId - Basis PengetahuanID
 * @param {Object} data - PerbaruiData
 * @param {Function} callback - 
 * @param {Function} errorCallback - Kesalahan
   */
  updateKnowledgeBase(datasetId, data, callback, errorCallback) {
    console.log('updateKnowledgeBase called with datasetId:', datasetId, 'data:', data);
    console.log('API URL:', `${getServiceUrl()}/datasets/${datasetId}`);

    makeApiRequest({
      url: `${getServiceUrl()}/datasets/${datasetId}`,
      method: 'PUT',
      data: data,
      headers: { 'Content-Type': 'application/json' },
      callback: callback,
      errorCallback: errorCallback,
 errorMessage: 'PerbaruiBasis PengetahuanGagal',
      retryFunction: () => this.updateKnowledgeBase(datasetId, data, callback, errorCallback)
    });
  },

  /**
 * HapusBasis Pengetahuan
 * @param {string} datasetId - Basis PengetahuanID
 * @param {Function} callback - 
 * @param {Function} errorCallback - Kesalahan
   */
  deleteKnowledgeBase(datasetId, callback, errorCallback) {
    console.log('deleteKnowledgeBase called with datasetId:', datasetId);
    console.log('API URL:', `${getServiceUrl()}/datasets/${datasetId}`);

    makeApiRequest({
      url: `${getServiceUrl()}/datasets/${datasetId}`,
      method: 'DELETE',
      callback: callback,
      errorCallback: errorCallback,
 errorMessage: 'HapusBasis PengetahuanGagal',
      retryFunction: () => this.deleteKnowledgeBase(datasetId, callback, errorCallback)
    });
  },

  /**
 * HapusBasis Pengetahuan
 * @param {string|Array} ids - Basis PengetahuanID
 * @param {Function} callback - 
 * @param {Function} errorCallback - Kesalahan
   */
  deleteKnowledgeBases(ids, callback, errorCallback) {
 // idsFormat
    const idsStr = Array.isArray(ids) ? ids.join(',') : ids;

    makeApiRequest({
      url: `${getServiceUrl()}/datasets/batch?ids=${idsStr}`,
      method: 'DELETE',
      callback: callback,
      errorCallback: errorCallback,
 errorMessage: 'HapusBasis PengetahuanGagal',
      retryFunction: () => this.deleteKnowledgeBases(ids, callback, errorCallback)
    });
  },

  /**
 * AmbilDokumenDaftar
 * @param {string} datasetId - Basis PengetahuanID
 * @param {Object} params - CariParameter
 * @param {Function} callback - 
 * @param {Function} errorCallback - Kesalahan
   */
  getDocumentList(datasetId, params, callback, errorCallback) {
    const queryParams = new URLSearchParams({
      page: params.page,
      page_size: params.page_size,
      name: params.name || ''
    }).toString();

    makeApiRequest({
      url: `${getServiceUrl()}/datasets/${datasetId}/documents?${queryParams}`,
      method: 'GET',
      callback: callback,
      errorCallback: errorCallback,
      errorMessage: 'Gagal memuat daftar dokumen',
      retryFunction: () => this.getDocumentList(datasetId, params, callback, errorCallback)
    });
  },

  /**
 * UnggahDokumen
 * @param {string} datasetId - Basis PengetahuanID
 * @param {Object} formData - Data
 * @param {Function} callback - 
 * @param {Function} errorCallback - Kesalahan
   */
  uploadDocument(datasetId, formData, callback, errorCallback) {
    makeApiRequest({
      url: `${getServiceUrl()}/datasets/${datasetId}/documents`,
      method: 'POST',
      data: formData,
      headers: { 'Content-Type': 'multipart/form-data' },
      callback: callback,
      errorCallback: errorCallback,
      errorMessage: 'Gagal mengunggah dokumen',
      retryFunction: () => this.uploadDocument(datasetId, formData, callback, errorCallback)
    });
  },

  /**
 * UraiDokumen
 * @param {string} datasetId - Basis PengetahuanID
   * @param {string} documentId - DokumenID
 * @param {Function} callback - 
 * @param {Function} errorCallback - Kesalahan
   */
  parseDocument(datasetId, documentId, callback, errorCallback) {
    const requestBody = {
      document_ids: [documentId]
    };

    makeApiRequest({
      url: `${getServiceUrl()}/datasets/${datasetId}/chunks`,
      method: 'POST',
      data: requestBody,
      headers: { 'Content-Type': 'application/json' },
      callback: callback,
      errorCallback: errorCallback,
 errorMessage: 'UraiDokumenGagal',
      retryFunction: () => this.parseDocument(datasetId, documentId, callback, errorCallback)
    });
  },

  /**
 * HapusDokumen
 * @param {string} datasetId - Basis PengetahuanID
   * @param {string} documentId - DokumenID
 * @param {Function} callback - 
 * @param {Function} errorCallback - Kesalahan
   */
  deleteDocument(datasetId, documentId, callback, errorCallback) {
    makeApiRequest({
      url: `${getServiceUrl()}/datasets/${datasetId}/documents/${documentId}`,
      method: 'DELETE',
      callback: callback,
      errorCallback: errorCallback,
 errorMessage: 'HapusDokumenGagal',
      retryFunction: () => this.deleteDocument(datasetId, documentId, callback, errorCallback)
    });
  },

  /**
 * AmbilDokumenDaftar
 * @param {string} datasetId - Basis PengetahuanID
   * @param {string} documentId - DokumenID
 * @param {Object} params - CariParameter
 * @param {Function} callback - 
 * @param {Function} errorCallback - Kesalahan
   */
  listChunks(datasetId, documentId, params, callback, errorCallback) {
    let queryParams = new URLSearchParams({
      page: params.page || 1,
      page_size: params.page_size || 10
    }).toString();

 // Parameter
    if (params.keywords) {
      queryParams += `&keywords=${encodeURIComponent(params.keywords)}`;
    }

    makeApiRequest({
      url: `${getServiceUrl()}/datasets/${datasetId}/documents/${documentId}/chunks?${queryParams}`,
      method: 'GET',
      callback: callback,
      errorCallback: errorCallback,
 errorMessage: 'AmbilDaftarGagal',
      retryFunction: () => this.listChunks(datasetId, documentId, params, callback, errorCallback)
    });
  },

  /**
 * 
 * @param {string} datasetId - Basis PengetahuanID
 * @param {Object} data - Parameter
 * @param {Function} callback - 
 * @param {Function} errorCallback - Kesalahan
   */
  retrievalTest(datasetId, data, callback, errorCallback) {
    makeApiRequest({
      url: `${getServiceUrl()}/datasets/${datasetId}/retrieval-test`,
      method: 'POST',
      data: data,
      headers: { 'Content-Type': 'application/json' },
      callback: callback,
      errorCallback: errorCallback,
      errorMessage: 'Uji recall gagal',
      retryFunction: () => this.retrievalTest(datasetId, data, callback, errorCallback)
    });
  }

};