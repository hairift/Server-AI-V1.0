import { getEnvBaseUrl } from './index'
import { toast } from './toast'

/**
 * BerkasUnggah
 * @example
 * const { loading, error, data, progress, run } = useUpload<IUploadResult>(
 *   uploadUrl,
 *   {},
 *   {
 * maxSize: 5, // 5MB
 * sourceType: ['album'], // 
 * onProgress: (p) => console.log(`Unggah: ${p}%`),
 * onSuccess: (res) => console.log('UnggahBerhasil', res),
 * onError: (err) => console.error('UnggahGagal', err),
 *   },
 * )
 */

/**
 * UnggahBerkasURLKonfigurasi
 */
export const uploadFileUrl = {
 /** PenggunaUnggahAlamat( BaseURL) */
  get USER_AVATAR() {
    return `${getEnvBaseUrl()}/user/avatar`
  },
}

/**
 * BerkasUnggah(BerkasPath)
 * @param url UnggahAlamat
 * @param filePath BerkasPath
 * @param formData Data
 * @param options Unggah
 */
export function useFileUpload<T = string>(url: string, filePath: string, formData: Record<string, any> = {}, options: Omit<UploadOptions, 'sourceType' | 'sizeType' | 'count'> = {}) {
  return useUpload<T>(
    url,
    formData,
    {
      ...options,
      sourceType: ['album'],
      sizeType: ['original'],
    },
    filePath,
  )
}

export interface UploadOptions {
 /** , Default1 */
  count?: number
 /** , original-, compressed- */
  sizeType?: Array<'original' | 'compressed'>
 /** , album-, camera- */
  sourceType?: Array<'album' | 'camera'>
 /** Berkas, : MB */
  maxSize?: number //
 /** Unggah */
  onProgress?: (progress: number) => void
 /** UnggahBerhasil */
  onSuccess?: (res: Record<string, any>) => void
 /** UnggahGagal */
  onError?: (err: Error | UniApp.GeneralCallbackResult) => void
 /** Unggah(BerhasilGagal) */
  onComplete?: () => void
}

/**
 * BerkasUnggah
 * @template T UnggahBerhasilDataTipe
 * @param url UnggahAlamat
 * @param formData Data
 * @param options Unggah
 * @returns UnggahStatus
 */
export function useUpload<T = string>(url: string, formData: Record<string, any> = {}, options: UploadOptions = {},
 /** BerkasPath, */
  directFilePath?: string) {
 /** UnggahStatus */
  const loading = ref(false)
 /** UnggahKesalahanStatus */
  const error = ref(false)
 /** UnggahBerhasilResponsData */
  const data = ref<T>()
 /** Unggah(0-100) */
  const progress = ref(0)

 /** Unggah, Default */
  const {
 /** */
    count = 1,
 /** */
    sizeType = ['original', 'compressed'],
 /** */
    sourceType = ['album', 'camera'],
 /** Berkas(MB) */
    maxSize = 10,
 /** */
    onProgress,
 /** Berhasil */
    onSuccess,
 /** Gagal */
    onError,
 /** */
    onComplete,
  } = options

  /**
 * Berkas
 * @param size Berkas()
 * @returns 
   */
  const checkFileSize = (size: number) => {
    const sizeInMB = size / 1024 / 1024
    if (sizeInMB > maxSize) {
 toast.warning(`Berkas${maxSize}MB`)
      return false
    }
    return true
  }
  /**
 * BerkasUnggah
 * : 
 * - chooseMedia
 * - chooseImage
   */
  const run = () => {
    if (directFilePath) {
 // BerkasPath
      loading.value = true
      progress.value = 0
      uploadFile<T>({
        url,
        tempFilePath: directFilePath,
        formData,
        data,
        error,
        loading,
        progress,
        onProgress,
        onSuccess,
        onError,
        onComplete,
      })
      return
    }

    // #ifdef MP-WEIXIN
 // chooseMedia API
    uni.chooseMedia({
      count,
 mediaType: ['image'], // Tipe
      sourceType,
      success: (res) => {
        const file = res.tempFiles[0]
 // Berkas
        if (!checkFileSize(file.size))
          return

 // Unggah
        loading.value = true
        progress.value = 0
        uploadFile<T>({
          url,
          tempFilePath: file.tempFilePath,
          formData,
          data,
          error,
          loading,
          progress,
          onProgress,
          onSuccess,
          onError,
          onComplete,
        })
      },
      fail: (err) => {
 console.error('BerkasGagal:', err)
        error.value = true
        onError?.(err)
      },
    })
    // #endif

    // #ifndef MP-WEIXIN
 // chooseImage API
    uni.chooseImage({
      count,
      sizeType,
      sourceType,
      success: (res) => {
 console.log('Berhasil:', res)

 // Unggah
        loading.value = true
        progress.value = 0
        uploadFile<T>({
          url,
          tempFilePath: res.tempFilePaths[0],
          formData,
          data,
          error,
          loading,
          progress,
          onProgress,
          onSuccess,
          onError,
          onComplete,
        })
      },
      fail: (err) => {
 console.error('Gagal:', err)
        error.value = true
        onError?.(err)
      },
    })
    // #endif
  }

  return { loading, error, data, progress, run }
}

/**
 * BerkasUnggah
 * @template T UnggahBerhasilDataTipe
 */
interface UploadFileOptions<T> {
 /** UnggahAlamat */
  url: string
 /** BerkasPath */
  tempFilePath: string
 /** Data */
  formData: Record<string, any>
 /** UnggahBerhasilResponsData */
  data: Ref<T | undefined>
 /** UnggahKesalahanStatus */
  error: Ref<boolean>
 /** UnggahStatus */
  loading: Ref<boolean>
 /** Unggah(0-100) */
  progress: Ref<number>
 /** Unggah */
  onProgress?: (progress: number) => void
 /** UnggahBerhasil */
  onSuccess?: (res: Record<string, any>) => void
 /** UnggahGagal */
  onError?: (err: Error | UniApp.GeneralCallbackResult) => void
 /** Unggah */
  onComplete?: () => void
}

/**
 * BerkasUnggah
 * @template T UnggahBerhasilDataTipe
 * @param options Unggah
 */
function uploadFile<T>({
  url,
  tempFilePath,
  formData,
  data,
  error,
  loading,
  progress,
  onProgress,
  onSuccess,
  onError,
  onComplete,
}: UploadFileOptions<T>) {
  try {
 // BuatUnggahTugas
    const uploadTask = uni.uploadFile({
      url,
      filePath: tempFilePath,
 name: 'file', // Berkas key
      formData,
      header: {
 // H5Content-Type, ProsesmultipartFormat
        // #ifndef H5
        'Content-Type': 'multipart/form-data',
        // #endif
      },
 // BerkasNama
      success: (uploadFileRes) => {
 console.log('UnggahBerkasBerhasil:', uploadFileRes)
        try {
 // UraiResponsData
          const { data: _data } = JSON.parse(uploadFileRes.data)
 // UnggahBerhasil
          data.value = _data as T
          onSuccess?.(_data)
        }
        catch (err) {
 // ResponsUraiKesalahan
 console.error('UraiUnggahResponsGagal:', err)
          error.value = true
 onError?.(new Error('UnggahResponsUraiGagal'))
        }
      },
      fail: (err) => {
 // UnggahPermintaan gagal
 console.error('UnggahBerkasGagal:', err)
        error.value = true
        onError?.(err)
      },
      complete: () => {
 // BerhasilGagal
        loading.value = false
        onComplete?.()
      },
    })

 // Unggah
    uploadTask.onProgressUpdate((res) => {
      progress.value = res.progress
      onProgress?.(res.progress)
    })
  }
  catch (err) {
 // BuatUnggahTugasGagal
 console.error('BuatUnggahTugasGagal:', err)
    error.value = true
    loading.value = false
 onError?.(new Error('BuatUnggahTugasGagal'))
  }
}
