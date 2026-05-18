console.log("START");

let port = chrome.runtime.connectNative('com.youtube.controller');

port.onMessage.addListener((msg) => {
  console.log("MSG:", msg);
  
  if (msg.action === 'create_tab') {
    chrome.tabs.create({ url: msg.url, active: false }, (tab) => {
      port.postMessage({ action: 'tab_created', tabId: tab.id, sessionId: msg.sessionId });
    });
  }
  
  if (msg.action === 'close_tab') {
    chrome.tabs.remove(msg.tabId);
  }
});
