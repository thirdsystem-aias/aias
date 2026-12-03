-- plain_author_meta.lua: keep LaTeX out of the PDF Author field.
--
-- Paper sources put the whole author block (name, \\ line breaks, \textit
-- affiliations, \\[0.4em], Correspondence, ORCID \href) in the YAML author:
-- field. Pandoc fills hyperref pdfauthor from a plain-text copy of author:
-- (author-meta), which drops the raw LaTeX commands but keeps the escaped
-- backslashes and "[0.4em]", so the PDF Author read
--   "Pablo Ulpiano González Castro \ \ \ \[0.4em] Correspondence: · \ ORCID:".
-- This filter sets author-meta to the text before the first LaTeX piece
-- (the plain name). author: itself is not touched, and an author-meta: set
-- in the YAML wins.

local function plain_name(inlines)
  local keep = pandoc.List()
  for _, el in ipairs(inlines) do
    if el.t == "RawInline" or el.t == "LineBreak" then break end
    if el.t == "Str" and el.text:sub(1, 1) == "\\" then break end
    keep:insert(el)
  end
  local s = pandoc.utils.stringify(keep)
  return (s:gsub("^%s+", ""):gsub("%s+$", ""))
end

local function as_inlines(v)
  if type(v) == "string" then return pandoc.Inlines(v) end
  if v.t == "MetaBlocks" or pandoc.utils.type(v) == "Blocks" then
    return pandoc.utils.blocks_to_inlines(v)
  end
  return v
end

function Meta(meta)
  if meta["author-meta"] ~= nil or meta.author == nil then return nil end
  local authors = meta.author
  local names = {}
  if pandoc.utils.type(authors) == "List" then
    for _, a in ipairs(authors) do
      local n = plain_name(as_inlines(a))
      if n ~= "" then table.insert(names, n) end
    end
  else
    local n = plain_name(as_inlines(authors))
    if n ~= "" then table.insert(names, n) end
  end
  if #names > 0 then
    meta["author-meta"] = table.concat(names, "; ")
    return meta
  end
  return nil
end
