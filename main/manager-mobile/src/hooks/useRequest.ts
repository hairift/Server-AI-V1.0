import type { Ref } from 'vue'

interface IUseRequestOptions<T> {
 /** */
  immediate?: boolean
 /** InisialisasiData */
  initialData?: T
}

interface IUseRequestReturn<T> {
  loading: Ref<boolean>
  error: Ref<boolean | Error>
  data: Ref<T | undefined>
  run: () => Promise<T | undefined>
}

/**
 * useRequestPermintaan, ProsesPermintaanRespons. 
 * @param func Permintaan, ResponsDataPromise. 
 * @param options Permintaan {immediate, initialData}. 
 * @param options.immediate Permintaan, Defaultfalse. 
 * @param options.initialData InisialisasiData, Defaultundefined. 
 * @returns {loading, error, data, run}, PermintaanMuatStatus, Kesalahan, ResponsDataPermintaan. 
 */
export default function useRequest<T>(
  func: () => Promise<IResData<T>>,
  options: IUseRequestOptions<T> = { immediate: false },
): IUseRequestReturn<T> {
  const loading = ref(false)
  const error = ref(false)
  const data = ref<T | undefined>(options.initialData) as Ref<T | undefined>
  const run = async () => {
    loading.value = true
    return func()
      .then((res) => {
        data.value = res.data
        error.value = false
        return data.value
      })
      .catch((err) => {
        error.value = err
        throw err
      })
      .finally(() => {
        loading.value = false
      })
  }

  options.immediate && run()
  return { loading, error, data, run }
}
