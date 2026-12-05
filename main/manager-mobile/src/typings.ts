// 

export enum TestEnum {
  A = '1',
  B = '2',
}

// uni.uploadFileBerkasUnggahParameter
export interface IUniUploadFileOptions {
  file?: File
  files?: UniApp.UploadFileOptionFiles[]
  filePath?: string
  name?: string
  formData?: any
}
