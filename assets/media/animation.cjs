module.exports=t=>{
 const {sin,cos,PI}=Math,u=t%1,p=u*2*PI
 const [dark,red,gold,ivory]=module.exports.colors
 const many=(n,fn)=>Array.from({length:n},(_,i)=>fn(i)).join('')
 const G=(id,c,attr='x2="0" y2="1"')=>`<linearGradient id="${id}" ${attr}>${c.split(' ').map((s,i,a)=>`<stop offset="${i/(a.length-1)}" stop-color="${s}"/>`).join('')}</linearGradient>`
 const P=(d,c,o=1)=>`<path d="${d}" fill="${c}" opacity="${o}"/>`
 const O=(r,c,o=1)=>`<circle r="${r}" fill="${c}" opacity="${o}"/>`
 const frame=(w,c,y=360)=>`<rect x="${640-w}" y="${y-w-65}" width="${w*2}" height="${w*2+130}" rx="${w}" ry="${w*.86}" fill="${c}"/>`
 const cloud=(y,z,c,cap)=>`<g transform="translate(${337-340*z*u} ${y}) scale(${z})">${many(Math.ceil(585/(340*z)+u),i=>`<g transform="translate(${340*i} 0)"><path fill="${c}" stroke="${cap}" stroke-width="5" d="M-5 0Q7 -16 26 -18Q36 -62 79 -57Q107 -104 156 -97Q205 -91 209 -41Q247 -54 266 -19Q287 -25 299 -10Q325 -17 345 -5V300H-5"/>${P('M39 -36Q62 -49 88 -35Q120 -90 177 -72Q157 -95 110 -83Q89 -77 79 -57Q56 -58 39 -36',cap,.74)}</g>`)}</g>`
 return `<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1280 720">
 <defs>
 ${G('wall','#0a263b #23556c #466c7a #c5816f #1e3249')}
 ${G('rim','#85b2b4 #2d5371 #0e2945 #0e223c')}
 ${G('well','#081727 #243754 #c97862 #ffb057 #ffecad')}
 ${G('sky','#266089 #69bec2 #ffcb82 #ff7b48 #e64c49 #892f51')}
 ${G('metal','#fffad3 #ffd08d #d7715f #533655')}
 ${G('seat','#295475 #132c47 #081729')}
 ${G('cloth','#41647c #8db4b1 #ffd291','x2="1" y2=".3"')}
 <pattern id="dots" width="12" height="12" patternUnits="userSpaceOnUse"><path d="M1 0l2 3 -2 2M7 6l2 3 -2 2" fill="#86cace" opacity=".23"/></pattern>
 <clipPath id="window">${frame(229,dark)}</clipPath>
 </defs>
 <rect width="1280" height="720" fill="url(#wall)"/>
 ${P('M450 310L0 250V690L550 570 M800 370L1280 325V690L758 627',gold,.23+.06*sin(p))}
 ${many(2,i=>`<g transform="translate(${i*1280}) scale(${1-2*i} 1)">${P('M0 0H224Q310 381 227 720H0',dark,.45)}<path d="M228 0Q314 381 231 720" stroke="#99b7b2" stroke-width="3" opacity=".5" fill="none"/></g>`)}
 <g fill="${ivory}">${many(21,i=>`<circle cx="${956+(i*113)%320+8*cos(p+i)}" cy="${390+(i*183)%235+17*sin(p+i)}" r="${.7+i%4*.55}" opacity="${.34+.31*sin(i*1.1+p)}"/>`)}</g>
 ${frame(278,dark,368)}${frame(277,'url(#rim)')}${frame(267,'url(#well)')}${frame(239,gold,364)}${frame(239,dark)}
 <g clip-path="url(#window)">
 <g transform="rotate(${3.8*sin(p)} 640 365) translate(0 ${10*sin(2*p)})">
 <rect x="300" width="680" height="661" fill="url(#sky)"/>
 <g transform="translate(${552+10*cos(p)} ${261+10*sin(p)})">
 ${O(139,gold,.12)}${O(108,gold,.28)}${O(84,ivory,.23)}${O(73,'#fffdd1')}</g>
 ${many(15,i=>`<ellipse cx="${(193*i-44*sin(p+i/4)+850)%850+205}" cy="${157+i*13}" rx="${17+(i*79)%112}" ry="${1+i%4}" fill="${i%2?ivory:gold}" opacity=".57"/>`)}
 ${cloud(419,.48,'#fc9759','#ffda86')}
 ${cloud(491,.85,'#ed5f50','#ffbd76')}
 ${cloud(601,1.3,'#a33957','#f88362')}
 ${cloud(740,1.8,'#562e52','#ce5262')}
 </g>
 <g transform="rotate(${1.4*sin(2*p)+1.2*sin(p)} 400 410)">
 ${P('M362 399L738 313Q767 304 780 263L808 191L830 187L796 322L367 540',dark)}
 ${P('M723 320Q754 314 775 265L807 190L829 187L793 318',red)}
 ${P('M722 316Q754 310 775 265L807 190L810 190L781 269Q765 314 743 316',ivory)}
 ${P('M765 303L806 274L809 261L775 285Z M751 315L802 291L805 281Z',gold)}
 ${P('M361 394L745 311L794 316L361 533','url(#metal)')}
 ${P('M361 394L745 311L794 316L734 316L361 413',ivory)}
 ${P('M361 468L744 318L755 319L361 490 M560 427L777 319L769 318',dark,.55)}
 ${P('M361 497L744 325L753 325L361 511 M527 419L498 373L538 364L549 410',ivory,.33)}
 <path d="M449 386l27 87 M562 369l18 52 M658 338l17 35 M418 447L736 316" fill="none" stroke="#5d3540" opacity=".62" stroke-width="2"/>
 <g transform="translate(807 191)">${O(18,ivory,Math.pow(cos(2*p),20)*.4)}${O(4,ivory)}</g>
 </g>
 ${P('M390 301L650 20H740L395 413M395 451L761 24H782L390 500',ivory,.1)}
 ${P('M396 150Q640 72 884 150V0H396',dark,.4)}
 ${P('M396 143Q640 65 884 143V0H396','url(#rim)')}
 <rect x="581" y="81" width="118" height="15" rx="8" fill="${dark}"/>
 </g>
 <g transform="translate(${6*sin(p)} 0)">
 ${P('M-16 171Q153 163 212 219Q252 246 253 324L303 720H-16',gold)}
 ${P('M-16 171Q143 163 208 222Q244 246 248 324L287 720H-16','url(#seat)')}
 ${P('M-16 174Q166 179 178 324L218 720H-16','url(#dots)')}
 <path fill="none" stroke="#638791" stroke-width="4" d="M71 196Q170 209 188 330L231 721"/>
 ${P('M-20 177Q136 162 188 214Q136 200 142 288L153 424Q87 447 -20 431','url(#cloth)')}
 ${P('M-20 420Q77 434 152 414V417Q85 437 -20 423',dark,.56)}
 </g>
 </svg>`
}
module.exports.colors=['#0a1c33','#eb3635','#ffae52','#fff1be']
module.exports.alt='Beyond a rounded cabin window, a red-tipped wing banks above rolling coral clouds beside the setting sun.'
