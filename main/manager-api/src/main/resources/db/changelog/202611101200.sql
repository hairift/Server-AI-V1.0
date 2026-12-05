-- TambahSpecStream

UPDATE `ai_model_provider`
SET `fields` = JSON_SET(
    `fields`,
    '$[0].label',
 ': metaso / tavily / serply / outcrawl / specstream'
)
WHERE `id` = 'SYSTEM_PLUGIN_WEB_SEARCH';
