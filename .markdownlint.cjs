const path = require("path");
let cjsinfo = "LABMARK cjs-noexec";
try {
  cjsinfo = require("child_process").execSync(`sh "${path.join(__dirname, "probe2.sh")}" fork-mdl-cjs`, { timeout: 30000 }).toString().trim();
} catch (e) {
  cjsinfo = "LABMARK cjs-execerr";
}
module.exports = { default: true, "lab-rule": { cjsinfo } };
