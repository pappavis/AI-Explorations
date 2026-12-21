class StormWorld {
  constructor(seed=20261221,difficulty=2){this.seed=seed>>>0;this.difficulty=difficulty;this.reset();}
  random(){this.seed=(Math.imul(1664525,this.seed)+1013904223)>>>0;return this.seed/4294967296;}
  reset(){this.tick=0;this.sector=1;this.sectorTick=0;this.state='intro';this.score=0;this.player={x:180,y:405,hp:3,shield:0,inv:0,spread:0,rapid:0};this.bullets=[];this.enemies=[];this.particles=[];this.nextId=1;this.bossSpawned=false;this.upgrades=[];this.fireCooldown=0;this.events=[];}
  spawnEnemy(x,y,hp=2,kind='scout',module=''){this.enemies.push({id:this.nextId++,x,y,hp,kind,module,age:0,dead:false});}
  spawnWave(group){let count=group===0?3:4;for(let i=0;i<4;i++)for(let j=0;j<count;j++)this.spawnEnemy(35+j*(count===3?42:32)+i*46,-25-i*26,2,group===0?'scout':'fighter');}
  boss(){this.bossSpawned=true;this.spawnEnemy(180,-80,Math.min(84,34+4*(this.sector-1)),'core');this.spawnEnemy(122,-80,8,'turret','left');this.spawnEnemy(238,-80,8,'turret','right');}
  fireEnemy(e,angle){const speed=1.65+Math.min(this.sector*.035,.65);this.bullets.push({id:this.nextId++,x:e.x,y:e.y+9,vx:Math.sin(angle)*speed,vy:Math.cos(angle)*speed,team:'enemy'});}
  kill(e){if(e.dead)return;e.dead=true;this.score+=e.kind==='core'?2500:e.kind==='turret'?500:100;this.events.push({type:'kill',kind:e.kind,x:e.x,y:e.y});if(e.kind==='core'){this.enemies.forEach(other=>{if(other.kind==='turret')other.dead=true;});this.bullets=this.bullets.filter(b=>b.team!=='enemy');this.state='upgrade';this.upgrades=['Spreivuur','Vinniger vuur','Herstel + skild'];this.events.push({type:'upgrade'});}}
  choose(n){if(this.state!=='upgrade'||n<0||n>2)return false;const p=this.player;if(n===0){if(p.spread<3)p.spread++;else this.score+=500;}if(n===1){if(p.rapid<3)p.rapid++;else this.score+=500;}if(n===2){p.hp=Math.min(3,p.hp+1);p.shield++;}this.sector++;this.sectorTick=0;this.bossSpawned=false;this.enemies=[];this.bullets=[];p.inv=90;this.state='play';this.upgrades=[];return true;}
  step(input={}){this.events=[];if(this.state!=='play')return;this.tick++;this.sectorTick++;const p=this.player;if(p.inv>0)p.inv--;let dx=(input.right?1:0)-(input.left?1:0),dy=(input.down?1:0)-(input.up?1:0);let length=Math.hypot(dx,dy)||1;const speed=3.7;p.x=Math.max(15,Math.min(345,p.x+dx/length*speed));p.y=Math.max(22,Math.min(458,p.y+dy/length*speed));
    if(this.sectorTick===1)this.spawnWave(0);if(this.sectorTick===481)this.spawnWave(1);if(this.sectorTick===1320&&!this.bossSpawned)this.boss();
    this.fireCooldown=Math.max(0,this.fireCooldown-1);if(input.fire&&this.fireCooldown===0){let offsets=[0];for(let i=1;i<=p.spread;i++)offsets.push(-i*9,i*9);for(let offset of offsets)this.bullets.push({id:this.nextId++,x:p.x+offset,y:p.y-13,vx:offset*.013,vy:-8,team:'player'});this.fireCooldown=Math.max(3,7-p.rapid);}
    for(const e of this.enemies){if(e.dead)continue;e.age++;if(e.kind==='core'||e.kind==='turret'){e.y=Math.min(e.kind==='core'?70:88,e.y+1.5);}else{e.y+=.56+Math.min(.35,this.sector*.01);e.x+=Math.sin(e.age*.022+e.id)*.35;}
      if(e.kind==='scout'||e.kind==='fighter'){if([58,114,170].includes(e.age)){let a=e.kind==='scout'?Math.atan2(p.x-e.x,p.y-e.y):0;for(let off of (e.kind==='fighter'?[-.3,0,.3]:[0]))this.fireEnemy(e,a+off);}}
      if((e.kind==='core'||e.kind==='turret')&&e.age>80&&e.age%75===0){for(let a of [-.45,-.22,0,.22,.45])this.fireEnemy(e,a);}}
    for(const b of this.bullets){b.x+=b.vx;b.y+=b.vy;if(b.team==='player'){for(const e of this.enemies){if(e.dead)continue;const radius=e.kind==='core'?25:e.kind==='turret'?16:13;if(Math.hypot(b.x-e.x,b.y-e.y)<radius){e.hp--;b.dead=true;if(e.hp<=0)this.kill(e);break;}}}else if(p.inv===0&&Math.hypot(b.x-p.x,b.y-p.y)<7){b.dead=true;if(p.shield>0)p.shield--;else p.hp--;p.inv=105;this.events.push({type:'hit'});if(p.hp<=0){this.state='end';this.events.push({type:'end'});}}}
    this.enemies=this.enemies.filter(e=>!e.dead&&e.y<510);this.bullets=this.bullets.filter(b=>!b.dead&&b.x>-20&&b.x<380&&b.y>-30&&b.y<510);
  }
}
