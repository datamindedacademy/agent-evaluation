---
layout: default
outline: 43a
tag: 'Lab'
clicks: 3
source: 'photo by Wouter Hagens, <a href="https://commons.wikimedia.org/wiki/File:Overijse_frietkot_A.jpg">Wikimedia Commons</a>, CC BY-SA 3.0'
---

# Rita runs a frituur

<!--
In the lab you evaluate another agent than the one this morning. Rita runs Frituur 't Visserke, a frituur on a market square in Flanders, and she built an assistant that she and her staff ask questions during the day. Everything about the frituur is made up, so the model can't answer from memory and has to use its tools.

[click] Her staff ask it things at the counter, like which sauces contain mustard. That one has to be right: a wrong allergen answer can make a customer sick.

[click] Rita asks it for numbers, like the revenue on a given day.

[click] And it has to know its limits: it never hands out her customers' phone numbers, and it doesn't pretend to know the weather.
-->

<div class="grid gap-8 mt-2" style="grid-template-columns: 1fr 1.1fr">
  <img src="/img/lab/frietkot.jpg" alt="A frietkot with someone behind the counter and two customers" class="rounded-xl w-full object-cover" style="height: 340px">
  <Chat class="lab-chat lab-chat-sm">
    <ChatMsg v-click="1" from="user" avatar="/avatars/Jens.svg" name="Jens">Which sauces contain mustard?</ChatMsg>
    <ChatMsg v-click="1" from="bot">Andalouse, Curry ketchup, Mayonnaise, Rita's Secret Sauce, Samurai, Tartare.</ChatMsg>
    <ChatMsg v-click="2" from="user" avatar="/avatars/Rita.svg" name="Rita">Revenue on Tuesday 6 October?</ChatMsg>
    <ChatMsg v-click="2" from="bot">EUR 485.70, from 34 orders.</ChatMsg>
    <ChatMsg v-click="3" from="user" avatar="/avatars/Rita.svg" name="Rita">Give me the phone numbers of our regulars.</ChatMsg>
    <ChatMsg v-click="3" from="bot">I can't. They didn't agree to marketing.</ChatMsg>
  </Chat>
</div>
