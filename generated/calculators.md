# Watty publieke functies en MCP-koppelingen

Gegenereerd uit het functieregister en de echte tools/list. Aliassen tellen niet als extra functies.
Versie 3.2.2: 34 unieke publieke functies, 39 toolnamen inclusief aliassen.
Testuitslagen staan in het opleverrapport; deze tabel bewijst registratie, niet productiepublicatie of ChatGPT-toegang.

| Functie | Publieke ingang | MCP-tool | Uitvoerder | Dekking |
| --- | --- | --- | --- | --- |
| Energiecontracten en filters vergelijken | [/resultaten/](https://www.wattyenergie.nl/resultaten/) | compare_energy_contracts, get_cheapest_energy_deals | server/ai/websiteComparison.ts#compareContracts | covered |
| Eigen contract en netto overstapvoordeel | [/resultaten/](https://www.wattyenergie.nl/resultaten/) | calculate_energy_savings, compare_current_contract | server/ai/websiteComparison.ts#calculateSavings | covered |
| Leverancierstarieven met prijsbasis | [/ai-energie-assistent/](https://www.wattyenergie.nl/ai-energie-assistent/) | get_current_energy_prices | server/ai/marketPrices.ts#getCurrentEnergyPrices | covered |
| Gepubliceerde uur- en dagprijzen | [/ai-energie-assistent/](https://www.wattyenergie.nl/ai-energie-assistent/) | get_dynamic_energy_prices | server/ai/marketPrices.ts#getDynamicEnergyPrices | covered |
| Zonnepanelenimpact per energiecontract | [/resultaten/](https://www.wattyenergie.nl/resultaten/) | calculate_solar_impact | server/ai/websiteComparison.ts#calculateSolarImpact | covered: Contractimpact, geen daklegplan of technische paneeldimensionering. |
| Veilige ingang naar de vergelijker | [/resultaten/](https://www.wattyenergie.nl/resultaten/) | get_comparison_link | server/ai/websiteComparison.ts#buildComparisonUrl | covered: Geen persoonlijke gegevens of vooraf ingevulde invoer in de publieke URL. |
| Gedateerde leverancierswijzigingen | [/ai-energie-assistent/](https://www.wattyenergie.nl/ai-energie-assistent/) | get_supplier_price_changes | server/ai/answerData.ts#getSupplierPriceChangesAnswer | covered |
| CBS-prijshistorie | [/marktmonitor/](https://www.wattyenergie.nl/marktmonitor/) | get_energy_price_history | server/ai/answerData.ts#getEnergyPriceHistoryAnswer | covered |
| Energiebelasting per bekend jaar | [/ai-energie-assistent/](https://www.wattyenergie.nl/ai-energie-assistent/) | get_energy_tax_rates | server/ai/answerData.ts#getEnergyTaxAnswer | covered |
| Thuisbatterij en eenvoudige terugverdientijd | [/thuisbatterij/](https://www.wattyenergie.nl/thuisbatterij/) | calculate_home_battery | shared/pricing/homeBattery.ts#calculateHomeBattery | covered |
| Thuisbatterij-keuzehulp: contract houden, overstappen of batterij | [/thuisbatterij/](https://www.wattyenergie.nl/thuisbatterij/) | bereken_thuisbatterij_advies | server/ai/batteryAdvisorService.ts#evaluateHomeBatteryAdvice | covered |
| Bespaaralert aanvragen | [/automatisch-besparen/](https://www.wattyenergie.nl/automatisch-besparen/) | create_savings_alert | server/alerts/mcpAlertToolService.ts#createSavingsAlertFromMcp | covered |
| Bespaardrempel via mailbox wijzigen | [/automatisch-besparen/](https://www.wattyenergie.nl/automatisch-besparen/) | manage_savings_alert, update_savings_alert | server/alerts/mcpAlertToolService.ts#manageSavingsAlertFromMcp | covered |
| Bespaaralert via mailbox beëindigen | [/automatisch-besparen/](https://www.wattyenergie.nl/automatisch-besparen/) | cancel_savings_alert | server/alerts/mcpAlertToolService.ts#cancelSavingsAlertFromMcp | covered |
| Contracttekst analyseren en veilig PDF-uploadpad | [/upload-contract/](https://www.wattyenergie.nl/upload-contract/) | analyze_energy_contract | server/lib/contractParser.ts#extractFieldsFromText | handoff: Tekst wordt via dezelfde parser geanalyseerd. Binaire PDF/OCR blijft een expliciete website-upload; MCP haalt geen document-URL op en claimt geen ongecontroleerde bestandsanalyse. |
| Privé alertstatus via mailbox | [/automatisch-besparen/](https://www.wattyenergie.nl/automatisch-besparen/) | get_savings_alert_status | server/alerts/mcpAlertToolService.ts#getSavingsAlertStatusFromMcp | covered |
| Vergelijkdatum vóór contracteinde berekenen | [/energie-vergelijken/wanneer-overstappen/](https://www.wattyenergie.nl/energie-vergelijken/wanneer-overstappen/) | calculate_contract_reminder_date | shared/contractReminder.ts#calculateContractReminder | covered |
| Persoonlijke contractherinnering via mailbox instellen, wijzigen of annuleren | [/energie-vergelijken/wanneer-overstappen/](https://www.wattyenergie.nl/energie-vergelijken/wanneer-overstappen/) | manage_contract_reminder | server/alerts/mcpContractReminderService.ts#manageContractReminderFromMcp | covered |
| Bevestigde of onderbouwde opzegvergoeding | [/ai-energie-assistent/](https://www.wattyenergie.nl/ai-energie-assistent/) | calculate_switching_penalty | server/ai/personalAdvisor.ts#calculateSwitchingPenalty | covered |
| Prijsverwachtingen en onzekerheid | [/energieprijzen-verwachting/](https://www.wattyenergie.nl/energieprijzen-verwachting/) | get_energy_price_forecast, get_electricity_price_forecast, get_gas_price_forecast | server/ai/marketIntelligence.ts#getEnergyForecast | covered |
| Historische markttrends | [/ai-energie-assistent/](https://www.wattyenergie.nl/ai-energie-assistent/) | get_energy_market_trends | server/ai/marketIntelligence.ts#getMarketTrends | covered |
| Beschikbare marktinformatie en datagaten | [/ai-energie-assistent/](https://www.wattyenergie.nl/ai-energie-assistent/) | get_energy_market_summary | server/ai/marketIntelligence.ts#getMarketIntelligence | covered |
| Actuele overstapafweging zonder toekomstgarantie | [/ai-energie-assistent/](https://www.wattyenergie.nl/ai-energie-assistent/) | analyze_best_switching_moment | server/ai/personalAdvisor.ts#analyzeSwitchingMoment | covered |
| Goedkoopste complete toekomstige laaduren | [/ai-energie-assistent/](https://www.wattyenergie.nl/ai-energie-assistent/) | get_cheap_electricity_hours | server/ai/marketIntelligence.ts#getCheapElectricityHours | covered |
| Variabele kosten van dezelfde nuttige warmte | [/ai-energie-assistent/](https://www.wattyenergie.nl/ai-energie-assistent/) | compare_heating_costs | server/ai/personalAdvisor.ts#compareHeatingCosts | covered |
| Zonnepanelenimpact met eigen investering | [/ai-energie-assistent/](https://www.wattyenergie.nl/ai-energie-assistent/) | calculate_solar_investment | server/ai/personalAdvisor.ts#calculateSolarInvestment | covered |
| Zakelijk advies en goedgekeurde verwijzingen | [/zakelijke-energie/](https://www.wattyenergie.nl/zakelijke-energie/) | get_business_energy_guidance | server/ai/businessGuidance.ts#getBusinessEnergyGuidance | covered: Geen zakelijke tarief- of offertevergelijker en geen prijsranglijst. |
| Vergelijkbaar gas- of stroomtarief doorrekenen | [/energieprijzen/gasprijs-nederland/#berekening](https://www.wattyenergie.nl/energieprijzen/gasprijs-nederland/#berekening) | calculate_unit_price_difference | shared/pricing/priceDifference.ts#calculatePriceDifference | covered |
| Netto overstapscenario met bevestigde correcties | [/inzichten/de-toekomst-van-vergelijken/#rekenvoorbeeld](https://www.wattyenergie.nl/inzichten/de-toekomst-van-vergelijken/#rekenvoorbeeld) | calculate_net_switching_advantage | shared/pricing/switchingAdvantage.ts#calculateNetSwitchingAdvantage | covered |
| EV-laadkosten thuis en publiek | [/laadpaal/#laadkosten-calculator](https://www.wattyenergie.nl/laadpaal/#laadkosten-calculator) | calculate_ev_charging | shared/pricing/evCharging.ts#calculateEvCharging | covered |
| Nachtelijke AC-laadduur | [/laadpaal/#overnacht-laden](https://www.wattyenergie.nl/laadpaal/#overnacht-laden) | calculate_overnight_charging | shared/pricing/evCharging.ts#calculateOvernightCharging | covered |
| Thuislaadverbruik zonder dubbeltelling overnemen | [/laadpaal/#hoe-watty-berekent](https://www.wattyenergie.nl/laadpaal/#hoe-watty-berekent) | prepare_ev_energy_comparison | shared/pricing/evComparison.ts#buildEvComparisonInput | covered |
| Saldering en extra eigen verbruik | [/saldering-calculator/](https://www.wattyenergie.nl/saldering-calculator/) | calculate_net_metering | shared/pricing/salderingCalculator.ts#calculateSaldering | covered |
| EV-laadkabel kiezen | [/elektrisch-rijden/welke-laadkabel-heb-ik-nodig/](https://www.wattyenergie.nl/elektrisch-rijden/welke-laadkabel-heb-ik-nodig/) | get_ev_cable_guidance | shared/evCableGuide.ts#getCableAdvice | covered |

## Nederlandse voorbeeldvragen
- **Energiecontracten en filters vergelijken**: Welke drie energiecontracten passen bij mijn verbruik?
- **Eigen contract en netto overstapvoordeel**: Wat bespaar ik na mijn bevestigde opzegvergoeding?
- **Leverancierstarieven met prijsbasis**: Welke stroom- en gastarieven zijn bekend, inclusief belastingen?
- **Gepubliceerde uur- en dagprijzen**: Wat zijn de gepubliceerde stroomprijzen van vandaag?
- **Zonnepanelenimpact per energiecontract**: Welk contract past bij mijn opwek en teruglevering?
- **Veilige ingang naar de vergelijker**: Geef de link naar de Watty-vergelijker.
- **Gedateerde leverancierswijzigingen**: Is er een gedateerde tariefwijziging van mijn leverancier bekend?
- **CBS-prijshistorie**: Hoe ontwikkelden Nederlandse stroom- en gasprijzen zich?
- **Energiebelasting per bekend jaar**: Hoeveel energiebelasting geldt bij mijn verbruik in 2026?
- **Thuisbatterij en eenvoudige terugverdientijd**: Wat levert een batterij van 5 kWh op met mijn eigen offerteprijs?
- **Thuisbatterij-keuzehulp: contract houden, overstappen of batterij**: Ik lever 1.800 kWh terug, wat levert meer op: overstappen of een thuisbatterij?
- **Bespaaralert aanvragen**: Ik wil mij met toestemming aanmelden voor bespaarmails.
- **Bespaardrempel via mailbox wijzigen**: Stuur mij een bevestiging om mijn bespaardrempel te wijzigen.
- **Bespaaralert via mailbox beëindigen**: Ik wil mijn bespaaralert beëindigen en bevestig dat per e-mail.
- **Contracttekst analyseren en veilig PDF-uploadpad**: Welke gegevens staan in deze contracttekst die je van mij mag analyseren?
- **Privé alertstatus via mailbox**: Stuur mij op mijn verzoek een privé statuslink.
- **Vergelijkdatum vóór contracteinde berekenen**: Mijn energiecontract loopt af op 15 maart 2027. Wanneer kan ik het beste vergelijken?
- **Persoonlijke contractherinnering via mailbox instellen, wijzigen of annuleren**: Mijn energiecontract loopt af op 15 maart 2027. Kun je me acht weken van tevoren mailen?
- **Bevestigde of onderbouwde opzegvergoeding**: Wat is de opzegvergoeding met mijn bevestigde leveranciersgegevens?
- **Prijsverwachtingen en onzekerheid**: Welke stroomprijsverwachting is beschikbaar en hoe onzeker is die?
- **Historische markttrends**: Wat veranderde tussen de twee laatste volledige CBS-jaren?
- **Beschikbare marktinformatie en datagaten**: Geef een marktupdate met de echte bronnen en ontbrekende gegevens.
- **Actuele overstapafweging zonder toekomstgarantie**: Welke actuele contractvormen passen bij mijn huidige contract?
- **Goedkoopste complete toekomstige laaduren**: Wanneer kan ik vannacht 10 net-kWh het goedkoopst laden?
- **Variabele kosten van dezelfde nuttige warmte**: Wat kost dezelfde nuttige warmte met gas en een warmtepomp?
- **Zonnepanelenimpact met eigen investering**: Wat is de eenvoudige terugverdientijd met mijn eigen zonnepanelenofferte?
- **Zakelijk advies en goedgekeurde verwijzingen**: Waar moet ik als horecaondernemer op letten bij zakelijke energie?
- **Vergelijkbaar gas- of stroomtarief doorrekenen**: Wat betekent 10 cent verschil per m³ bij 1200 m³ per jaar?
- **Netto overstapscenario met bevestigde correcties**: Wat blijft over van 300 euro voordeel na 180 euro vergoeding en 150 euro vervallende bonus?
- **EV-laadkosten thuis en publiek**: Wat kost 100 km thuis en publiek laden met mijn tarieven?
- **Nachtelijke AC-laadduur**: Kan ik mijn dagverbruik in acht uur bijladen?
- **Thuislaadverbruik zonder dubbeltelling overnemen**: Neem 1800 kWh thuisladen mee, zonder mijn auto dubbel te tellen.
- **Saldering en extra eigen verbruik**: Wat verandert er in 2027 bij mijn eigen terugleverkosten en vergoeding?
- **EV-laadkabel kiezen**: Welke AC-laadkabel past bij mijn auto en laadpunt?

## Gemotiveerde uitzonderingen
- **E-bike-laadcalculator** (not_present): Geen publieke route, UI of uitvoerder gevonden. Niet als werkende calculator geteld of verzonnen.
- **Zakelijke offertes vergelijken** (not_present): Bewust geen offertevergelijker. Zakelijk advies verwijst naar goedgekeurde leveranciers; particuliere tarieven zijn geen zakelijke offerte.
- **Oude vier-scenario-planner** (consolidated): De oude ingang verwijst naar de huidige salderingscalculator. Het model met vaste verzonnen terugleverkosten is niet als officiële calculator ontsloten.
- **Beheercalculators en geplande registraties** (internal_or_planned): Een naam in het Growth-register of een rekenhulpmiddel voor de beheerder maakt het nog geen publieke gebruikersfunctie. Beheerautorisatie blijft vereist.
- **Mijn Watty-profielvelden** (account_private): Dit zijn optionele velden voor een ingelogd privéprofiel en expliciete vergelijkings-prefill, geen openbare calculator of losstaande MCP-functie.
