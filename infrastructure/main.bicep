@description('Azure region for all resources')
param location string = 'northeurope'

@description('Storage account name')
param storageAccountName string = 'ragragstorage'

@description('Azure AI Search service name')
param searchServiceName string = 'ragragsearch'

module storage './storage.bicep' = {
  name: 'storageModule'
  params: {
    location: location
    storageAccountName: storageAccountName
  }
}

module search './search.bicep' = {
  name: 'searchModule'
  params: {
    location: location
    searchServiceName: searchServiceName
  }
}
