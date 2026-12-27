// What makes a city Uzbek, American or British. The rules of the game stay the same everywhere.
import { ROLES, FIRST } from './data.js';

export const NATIONS = {
  uz: { name: 'Uzbek', blurb: ['Mud brick, blue domes, teahouses', 'Tashkent: sun screens, plane trees, TV tower'], city: ['Registon', 'Yangi Toshkent'], grass: ['8f9a50', '95a055', '899349', '9aa25a'],
    first: ['Aziz', 'Dilnoza', 'Jasur', 'Malika', 'Sardor', 'Nilufar', 'Bobur', 'Gulnora', 'Otabek', 'Zulfiya', 'Sherzod', 'Madina', 'Ulugbek', 'Feruza', 'Jahongir', 'Kamola', 'Rustam', 'Lola', 'Alisher', 'Shahnoza'],
    tints: [[.8, .8, .78], [.8, .8, .78], [.8, .8, .78], [.45, .47, .5], [.03, .03, .04], [.4, .03, .05], [.1, .2, .4]], cloth: [[.6, .05, .2], [.05, .3, .5], [.8, .6, .05], [.05, .4, .25], [.75, .75, .72], [.4, .1, .4], [.02, .04, .15]],
    names: { old: { home: 'Courtyard house', shop: 'Trading dome', work: ['Pottery', 'Silk workshop'], tavern: 'Teahouse', school: 'Madrasa', landmark: 'Grand madrasa', wonder: 'Royal fortress', safety: 'Watch minaret', park: 'Pool garden', water: 'Domed cistern', arena: 'Tournament field', stop: 'Caravan stop' }, new: { home: 'Mahalla house', shop: 'Bazaar', work: ['Car plant', 'Cotton mill'], tavern: 'Plov house', landmark: 'Grand hotel', wonder: 'TV tower', park: 'City square' } }, homes: { old: ['Courtyard house', 'Merchant house', 'Great house'], new: ['Mahalla house', 'Apartment block', 'High-rise'] } },
  us: { name: 'American', blurb: ['Frontier town, saloon, steam trains', 'Suburbs, brick walk-ups, art deco towers'], city: ['Dusty Creek', 'Maple City'], grass: ['5f9b42', '649f45', '5a953e', '69a34b'],
    first: ['Emma', 'Liam', 'Olivia', 'Noah', 'Ava', 'Mason', 'Harper', 'Ethan', 'Grace', 'Logan', 'Chloe', 'Wyatt', 'Zoe', 'Carter', 'Lily', 'Hudson', 'Ruby', 'Jack', 'Ella', 'Henry'],
    tints: [[.75, .46, .02], [.75, .46, .02], [.55, .02, .02], [.02, .1, .36], [.75, .75, .72], [.03, .03, .04], [.3, .33, .36]], cloth: [[.55, .02, .02], [.03, .12, .4], [.75, .75, .72], [.25, .14, .06], [.04, .25, .1], [.6, .35, .05]],
    names: { old: { home: 'Log cabin', shop: 'General store', work: ['Sawmill', 'Textile mill'], tavern: 'Saloon', school: 'Red schoolhouse', landmark: 'State capitol', wonder: 'Railway depot', safety: 'Fire hall', park: 'Bandstand', water: 'Water tank', arena: 'Rodeo ground', stop: 'Stagecoach stop' }, new: { home: 'Suburban house', shop: 'Gas station store', work: ['Brick factory', 'Logistics center'], tavern: 'Diner', school: 'High school', landmark: 'Art deco tower', park: 'Basketball court', stop: ['Streetcar stop', 'Subway station'] } }, homes: { old: ['Log cabin', 'Town house', 'Victorian house'], new: ['Suburban house', 'Brick walk-up', 'Apartment tower'] } },
  uk: { name: 'British', blurb: ['Thatch, Tudor beams, cotton mills', 'Terraces, red buses, glass towers'], city: ['Little Marrow', 'New Thames'], grass: ['3f9043', '439548', '3b8a3f', '479a4d'], left: true,
    first: ['Oliver', 'Amelia', 'George', 'Isla', 'Harry', 'Poppy', 'Alfie', 'Freya', 'Archie', 'Florence', 'Theo', 'Daisy', 'Arthur', 'Rosie', 'Finlay', 'Imogen', 'Reuben', 'Maisie', 'Callum', 'Edith'],
    tints: [[.04, .16, .07], [.4, .02, .03], [.02, .06, .2], [.75, .75, .72], [.3, .33, .36], [.03, .03, .04]], cloth: [[.05, .07, .12], [.4, .02, .05], [.18, .2, .22], [.04, .2, .1], [.3, .2, .1], [.55, .5, .4]],
    names: { old: { home: 'Cottage', shop: 'Row of shops', work: ['Cotton mill', 'Pottery'], tavern: 'Pub', school: 'Gothic school', landmark: 'Abbey', wonder: 'Clock tower', safety: 'Fire station', park: 'Rose garden', water: 'Pumping house' }, new: { home: 'Semi-detached house', shop: 'High street', work: ['Engineering works', 'Car plant'], tavern: 'Corner pub', school: 'Primary school', landmark: 'Glass spire', wonder: 'Great wheel', park: 'Play park', stop: ['Tram stop', 'Underground station'] } }, homes: { old: ['Cottage', 'Town house', 'Georgian terrace'], new: ['Semi-detached house', 'Terrace', 'Tower block'] } },
};
export const NAT = ['', ...Object.keys(NATIONS)];

const base = [['Cottage', 'House'], ['Townhouse', 'Apartments'], ['Tenement', 'High-rise']];
/** Name of a building in this city. With a building it is exact, without one it names the first design. */
export function title(role, sim, b = null) {
  const era = b ? sim.eraOf(b) : sim.era, o = era === 'old' ? 0 : 1, n = NATIONS[sim.nat]; if (b && role === 'home') return n ? n.homes[era][b.level - 1] : base[b.level - 1][o];
  const t = n?.names[era][role] || ROLES[role].name[o]; return Array.isArray(t) ? t[b?.look === 'b' ? 1 : 0] : t;
}
/** Name for a whole kind of building, in the middle of a sentence. */
export const kind = (role, sim) => role === 'work' && sim.nat ? 'factory' : title(role, sim).replace(/^[A-Z](?![A-Z])/, c => c.toLowerCase());
export const a = t => (/^[aeiou]/i.test(t) ? 'an ' : 'a ') + t;
export const firstNames = nat => NATIONS[nat]?.first || FIRST;
