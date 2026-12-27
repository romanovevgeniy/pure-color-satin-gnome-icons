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
 const k=i>=52?2:i>=47?6:i>=42?0:i<4||i===24||i===28?0:i<8?1:i<12?2:i<14?3:i<16?4:i>=25&&i<28?6:5;
 const word=tiny?['P','W','X','P','Z','R','T','7','P','J','S','W','♪','♪','▶','▶','Go','Py','JS','Rs','DB','{}','Y','T','M','R','D','A','T','>_','TS','#','Mo','Su','D','Y','E','G','H','X','I','C','L','U','P','K','C','IS','Im','Q','F','R','Ps','Ai','B','X'][i]:tag;
 return '<path d="'+shape+'" fill="url(#paper)" stroke="#8997ae" stroke-width="1.4"/><path d="M60 6L86 32H67Q60 32 60 25Z" fill="url(#fold)"/>'+
 (tiny?'':'<path d="'+glyph[k]+'" stroke="'+c+'" fill="none" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')+
 '<rect x="9" y="'+(tiny?32:54)+'" width="82" height="'+(tiny?56:34)+'" rx="6" fill="'+c+'"/><text x="50" y="'+(tiny?75:79)+'" fill="white" text-anchor="middle" font-family="Noto Sans" font-weight="900" font-size="'+(tiny?(word.length===1?45:36):tag.length===4?22:25)+'">'+word+'</text>';
}
function sheet(name,fn,tiny,rows=4,cols=4){
 const unit=tiny?96:384;
 let svg='<svg xmlns="http://www.w3.org/2000/svg" width="'+cols*unit+'" height="'+rows*unit+'" viewBox="0 0 '+(100*cols)+' '+(100*rows)+'"><defs>'+
 gradient('ocean',['75e4ef','368be1','2841a1'])+gradient('graphite',['7388a4','43516b','1e2a40'])+gradient('tab',['5585ce','163f84'])+gradient('face',['88c7ff','62a7f5','4382e0'])+gradient('paper',['ffffff','edf2fb','c6d3e6'])+gradient('fold',['d0dcee','97abc8'])+'</defs>';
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

// System directories and development folders in manifest order.
const db='M24 35C24 19 76 19 76 35S24 51 24 35V68C24 84 76 84 76 68V35M24 51C24 67 76 67 76 51';
const gear='M62 51A12 12 0 1 0 38 51A12 12 0 1 0 62 51M73 51A23 23 0 1 0 27 51A23 23 0 1 0 73 51'+radial(8,p=>'M'+p(24,0)+'L'+p(30,0));
const startSystem=marks.length;
marks.push(
gear,
'M18 49L50 23L82 49M26 44V76H74V44M43 76V55H57V76',
'M22 60V75H78V60M50 61V23M32 41L50 23L68 41',
'M22 32H78V73H22ZM36 32V23H64V32M22 49H78M43 49V56H57V49',
db,
'M24 23H76M24 79H76M31 23V34L69 68V79M69 23V34L31 68V79',
'M28 29H72V73H28ZM41 42H59V60H41Z'+radial(4,p=>[-12,0,12].map(y=>'M'+p(22,y)+'L'+p(31,y)).join('')),
'M50 20L78 35V66L50 82L22 66V35ZM22 35L50 50L78 35M50 50V82',
'M19 59L30 30H70L81 59V73H19ZM19 56H81M63 65H67',
'M50 20L76 30V47Q76 68 50 82Q24 68 24 47V30ZM39 49L47 57L63 40',
'M22 31H36M50 31H78M22 51H56M70 51H78M22 71H31M45 71H78M43 24V38M63 44V58M38 64V78',
'M47 43A14 14 0 1 1 19 43A14 14 0 1 1 47 43M43 53L69 79M56 66L65 57M65 74L73 66',
'M61 37A11 11 0 1 1 39 37A11 11 0 1 1 61 37M27 75Q27 54 50 54Q73 54 73 75Z',
'M75 38A27 27 0 0 0 24 48M74 23V39H58M25 64A27 27 0 0 0 76 54M26 79V63H42',
'M25 30L46 51L25 72M51 72H77',
'M20 23H39M20 23V79H39M80 23H61M80 23V79H61M41 42H59V60H41Z',
'M21 37H79V76H21ZM19 24H81V37H19ZM42 51H58',
'M31 36L16 51L31 66M69 36L84 51L69 66M58 26L42 76',
'M20 33H74M61 21L74 33L61 45M80 68H26M39 56L26 68L39 80',
'M20 29H80M20 73H80M16 51H38M62 51H84M38 40H62V62H38Z',
'M23 23H44V44H23ZM56 23H77V44H56ZM23 56H44V77H23ZM56 56H77V77H56Z',
'M30 36V66M30 36A7 7 0 1 0 29.9 36M30 80A7 7 0 1 0 29.9 80M70 36A7 7 0 1 0 69.9 36M70 36Q70 55 30 55',
'M50 25L77 39V65L50 79L23 65V39ZM43 41L61 52L43 63Z',
'M20 66H35V51H51V36H68M56 24H78V46M52 50L78 24',
db+'M47 33H53',
'M42 64L31 53Q46 24 76 23Q76 53 48 69ZM31 53L20 52L30 40H39M48 69L49 80L61 68V60M31 67L20 78M60 39H61',
'M21 33H79M21 69H79M39 24V42M62 60V78',
'M18 52L41 74L81 29',
'M49 35Q34 25 17 30V72Q33 67 49 77Q66 67 82 72V30Q66 25 49 35V77',
'M18 72L40 47L54 61L67 49L82 72ZM69 33A7 7 0 1 1 55 33A7 7 0 1 1 69 33',
'M50 20L78 36V66L50 82L22 66V36ZM50 37V65M38 65V37L62 65V37',
'M20 29H80V73H20ZM20 41H80M42 55H58V62H42Z',
'M26 22L62 22L76 36L63 49L49 35L26 35ZM46 39L29 73L41 80L58 47',
'M22 47V76H78V47M50 60V21M33 38L50 21L67 38',
'M21 31H79V72H21ZM32 43L43 52L32 61M53 62H67',
'M20 26H34V75H20ZM40 26H54V75H40ZM59 30L72 26L83 71L70 75Z'
);
colors.push('00849d','24758e','146fc3','326eaa','317658','b54e36','d44e28','7749ab',
 '65648d','4a6577','526c96','325189','14796e','985925','287954','5a5993',
 '436283','823b8c','2375b7','316e91','195897','a44a12','be581e','6f5c48');
for(const tiny of [false,true]){
 sheet('29-system',(i,t)=>folder(startSystem+i,t),tiny);
 sheet('30-projects',(i,t)=>folder(startSystem+16+i,t),tiny,5);
 sheet('32-more-formats',(i,t)=>file(32+i,t),tiny,6);
}

// Transparent device silhouettes with shared metal, graphite and screen gradients.
function device(i,tiny){
 const metal='url(#paper)', dark='#243348', graphite='url(#graphite)', blue='url(#ocean)', led='#4ee6be';
 const rect=(x,y,w,h,r,f)=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="'+r+'" fill="'+f+'"/>';
 const dot=(x,y,r,f)=>'<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+f+'"/>';
 const line=(d,c,w=5)=>'<path d="'+d+'" fill="none" stroke="'+c+'" stroke-width="'+w+'" stroke-linecap="round" stroke-linejoin="round"/>';
 const path=(d,c)=>'<path d="'+d+'" fill="'+c+'"/>';
 const panel=(x,y,w,h,r,f)=>rect(x,y+3,w,h,r,dark)+rect(x,y,w,h,r,f);
 const edge=(x,y,w,h,r)=>rect(x-1,y-1,w+2,h+2,r+1,'#8492a8')+panel(x,y,w,h,r,metal);
 const chip=rect(28,35,44,31,5,dark)+line('M35 27V33M50 27V33M65 27V33M35 68V74M50 68V74M65 68V74','#d4a145',6);
 const screen=(x,y,w,h)=>rect(x-1,y-1,w+2,h+2,8,'#8494ae')+panel(x,y,w,h,7,graphite)+rect(x+5,y+5,w-10,h-10,3,blue);
 const speaker=x=>panel(x,15,37,69,7,graphite)+dot(x+18.5,32,7,dark)+dot(x+18.5,32,4,'#e8efff')+dot(x+18.5,60,15,dark)+dot(x+18.5,60,11,'#8faccf')+dot(x+18.5,60,6,dark);
 switch(i){
 case 0:return edge(17,9,66,79,10)+dot(50,44,26,graphite)+dot(50,44,18,metal)+dot(50,44,7,dark)+line('M70 75L52 49',dark,6)+dot(70,75,7,'#526482');
 case 1:return panel(16,11,68,75,9,graphite)+rect(23,19,54,62,6,blue)+chip+(tiny?'':'<text x="50" y="56" font-family="Noto Sans" font-weight="900" font-size="16" text-anchor="middle" fill="white">SSD</text>');
 case 2:return edge(33,6,34,33,2)+rect(39,14,7,10,1,dark)+rect(54,14,7,10,1,dark)+panel(23,32,54,58,10,blue)+line('M42 77H58','white',6);
 case 3:return edge(18,13,64,70,11)+rect(23,18,54,60,8,graphite)+rect(32,63,36,7,3,dark)+dot(66,30,4,led);
 case 4:case 5:return path(i===4?'M19 9H64L81 26V91H19V43H24V32H19Z':'M28 11H74V89H26V52L36 43V33H28Z',graphite)+rect(i===4?25:40,21,i===4?37:27,15,2,'#f1bb48')+rect(i===4?24:33,50,i===4?52:35,32,3,i===4?blue:'#da5544')+line('M43 65H59','white',4);
 case 6:case 7:{const x=i===6?25:15;return screen(x,6,100-2*x,85)+rect(42,12,16,5,2,dark)+line('M42 84H58','#f0f6ff',3);}
 case 8:return line('M16 63V46A34 34 0 0 1 84 46V63','#7686a3',12)+line('M16 57V46A34 34 0 0 1 84 46V57',dark,tiny?3:6)+panel(9,49,25,37,9,graphite)+panel(66,49,25,37,9,graphite)+rect(28,51,9,34,4,blue)+rect(63,51,9,34,4,blue);
 case 9:return speaker(10)+speaker(53);
 case 10:return rect(43,65,14,19,2,graphite)+panel(27,81,46,6,3,metal)+screen(6,13,88,55);
 case 11:return edge(24,9,52,43,3)+panel(9,32,82,39,8,graphite)+dot(79,43,4,led)+rect(18,54,64,11,3,dark)+edge(24,59,52,28,2)+line('M34 69H66M34 77H58','#5083b5',4);
 case 12:return [12,39,66].map(y=>panel(12,y,76,21,5,graphite)+dot(74,y+10,4,led)+line('M23 '+(y+10)+'h24','#a0b4c8',4)).join('');
 case 13:return panel(19,6,62,85,28,blue)+line('M33 32L67 66L48 80V19L67 33L33 67','white',7);
 case 14:return screen(13,15,74,52)+path('M13 68H87L96 82H4Z',metal)+line('M7 83H93','#6c829a',5)+line('M43 79H57','#8b99af',3);
 case 15:return dot(50,52,41,'#7283a7')+dot(50,50,40,metal)+path('M50 50L67 14Q80 20 86 34ZM50 50L33 86Q20 80 14 66Z',blue)+dot(50,50,15,'#8595b9')+dot(50,50,9,dark);
 }
}
for(const tiny of [false,true])sheet('31-devices',device,tiny);
