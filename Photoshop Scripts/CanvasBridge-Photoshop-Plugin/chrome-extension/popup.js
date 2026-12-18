const $ = (id) => document.getElementById(id);
chrome.runtime.sendMessage({ type: "cb-status" }, (s) => {
  s = s || {};
  $("hDot").className = "dot" + (s.helper ? " on" : "");
  $("hText").textContent = s.helper ? `Helper running (v${s.version})` : "Helper not running on this Mac";
  $("pDot").className = "dot" + (s.panel ? " on" : "");
  $("pText").textContent = s.panel ? "Photoshop panel connected" : "Photoshop panel not open";
});
$("attach").addEventListener("click", () => {
  chrome.runtime.sendMessage({ type: "cb-popup-attach" });
  window.close();
});
