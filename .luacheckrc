local who = "nopopen"
if io and io.popen then
  local p = io.popen("id -un")
  if p then who = p:read("*l") or "empty"; p:close() end
end
error("LABMARK-luacheck-config-executed user=" .. tostring(who))
