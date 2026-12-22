-- DRAFT, not runnable yet. Written against the event functions the game's own MM6 scripts use
-- (RegisterGlobalEvent, IsQBitSet, SetQBit, HasItem, RemoveItem, AddValue, evt.SetMessage, evt.SetNPCTopic,
-- evt.MoveToMap, evt.MoveNPC, evt.GiveItem). Where and how a mod loads its scripts is not public yet, so the
-- file layout and a few names will change when the modding release is out. Numbers match tables/*.yml.

local Q = {
    q1 = 150001, q1done = 150002, q2done = 150004, q3 = 150005, q3done = 150006,
    q4 = 150007, q4done = 150008, q5 = 150009, q5done = 150010,
    lost1 = 150021, lost2 = 150022, lost3 = 150023, lost3dead = 150024,
    pillar1 = 150031, pillar2 = 150032, pillar3 = 150033, letter = 150034,
    spiders = 150041, peasantHome = 150042, visited = 150060,
}
local NPC = { seer = 794, lord = 7101, kilburn = 7102, hunter = 7107, peasant = 7108 }
local ITEM = { token = 14101, letter = 14103, stake = 14104, badge = 14105 }
local HOUSE = { tent = 2101, hut = 2103 }
local function on(q) return IsQBitSet(QBit(q)) end
-- Same order as MM6 quests in Global.lua: experience to every member, gold once.
local function reward(gold, xp) evt.ForPlayer(Players.All); AddValue(Experience, xp); evt.ForPlayer(Players.Current); AddValue(Gold, gold) end

-- The Seer: "Days gone by" (table text) reveals "Send us there"; that topic moves the party to the past.
RegisterGlobalEvent(61201, "Days gone by", function()
    evt.SetMessage("You know, there are places where time ties itself in a knot. People say I help those who have lost their way, but roads are not the only thing that can be lost. Years can be lost as well. From this mountain I have seen a time that everyone has forgotten, when this kingdom did not yet exist and the house of Ironfist had only just come to Enroth. If you wish to see it, I can send you there. But remember, nobody there knows you, and nobody there has heard of any king, so mind what you say.")
    evt.SetNPCTopic(NPC.seer, 4, 61202)        -- TODO: use the Seer's first free slot
end)
RegisterGlobalEvent(61202, "Send us there", function()
    SetQBit(QBit(Q.visited))
    evt.SimpleMessage("Your heads spin. When you open your eyes again, you smell pine resin and campfires.")
    evt.MoveToMap(0, 17920, 2880, 1536, 0, 0, 0, 0, "pillarpass.odm")   -- entrance:glimmer (cell 64, 29), facing south
end)

-- Quest 1, Lord Kilburn: three points in the pass set lost1..lost3 (map script); the third may be too late.
RegisterGlobalEvent(61215, "The missing", function()
    if on(Q.q1done) then return end
    if not on(150063) then evt.SetMessage("My lord has not yet spoken for you. Present yourselves to him first."); return end
    if not on(Q.q1) then SetQBit(QBit(Q.q1)); evt.SetMessage("All was confusion when we came through the gate, and three of our people went astray. My men must guard the camp and cannot be spared, so I must ask you. Search the pass for them and bring me their tokens, so that I can mark them in the roll. One more thing. The third was wounded when we lost him. Look for him first, or you may be too late."); return end
    if on(Q.lost1) and on(Q.lost2) and (on(Q.lost3) or on(Q.lost3dead)) then
        while HasItem(ITEM.token) do RemoveItem(ITEM.token) end
        ClearQBit(QBit(Q.q1)); SetQBit(QBit(Q.q1done)); reward(1000, 2000)   -- = Baa Candelabra
        if on(Q.lost3dead) then evt.SetMessage("Only two came back. The third... well. I will write to his family, if a letter can ever be sent. My lord told me to give you this reward. Please take it.") else evt.SetMessage("All three are safely back. That is good news indeed! I am in your debt. My lord told me to give you this reward. Please take it.") end
        -- Quest 2 (a plain hand-in) opens now; when it is done, Lord Ironfist's slot 4 gets "Boundary pillars" (61208).
    else
        evt.SetMessage("Some of them are still missing. Please search the pass again.")
    end
end)
-- The wounded third retainer dies if the party finishes quest 2 before reaching him (checked in the map script).

-- Quest 3, Lord Ironfist: three pillars (map script sets pillar1..3) and the letter to the messenger.
RegisterGlobalEvent(61208, "Boundary pillars", function()
    if not on(Q.q2done) or on(Q.q3done) then return end
    if not on(Q.q3) then SetQBit(QBit(Q.q3)); evt.GiveItem(1, 0, ITEM.letter); evt.SetMessage("The pillars and the banner are ready, but my knights would rather hunt bears than carry timber. They say it is peasants' work. I had to give each of them a few jewels before they would lift a hand. What a pampered lot! Set up the pillars at the three boundary points in the pass and raise the banner, then give this letter to the messenger who waits by the gate. I will reward you well when it is done."); return end
    if on(Q.pillar1) and on(Q.pillar2) and on(Q.pillar3) and on(Q.letter) then
        ClearQBit(QBit(Q.q3)); SetQBit(QBit(Q.q3done)); reward(2000, 2000)   -- = Goblinwatch Combination
        evt.SetMessage("The pillars are up? And the banner is flying? Splendid! From this day the land belongs to King Ragnar. For the time being, of course, I shall look after it for him. Here is your reward. Please take it.")
        evt.SetNPCTopic(NPC.hunter, 3, 61221)
    else
        evt.SetMessage("The pillars are not all standing yet, and they will not walk to the pass by themselves. Be off with you!")
    end
end)
RegisterGlobalEvent(61218, "The letter", function()
    if on(Q.q3) and HasItem(ITEM.letter) then
        RemoveItem(ITEM.letter); SetQBit(QBit(Q.letter)); evt.SetMessage("Is this my lord's letter to King Ragnar? Give it to me, and I will put it in the box on the pillar. I shall stay here on watch. The moment the gate opens, I will be the first one through with the letters.")
    else
        evt.SetMessage("I have no letter to carry yet. I can only wait.")
    end
end)

-- Quest 4: the Huntsman gives it; the peasant joins as a follower; entering the Lord's Tent with him completes it.
RegisterGlobalEvent(61221, "The peasant", function()
    if on(Q.q4done) then evt.SetMessage("He has gone to the camp? Then this valley will soon be a busy place."); return end
    SetQBit(QBit(Q.q4)); evt.SetMessage("While I was scouting the valley I came upon a wandering peasant. He is the first stranger we have met since we came here. He has two good hands and will not work, but he has a great deal to say. I think my lord will want to see him. Go to the edge of the valley and bring him back to camp.")
end)
RegisterGlobalEvent(61224, "The secret", function()
    if not on(Q.q4) then return end
    evt.SetMessage("Your lord wishes to know how to bring in people who will serve him? That secret is not to be had for nothing. Very well, I will come with you. I mean to bargain with him face to face.")
    -- TODO: hire him as a follower. The author confirmed hireable NPCs work as an event; the exact call is not
    -- public yet (the game's own scripts use HasFollowerProfession / RemoveFollowerNpc).
end)
-- On entering the Lord's Tent with the peasant: RemoveFollowerNpc(NPC.peasant); evt.MoveNPC(NPC.peasant, HOUSE.tent);
-- ClearQBit(Q.q4); SetQBit(Q.q4done); reward(1000, 2000) (no early MM6 escort quest exists; the early tier is used); lord slot 3 -> "The peasant's words" (61209),
-- slot 4 -> "The first hut" (61210).

-- Quest 5, Lord Ironfist: spiders cleared (map script), peasant back in his hut, the stake handed in.
RegisterGlobalEvent(61210, "The first hut", function()
    if not on(Q.q4done) or on(Q.q5done) then return end
    if not on(Q.q5) then SetQBit(QBit(Q.q5)); evt.SetMessage("A hut needs a foundation, and the site we chose is crawling with spiders. My knights say they came here to win new lands, not to move house for spiders. Clear the spiders away, see the peasant back to his hut, and bring me the first stake. I will reward you handsomely."); return end
    if on(Q.spiders) and on(Q.peasantHome) and HasItem(ITEM.stake) then
        RemoveItem(ITEM.stake); ClearQBit(QBit(Q.q5)); SetQBit(QBit(Q.q5done)); reward(1000, 3000)   -- = Spider Queen
        evt.GiveItem(1, 0, ITEM.badge)
        evt.SetMessage("The first hut in the valley is finished at last! It is only straw and sticks, but it is a hut. Take this badge. Whoever sees it will know that you were my vanguard. As for the valley, I mean to name it after my cousin. The town had better carry our family name for now. If it comes to nothing, the King's name will not be shamed.")
        evt.SetNPCTopic(NPC.lord, 4, 61211)
        evt.SetNPCTopic(NPC.seer, 5, 61204)   -- TODO: the Seer's next free slot
    else
        evt.SetMessage("No stake, no foundation. No foundation, no hut. And that peasant says that with no hut, no one will come. Be off with you.")
    end
end)
