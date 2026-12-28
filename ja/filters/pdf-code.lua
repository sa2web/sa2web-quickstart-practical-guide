-- Give long API names and JSON examples break points in narrow table cells.
function Table(tbl)
  return tbl:walk({
    Code = function(code)
      if #code.text < 10 then return end
      local out = pandoc.List()
      local chunk = ""
      for _, cp in utf8.codes(code.text) do
        local char = utf8.char(cp)
        chunk = chunk .. char
        if #chunk >= 6 or char:match("[%p%s]") then
          out:insert(pandoc.Code(chunk))
          out:insert(pandoc.RawInline("latex", "\\allowbreak{}"))
          chunk = ""
        end
      end
      if chunk ~= "" then out:insert(pandoc.Code(chunk)) end
      return out
    end
  })
end

-- Use math glyphs for navigation arrows missing from Noto Sans.
local arrows = {["→"]="rightarrow", ["↑"]="uparrow", ["↓"]="downarrow",
                ["←"]="leftarrow", ["◆"]="diamond", ["●"]="bullet"}
function Str(el)
  local result = pandoc.List()
  local plain = ""
  for _, cp in utf8.codes(el.text) do
    local ch = utf8.char(cp)
    if arrows[ch] then
      if plain ~= "" then result:insert(pandoc.Str(plain)) end
      result:insert(pandoc.Math("InlineMath", "\\" .. arrows[ch]))
      plain = ""
    else
      plain = plain .. ch
    end
  end
  if #result == 0 then return nil end
  if plain ~= "" then result:insert(pandoc.Str(plain)) end
  return result
end
