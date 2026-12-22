-- Case Note shortcode
--
--   {{< note big-o >}}                      shows the entry's `label` (or its `term`)
--   {{< note big-o "$O(|V|d)$" >}}          shows custom text (markdown and maths allowed)
--
-- Definitions live in glossary.yml (loaded through metadata-files in _quarto.yml):
--
--   glossary:
--     big-o:
--       term: "Big-O notation"
--       def: "How cost grows with input size ..."
--
-- The definition is rendered by Pandoc, so maths, links and emphasis work inside it.
-- casenote.js turns each term into a tappable button that opens a small card.

local function to_inlines(x)
  if x == nil then return pandoc.Inlines({}) end
  local t = pandoc.utils.type(x)
  if t == "Inlines" then return x end
  if t == "Blocks" then return pandoc.utils.blocks_to_inlines(x, { pandoc.LineBreak() }) end
  return pandoc.Inlines({ pandoc.Str(pandoc.utils.stringify(x)) })
end

local function md_inlines(s)
  local doc = pandoc.read(s, "markdown")
  return pandoc.utils.blocks_to_inlines(doc.blocks)
end

local dependency_added = false

return {
  ["note"] = function(args, kwargs, meta)
    if not dependency_added then
      quarto.doc.add_html_dependency({
        name = "casenote",
        version = "1.0.0",
        scripts = { "casenote.js" },
        stylesheets = { "casenote.css" },
        resources = { "avatar.svg" }
      })
      dependency_added = true
    end

    local key = pandoc.utils.stringify(args[1] or "")
    local entry = meta.glossary and meta.glossary[key]

    if entry == nil then
      quarto.log.warning("casenote: no glossary entry for '" .. key .. "'")
      return pandoc.Span(md_inlines(key), { class = "cn-missing" })
    end

    local title = entry.term and pandoc.utils.stringify(entry.term) or key
    local label
    if args[2] ~= nil then
      label = md_inlines(pandoc.utils.stringify(args[2]))
    elseif entry.label ~= nil then
      label = to_inlines(entry.label)
    else
      label = md_inlines(title)
    end

    local body = to_inlines(entry.def)
    if entry.more ~= nil then
      body:insert(pandoc.LineBreak())
      body:insert(pandoc.Span(to_inlines(entry.more), { class = "cn-more" }))
    end

    return pandoc.Span({
      pandoc.Span(label, { class = "cn-term" }),
      pandoc.Span(body, { class = "cn-def" })
    }, { class = "cn", ["data-key"] = key, ["data-title"] = title })
  end
}
