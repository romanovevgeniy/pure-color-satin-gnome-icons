// Optional source authoring tool. Run from the project root with gjs.
// Standard builds use the checked-in lossless sheets.
const {Rsvg, GLib}=imports.gi;
const labels=new TextDecoder().decode(GLib.file_get_contents('artwork/formats.txt')[1]).trim().split('\n').map(line=>line.split(' ')[0]);
const marks=[
'',
'M24 53L50 30L76 53M32 49V74H45V60H55V74H68V49',
'M50 26V62M32 45L50 63L68 45M27 74H73',
'M33 26H57L69 38V76H33ZM43 49H59M43 60H55',
'M24 31H76V72H24ZM25 63L43 45L56 58L64 51L76 64M61 41h1',
'M44 64V34L70 28V58M44 64a9 7 0 1 1-9-7h9M70 58a9 7 0 1 1-9-7h9',
'M34 26L74 51L34 76Z',
'M23 31H77V65H23ZM50 65V76M38 76H62',
'M33 37L18 51L33 65M67 37L82 51L67 65M57 29L43 73',
'M33 69A14 14 0 0 1 32 41A19 19 0 0 1 69 45A12 12 0 0 1 68 69Z',
'M40 28H60V46H40ZM50 46V57M28 64V57H72V64M20 64H36V77H20ZM64 64H80V77H64Z',
'M31 47H69V76H31ZM38 47V37A12 12 0 0 1 62 37V47M50 59V64',
'M31 45a10 10 0 1 0 0-.1M69 45a10 10 0 1 0 0-.1M14 71Q31 49 48 71M52 71Q69 49 86 71',
'M39 36V25H70V65H60M29 37H59V76H29Z',
'M50 26L58 42L77 45L63 58L67 76L50 67L33 76L37 58L23 45L42 42Z',
'M34 39V64M34 39a7 7 0 1 0 0-.1M34 78a7 7 0 1 0 0-.1M66 45a7 7 0 1 0 0-.1M66 45Q66 59 34 59'
];
function gradient(id,colors){
 return '<linearGradient id="'+id+'" x2=".25" y2="1">'+colors.map((c,i)=>'<stop offset="'+i/(colors.length-1)+'" stop-color="#'+c+'"/>').join('')+'</linearGradient>';
}
function folder(i,tiny,mark=marks[i]){
 const face='M6 37Q6 29 14 29H86Q94 29 94 37L91 80Q90 87 83 87H17Q10 87 9 80Z';
 return '<path fill="url(#tab)" d="M7 78V21Q7 13 15 13H37Q41 13 45 17L50 21H85Q93 21 93 29V78Z"/>'+
 (tiny?'':'<rect x="12" y="24" width="76" height="25" rx="5" fill="#d9ebff"/>')+
 '<path d="'+face+'" transform="translate(0 2)" fill="#224b94"/><path d="'+face+'" fill="url(#face)" stroke="#9ccfff" stroke-width=".7"/>'+
 (mark?'<g transform="translate(50 58) scale('+(tiny?.79:.62)+') translate(-50 -51)" fill="none" stroke-linejoin="round" stroke-linecap="round" stroke-width="'+(tiny?8:7)+'">'+
 (tiny?'':'<path d="'+mark+'" transform="translate(0 1.8)" stroke="#a8d5ff"/>')+'<path d="'+mark+'" stroke="#103e80"/></g>':'');
}
const colors=['cb3648','2466c2','138258','d55229','b07120','8652b4','287783','4560a3','008576','3471bd','ce492f','7354bd','bd3863','8545a1','2859aa','603eb1','00849d','3261a1','b77500','a94e2f','246193','48637a','bb3c54','864683','395272','265aa1','bd2859','6b47b1','53647b','236955','2565ad','784bbb'];
function file(i,tiny){
 const c='#'+colors[i], tag=labels[i];
 const shape='M14 14Q14 6 22 6H60L86 32V86Q86 94 78 94H22Q14 94 14 86Z';
 const glyph=['M33 24H49M33 34H57M33 44H64','M44 14H50V21H44V28H50V35H44V42H50','M28 43L41 28L50 37L56 32L67 43M29 24h1','M28 32V36M38 26V42M48 19V47M58 29V39M68 32V36','M29 32L44 22V44ZM52 32L67 22V44Z','M37 24L27 34L37 44M58 24L68 34L58 44M52 20L44 47','M30 26L46 18L62 26V42L46 50L30 42ZM30 26L46 34L62 26M46 34V50'];
 const k=i<4||i===24||i===28?0:i<8?1:i<12?2:i<14?3:i<16?4:i>=25&&i<28?6:5;
 const word=tiny?['P','W','X','P','Z','R','T','7','P','J','S','W','♪','♪','▶','▶','Go','Py','JS','Rs','DB','{}','Y','T','M','R','D','A','T','>_','TS','#'][i]:tag;
 return '<path d="'+shape+'" fill="url(#paper)" stroke="#8997ae" stroke-width="1.4"/><path d="M60 6L86 32H67Q60 32 60 25Z" fill="url(#fold)"/>'+
 (tiny?'':'<path d="'+glyph[k]+'" stroke="'+c+'" fill="none" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')+
 '<rect x="9" y="'+(tiny?32:54)+'" width="82" height="'+(tiny?56:34)+'" rx="6" fill="'+c+'"/><text x="50" y="'+(tiny?75:79)+'" fill="white" text-anchor="middle" font-family="Noto Sans" font-weight="900" font-size="'+(tiny?(word.length===1?45:36):tag.length===4?22:25)+'">'+word+'</text>';
}
function sheet(name,fn,tiny,rows=4,cols=4){
 const unit=tiny?96:384;
 let svg='<svg xmlns="http://www.w3.org/2000/svg" width="'+cols*unit+'" height="'+rows*unit+'" viewBox="0 0 '+(100*cols)+' '+(100*rows)+'"><defs>'+
 gradient('tab',['5585ce','163f84'])+gradient('face',['88c7ff','62a7f5','4382e0'])+gradient('paper',['ffffff','edf2fb','c6d3e6'])+gradient('fold',['d0dcee','97abc8'])+'</defs>';
 for(let i=0;i<(cols*rows);i++)svg+='<g transform="translate('+100*(i%cols)+' '+100*Math.floor(i/cols)+')">'+fn(i,tiny)+'</g>';
 const Cairo=imports.cairo; const surface=new Cairo.ImageSurface(Cairo.Format.ARGB32,cols*unit,rows*unit); Rsvg.Handle.new_from_data(new TextEncoder().encode(svg+'</svg>')).render_cairo(new Cairo.Context(surface));
 surface.writeToPNG('artwork/sheets/'+name+(tiny?'-small':'')+'.png');
}
for(const tiny of [false,true]){
 sheet('21-folders',folder,tiny);
 sheet('22-formats',file,tiny);
 sheet('23-sources',(i,t)=>file(i+16,t),tiny);
}

// Simplified marks with wide counters for the smallest app slots.
const compactApps=[
 ['343844','13151d','<path d="M22 28L47 50L22 72M52 72H78" stroke="white" fill="none" stroke-width="11" stroke-linecap="round"/>'],
 ['107951','063726','<path d="M24 27L50 50L24 73M55 73H78" stroke="#bbffdc" fill="none" stroke-width="11" stroke-linecap="round"/>'],
 ['9063cb','38225e','<rect x="15" y="22" width="70" height="65" rx="10" fill="white"/><path stroke="#b294e8" stroke-width="10" d="M32 12V31M68 12V31"/><path stroke="#8053be" stroke-width="13" d="M30 48H43M57 48H70M30 70H43M57 70H70"/>'],
 ['8b457a','411b49','<path fill="none" stroke="white" stroke-width="8" d="M34 42V30A16 16 0 0 1 66 30V42"/><rect x="17" y="33" width="66" height="52" rx="8" fill="white"/><path d="M26 57L50 45L74 57L50 69Z" fill="#267ad1"/>'],
 ['2767c5','102953','<rect x="21" y="13" width="58" height="73" rx="6" fill="white"/><path stroke="#28374b" stroke-width="10" d="M29 32H71M29 53H45M29 71H45"/><path fill="#e78518" d="M52 48H72V76H52Z"/>'],
 ['4677c9','16284c','<rect x="18" y="17" width="57" height="67" rx="7" fill="white"/><path d="M28 33H58M28 48H42" stroke="#72849e" stroke-width="8"/><circle cx="60" cy="60" r="17" fill="#b9e5ff" stroke="#1561b5" stroke-width="8"/><path d="M72 72L85 85" stroke="#1561b5" stroke-width="10"/>'],
 ['466092','122442','<path fill="none" stroke="#e3efff" stroke-width="8" d="M18 32L66 32V80H18ZM18 32L34 16H82V64L66 80M66 32L82 16M34 16V64L18 80M34 64H82"/>'],
 ['558ed2','1d3259','<rect x="16" y="15" width="60" height="70" rx="8" fill="white"/><path d="M25 32H60M25 48H44" stroke="#7185a6" stroke-width="7"/><path d="M42 79L84 32" stroke="#de8312" stroke-width="15"/>']
];
function app(i){
 const [a,b,mark]=compactApps[i];
 return gradient('app'+i,[a,b])+'<rect width="100" height="100" fill="url(#app'+i+')"/>'+mark;
}
sheet('24-apps',app,true,2);

// Named folders, in the same order as sheet 25 in the manifest.
marks.push(
'M31 36L46 50L31 64M52 65H68M22 44Q11 24 37 23Q48 8 64 24Q87 24 79 47Q93 67 68 75Q55 92 40 77Q14 81 18 57Z',
'M20 49A30 30 0 1 1 28 72M18 31V50H36M50 34V52L62 60',
'M21 48A29 29 0 1 1 29 71M19 31V49H35M50 43a9 9 0 1 0 .1 0M50 38V42M50 62V66M36 52H40M60 52H64',
'M33 22H67V32M22 34H77V79H22ZM43 47L34 56L43 65M56 47L65 56L56 65',
'M12 42H21M6 53H17M55 39A16 16 0 1 0 55 51H43M74 41a10 11 0 1 0 .1 0',
'M35 32Q50 24 65 32L75 29L83 53L68 59L65 70Q50 80 35 70L32 59L17 53L25 29ZM39 47h1M60 47h1M46 60H54L50 64Z',
'M18 52H33L42 30L55 73L65 45L71 52H82',
'M31 39V24H69V39M31 64H20V40H80V64H69M32 55H68V77H32Z',
'M15 42L50 26L85 42L50 58ZM29 51V68Q50 80 71 68V51M84 42V65',
'M28 74Q28 60 50 60T72 74M50 49a12 12 0 1 0-.1 0',
'M38 24H62M43 25V44L23 73Q22 78 30 78H70Q78 78 77 73L57 44V25M35 59H65',
'M21 28H79V43H21ZM26 44V76H74V44M43 55H57',
'M25 38H75V76H25ZM32 38V26H68V38M39 54H61',
'M17 41L32 25H68L83 41L50 77ZM17 41H83M39 41L50 77L61 41',
'M25 26H75V76H25ZM37 39L49 51L37 63M56 64H65',
'M28 30H72V72H28ZM40 20V30M60 20V30M28 44H72M41 57H59'
);
for(const tiny of [false,true])sheet('25-workspaces',(i,t)=>folder(i+16,t),tiny);

// Pictures: camera, screen capture, staging layers, desktop wallpaper.
marks.push(
'M19 39H34L40 29H60L66 39H81V75H19ZM62 56A12 12 0 1 1 38 56A12 12 0 1 1 62 56Z',
'M19 43V28H34M66 28H81V43M81 59V74H66M34 74H19V59M37 43H63V59H37Z',
'M17 39L50 24L83 39L50 54ZM20 52L50 66L80 52M20 65L50 79L80 65',
'M17 29H83V67H17ZM18 61L38 42L55 58L65 49L82 64M65 39h.5M38 78H62M50 68V77'
);
for(const tiny of [false,true])sheet('26-pictures',(i,t)=>folder(i+32,t),tiny,1);

// Videos: remote sessions, video camera and recordings.
marks.push(
'M15 51L39 27L63 51L39 75ZM61 28L84 51L61 74',
'M18 33H59V70H18ZM59 46L82 33V70L59 57Z',
'M77 51A27 27 0 1 1 23 51A27 27 0 1 1 77 51ZM58 51A8 8 0 1 1 42 51A8 8 0 1 1 58 51ZM45 50H55M45 52H55'
);
for(const tiny of [false,true])sheet('27-videos',(i,t)=>folder(i+36,t),tiny,1,3);

// Application folders. Keep the standard tab and vary only the inset mark.
function radial(count, ray) {
 return Array.from({length:count}, (_,i) => {
  const a=i*2*Math.PI/count;
  return ray((x,y)=>[50+x*Math.cos(a)-y*Math.sin(a),51+x*Math.sin(a)+y*Math.cos(a)].map(Math.round).join(' '));
 }).join('');
}
const burst=n=>radial(n,p=>'M50 51L'+p(32,0));
const knot=radial(6,p=>"M"+p(12,-7)+"L"+p(12,15)+"Q"+p(12,35)+" "+p(-7,30)+"L"+p(-18,23));
marks.push(
burst(12),
'M20 79L32 56L59 29L72 42L45 69ZM59 29Q75 13 82 25Q88 34 72 42M35 56L44 65M52 38L39 37L24 52L37 53',
knot,
'M50 17Q54 46 84 51Q54 55 50 85Q46 55 16 51Q46 46 50 17Z',
'M50 18L79 35V67L50 84L21 67V35ZM21 35L50 52L79 35M50 52V84M50 52L34 36',
'M20 35L27 30L67 60V24L79 30V72L67 78V42L27 72L20 67L67 24M20 35L67 78',
'M32 76V67Q14 56 24 38L23 25L38 31Q50 27 62 31L77 25L76 38Q86 56 67 67V76M32 69Q19 73 14 63M43 66H57',
'M15 51H71L83 42Q75 74 45 74Q21 74 15 51ZM27 41H29M42 41H44M57 41H59M42 28H44',
'M21 21H79V81H21ZM46 34V49Q46 60 34 56M54 34H68M61 34V55M33 69H48',
'M25 54A25 25 0 0 1 75 54M34 34L27 23M66 34L73 23M39 45H40M60 45H61M31 76L50 54L69 76M39 67H61',
'M21 70V30H35Q51 30 51 43T35 56H21M79 36Q58 20 58 51T79 66',
'M23 31H43M33 31V71M23 71H43M69 31V60Q69 78 51 69M57 31H79',
'M43 22L65 18L79 52L58 83L27 72L21 53ZM43 22L41 53L58 83M41 53L65 18',
'M22 26L68 21L79 31V76L34 81L22 69ZM22 26L34 36L79 31M34 36V81M45 66V46L67 64V43',
'M26 28H74L26 74H74M34 51H66',
'M20 28V75H33V28ZM37 23H50V75H37ZM56 33L68 29L82 71L70 75Z',
'M15 49L83 23L68 79L44 62L34 71L32 56ZM32 56L67 35L44 62',
'M34 66L29 73L15 66Q16 44 28 31L39 28M61 28L72 31Q84 44 85 66L71 73L66 66M28 60Q50 73 72 60M38 49H39M61 49H62M32 36Q50 31 68 36',
'M18 33H50Q60 33 60 44V69H30Q18 69 18 57ZM60 46L81 34V68L60 56',
'M15 53L36 63M42 53L54 36M49 63L68 50M79 37A14 14 0 1 1 51 37A14 14 0 1 1 79 37ZM51 65A11 11 0 1 1 29 65A11 11 0 1 1 51 65Z',
'M16 35L33 24L50 35L67 24L84 35L67 46L84 57L67 68L50 57L33 68L16 57L33 46ZM33 46L50 35L67 46L50 57ZM40 73L50 80L60 73',
'M65 51A15 15 0 1 1 35 51A15 15 0 1 1 65 51ZM35 51H28M65 51H72M28 51A8 8 0 1 1 12 51A8 8 0 1 1 28 51M88 51A8 8 0 1 1 72 51A8 8 0 1 1 88 51',
'M26 69A13 13 0 0 1 22 44Q27 34 39 38Q56 14 72 44A13 13 0 0 1 75 69ZM22 44Q38 39 53 54Q63 43 72 44',
'M15 60L38 22H61L85 61L73 79H27ZM38 22L61 61H85M15 60H61M27 79L50 41'
);
function applicationFolder(i,tiny) {
 const index=39+i;
 if(i===0 && tiny) return folder(index,tiny,burst(8));
 return folder(index,tiny);
}
for(const tiny of [false,true])sheet('28-app-folders',applicationFolder,tiny,6);
