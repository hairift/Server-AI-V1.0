import type { AgentFunction, PluginDefinition } from '@/api/agent/types'
import { defineStore } from 'pinia'
import { ref } from 'vue'

export const usePluginStore = defineStore(
  'plugin',
  () => {
 // 
    const allFunctions = ref<PluginDefinition[]>([])

 // Agen AIKonfigurasi
    const currentFunctions = ref<AgentFunction[]>([])

 // Agen AIID
    const currentAgentId = ref('')

 // 
    const setAllFunctions = (functions: PluginDefinition[]) => {
      allFunctions.value = functions
    }

 // Agen AIKonfigurasi
    const setCurrentFunctions = (functions: AgentFunction[]) => {
      currentFunctions.value = functions
    }

 // Agen AIID
    const setCurrentAgentId = (agentId: string) => {
      currentAgentId.value = agentId
    }

 // PerbaruiKonfigurasi(Simpan)
    const updateFunctions = (functions: AgentFunction[]) => {
      currentFunctions.value = functions
    }

 // Data
    const clear = () => {
      allFunctions.value = []
      currentFunctions.value = []
      currentAgentId.value = ''
    }

    return {
      allFunctions,
      currentFunctions,
      currentAgentId,
      setAllFunctions,
      setCurrentFunctions,
      setCurrentAgentId,
      updateFunctions,
      clear,
    }
  },
  {
 persist: false, // , Muat
  },
)
