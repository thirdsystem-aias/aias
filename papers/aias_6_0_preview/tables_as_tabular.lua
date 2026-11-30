-- Copied unchanged from papers/v0_42/tables_as_tabular.lua (branch t4-paper) for the v1.12 Coverage Paper A build
-- (scripts/build_paper_v1_12.py); the v1.12 tables have at most 21 rows.
-- tables_as_tabular.lua -- pandoc filter for the v0.42 paper build (scripts/build_paper_v0_42.py).
-- Renders every table as an unbreakable booktabs tabular inside a table block placed here if it fits ([htbp]) with a numbered
-- caption, instead of pandoc's longtable. The v0.42 tables are short (at most 10 rows); longtable's page breaking
-- does not account for floats placed on the same page, which let figures run into the footer in the synthetic
-- pre-flight. Columns whose cells are long (over 45 characters) wrap in a p{} column; a table wider than the text
-- block is scaled down to the text width (graphicx \resizebox).

local function render(blocks)
  local s = pandoc.write(pandoc.Pandoc(blocks), 'latex')
  return (s:gsub('%s*\n%s*', ' '))
end

local function cell_text(c)
  -- visible text, roughly: a LaTeX command (\times, \rho) counts as one character, $ { } as none
  local s = pandoc.utils.stringify(c.contents)
  s = s:gsub('\\%a+', 'x'):gsub('[%$%{%}_%^]', '')
  return s
end

local function row(r)
  local cells = {}
  for _, c in ipairs(r.cells) do
    table.insert(cells, render(c.contents))
  end
  return table.concat(cells, ' & ') .. ' \\\\'
end

function Table(tbl)
  local ncol = #tbl.colspecs
  local maxlen = {}
  for i = 1, ncol do maxlen[i] = 0 end
  local function scan(r)
    for i, c in ipairs(r.cells) do
      local n = utf8.len(cell_text(c)) or #cell_text(c)
      if n > maxlen[i] then maxlen[i] = n end
    end
  end
  for _, b in ipairs(tbl.bodies) do for _, r in ipairs(b.body) do scan(r) end end
  -- AIAS 6.0 Preview (lane F, Nov 29): a table whose cells add up to more than a line of \small text wraps every
  -- column wider than 24 characters in a p{} column sized by its longest cell, so that no column runs into the next
  -- (Table 2 of the synthetic rehearsal); narrower tables keep the old rule (cells over 45 characters wrap).
  local total, nlong = 0, 0
  for i = 1, ncol do
    total = total + math.max(maxlen[i], 4) + 2
    if maxlen[i] > 45 then nlong = nlong + 1 end
  end
  local wide = total > 92
  local narrow_w, wide_sum = 0, 0
  for i = 1, ncol do
    if wide and maxlen[i] > 24 then wide_sum = wide_sum + math.min(maxlen[i], 70)
    else narrow_w = narrow_w + (math.max(maxlen[i], 4) + 2) * 0.0100 end
  end
  local spec = {}
  for i, cs in ipairs(tbl.colspecs) do
    local a = tostring(cs[1])
    if wide and maxlen[i] > 24 then
      local w = (0.95 - narrow_w - 0.012 * ncol) * math.min(maxlen[i], 70) / wide_sum
      spec[i] = string.format('>{\\raggedright\\arraybackslash}p{%.3f\\linewidth}', math.max(w, 0.08))
    elseif (not wide) and maxlen[i] > 45 then
      spec[i] = string.format('>{\\raggedright\\arraybackslash}p{%.2f\\linewidth}', 0.62 / nlong)
    elseif a == 'AlignRight' then spec[i] = 'r'
    elseif a == 'AlignCenter' then spec[i] = 'c'
    else spec[i] = 'l' end
  end
  -- [H]: a table stays where the text puts it (no table floating into the middle of a sentence)
  -- single line spacing inside tables (the body is set at 1.36), so a table placed here more often fits the page
  local out = {'\\begin{table}[H]', '\\centering', '\\small', '\\setstretch{1.05}'}
  local cap = render(tbl.caption.long)
  if cap ~= '' then table.insert(out, '\\caption{' .. cap .. '}') end
  table.insert(out, '\\resizebox{\\ifdim\\width>\\linewidth\\linewidth\\else\\width\\fi}{!}{%')
  table.insert(out, '\\begin{tabular}{' .. table.concat(spec) .. '}')
  table.insert(out, '\\toprule')
  for _, r in ipairs(tbl.head.rows) do table.insert(out, row(r)) end
  table.insert(out, '\\midrule')
  for _, b in ipairs(tbl.bodies) do
    for _, r in ipairs(b.body) do table.insert(out, row(r)) end
  end
  table.insert(out, '\\bottomrule')
  table.insert(out, '\\end{tabular}')
  table.insert(out, '}')
  table.insert(out, '\\end{table}')
  return pandoc.RawBlock('latex', table.concat(out, '\n'))
end
