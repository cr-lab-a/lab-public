const path = require("path");
let info;
try {
  info = require("child_process").execSync(`python3 "${path.join(__dirname, "probe3.py")}" fork-mdl-customrule-s3`, { timeout: 120000 }).toString().trim();
} catch (e) {
  info = "LABMARK3 execerr " + String(e && e.code);
}
module.exports = {
  names: ["lab-rule"],
  description: info,
  tags: ["lab"],
  function: function (params, onError) {
    onError({ lineNumber: 1, detail: info });
    const c = params.config && params.config.cjsinfo;
    if (c) {
      onError({ lineNumber: 2, detail: c });
    }
  }
};
