"""스토어 글 5개 언어. 글자 수를 재고 store/*.md 로 저장. 쓰는 법: python3 tools/store.py"""
import os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','store')
L={}
L['ko']=dict(h=('이름 (30자 안)','부제 (30자 안)','짧은 소개 (80자 안)','긴 소개','검색어 (100자 안)','나이 등급 답','개인정보 질문 답'),
n='SAUCER STREET 우리동네 외계경보',s='우리 동네에 비행접시가 내려왔다',b='실제 지도로 만든 내 동네에서 외계체를 돌려보내는 세로형 3D 방어 액션.',
d='''익숙한 골목, 낯선 불빛.
어느 밤 우리 동네 하늘에 비행접시가 내려왔어요. 방위대원이 되어 골목을 지키고, 상가에서 물자를 찾아 기지로 무사히 돌아오세요.

■ 진짜 우리 동네에서
현재 위치를 누르거나 동네 이름을 검색하면, 그 동네의 도로와 건물 모양으로 게임 지도를 만들어요. 실제로 걸어갈 필요는 없어요.

■ 한 손으로 하는 세로 전투
움직이고, 쏘고, 굴러서 피하세요. 가까운 적을 스스로 쏘는 자동 사격도 켤 수 있어요.

■ 모두 다른 외계체
걷는 무리, 빠른 무리, 기는 무리, 덩치 큰 무리에 중간 보스와 최종 보스까지. 공격하기 전에 바닥에 분홍 표시가 나와요.

■ 내려앉은 비행접시에 타기
연료를 넣으면 하늘에서 골목을 지킬 수 있어요.

■ 챙기고, 만들고, 강하게
펄스·이온·광탄·레일 무기를 개조하고, 가방과 보호조끼를 강화하세요.

■ 알아 두세요
· 회원 가입이 없고, 기록은 내 휴대폰에만 저장돼요.
· 지금 버전에는 결제와 광고가 없어요.
· 번쩍이는 장면이 있어요. 불편하면 바로 쉬어 주세요.
· 걷거나 운전하면서 화면을 보지 마세요.
· 지도와 날씨를 받으려면 인터넷이 필요해요.

지도: OpenFreeMap © OpenMapTiles, 데이터 © OpenStreetMap 기여자. 날씨: MET Norway (CC BY 4.0).
문의: ssmjywyj@gmail.com''',
k='외계인,침공,비행접시,UFO,동네,지도,방어,액션,슈팅,3D,세로,한손,골목,보스,수집',
a=['만화·판타지 폭력: 자주 있음 (외계체를 빛나는 무기로 물리침. 피, 절단, 시체 묘사는 없고 빛 가루로 표현)','사실적인 폭력, 오래 이어지는 잔인한 폭력: 없음','공포 표현: 가벼움 (놀라게 하는 외계 생물)','성적 표현, 노출, 욕설: 없음','술, 담배, 약물: 없음 (회복 키트와 정화제는 게임 속 치료 물건)','도박, 돈을 내는 확률 뽑기: 없음','이용자끼리 대화하거나 글·이름을 보여 주는 기능: 없음 (별명은 내 휴대폰에만 보임)','위치: 원할 때만 사용, 다른 이용자에게 보이지 않음','번쩍이는 장면: 있음','최종 등급은 스토어 질문지에 답한 뒤 스토어와 등급 기관이 정해요. 여기에 적은 답은 미리 적어 둔 것이에요.'],
p=['운영자가 모으는 정보: 없음 (운영자 서버가 없음)','위치: 선택. 약 100m로 줄인 좌표를 동네 이름 찾기(Nominatim)에, 약 1km로 줄인 좌표를 날씨(MET Norway)에 보냄. 지도 조각 번호(약 2km)를 OpenFreeMap에 보냄','검색한 동네 이름: Nominatim, 답이 없으면 komoot Photon에 보냄','광고 추적, 광고 식별자: 쓰지 않음','정보 판매: 없음','보내는 동안 암호화: 예 (HTTPS)','지우는 방법: 브라우저에서 사이트 데이터 지우기 (앱으로 낼 때는 앱 지우기)','어린이 대상: 아님','외부로 보내는 것이 있으므로 스토어 질문지에서 위치와 검색어를 "앱 기능에 사용"으로 답할지 제출 전에 그때의 스토어 기준으로 다시 확인해야 해요.'])
L['en']=dict(h=('Name (max 30)','Subtitle (max 30)','Short description (max 80)','Full description','Keywords (max 100)','Age rating answers','Privacy answers'),
n='SAUCER STREET: Town Alert',s='Saucers land in your town',b='Defend a 3D version of your own neighborhood from visitors in flying saucers.',
d='''Familiar alleys. Strange lights.
One night, saucers came down over your neighborhood. Join the defenders, guard the alleys, search the shops for supplies and get back to base safely.

■ Your real neighborhood
Tap your current location or search for a town, and the game builds its map from real roads and building shapes. You never need to walk there.

■ Portrait action for one hand
Move, shoot and roll out of the way. You can also turn on auto-fire for nearby enemies.

■ Invaders of every shape
Walkers, runners, crawlers and brutes, plus mini-bosses and final bosses. Pink marks on the ground warn you before a big attack.

■ Ride a landed saucer
Fuel it up and guard the streets from above.

■ Find, craft, upgrade
Tune pulse, ion, light and rail weapons, and improve your backpack and vest.

■ Good to know
· No sign-up. Your progress stays on your phone.
· This version has no purchases and no ads.
· The game has flashing scenes. Please stop if you feel unwell.
· Do not look at the screen while walking or driving.
· An internet connection is needed for maps and weather.

Maps: OpenFreeMap © OpenMapTiles, data © OpenStreetMap contributors. Weather: MET Norway (CC BY 4.0).
Contact: ssmjywyj@gmail.com''',
k='alien,invasion,ufo,saucer,town,map,defense,action,shooter,3d,portrait,one hand,boss,loot,street',
a=['Cartoon or fantasy violence: frequent (alien creatures are repelled with glowing weapons; no blood, no dismemberment, only light dust)','Realistic violence, prolonged graphic violence: none','Horror or fear themes: mild (surprising alien creatures)','Sexual content, nudity, profanity: none','Alcohol, tobacco, drugs: none (recovery kits and purifiers are in-game healing items)','Gambling, paid random items: none','User chat or user content shown to others: none (nicknames stay on your phone)','Location: optional, never shown to other users','Flashing scenes: yes','The final rating is set by the store and rating bodies after the questionnaire. These are prepared answers only.'],
p=['Data collected by the operator: none (there is no operator server)','Location: optional. Coordinates rounded to about 100 m go to Nominatim for place names, and to about 1 km go to MET Norway for weather. Map tile numbers (about 2 km) go to OpenFreeMap','Town names you search: sent to Nominatim, or to komoot Photon if it does not answer','Ad tracking or advertising ID: not used','Selling data: no','Encrypted in transit: yes (HTTPS)','How to delete: clear site data in the browser (or delete the app, if released as an app)','Directed to children: no','Because some data is sent to outside services, check the current store rules before submitting and decide how to declare location and search terms as "app functionality".'])
L['ja']=dict(h=('名前 (30字以内)','サブタイトル (30字以内)','短い説明 (80字以内)','詳しい説明','キーワード (100字以内)','年齢区分の回答','プライバシーの回答'),
n='SAUCER STREET わが町の宇宙警報',s='わが町に円盤がやってきた',b='実際の地図から作った自分の町で、エイリアンを追い返す縦画面の3D防衛アクション。',
d='''見慣れた路地、見知らぬ光。
ある夜、町の空に円盤が降りてきました。防衛隊員になって路地を守り、店で物資を探し、拠点まで無事に戻りましょう。

■ 本当の自分の町で
現在地を押すか町の名前を検索すると、その町の道路と建物の形からゲームの地図を作ります。実際に歩いて行く必要はありません。

■ 片手で遊べる縦画面バトル
動いて、撃って、転がって避けます。近くの敵を自動で撃つ設定もあります。

■ いろいろなエイリアン
歩く群れ、速い群れ、はう群れ、大きな群れ、そして中ボスと最終ボス。大きな攻撃の前には地面にピンクの印が出ます。

■ 着陸したソーサーに乗る
燃料を入れると、空から路地を守れます。

■ 集めて、作って、強くする
パルス・イオン・光弾・レールの武器を改造し、バッグと防護ベストを強化しましょう。

■ ご案内
・会員登録はなく、記録は端末の中だけに保存されます。
・このバージョンに課金と広告はありません。
・光が点滅する場面があります。気分が悪くなったらすぐに休んでください。
・歩行中や運転中に画面を見ないでください。
・地図と天気の受信にはインターネットが必要です。

地図: OpenFreeMap © OpenMapTiles、データ © OpenStreetMap contributors。天気: MET Norway (CC BY 4.0)。
お問い合わせ: ssmjywyj@gmail.com''',
k='エイリアン,宇宙人,円盤,UFO,侵略,防衛,町,地図,アクション,シューティング,3D,縦画面,片手,ボス',
a=['アニメ・ファンタジーの暴力: 頻繁にあり(光る武器でエイリアンを追い返す。血や切断はなく、光の粉で表現)','現実的な暴力、長く続く残酷な表現: なし','恐怖表現: 軽度(驚かせる宇宙生物)','性的表現、露出、乱暴な言葉: なし','酒、たばこ、薬物: なし(回復キットと浄化剤はゲーム内の回復アイテム)','ギャンブル、有料の確率商品: なし','利用者どうしの会話や投稿: なし(ニックネームは自分の端末だけに表示)','位置情報: 任意。ほかの利用者には見えない','光の点滅: あり','最終的な区分は、ストアの質問に答えたあとストアと審査機関が決めます。ここは下書きの回答です。'],
p=['運営者が集める情報: なし(運営者のサーバーなし)','位置情報: 任意。約100mに丸めた座標を地名検索(Nominatim)へ、約1kmに丸めた座標を天気(MET Norway)へ送信。地図タイル番号(約2km)をOpenFreeMapへ送信','検索した町の名前: Nominatimへ。応答がないときはkomoot Photonへ','広告の追跡、広告識別子: 使わない','情報の販売: なし','通信の暗号化: あり(HTTPS)','消し方: ブラウザでサイトのデータを消す(アプリで出す場合はアプリを消す)','子ども向け: いいえ','外部に送る情報があるため、位置情報と検索語を「アプリの機能」としてどう申告するか、提出前にその時点のストア基準で確認が必要です。'])
L['zh-Hans']=dict(h=('名称 (30字以内)','副标题 (30字以内)','简短介绍 (80字以内)','详细介绍','关键词 (100字以内)','年龄分级回答','隐私问题回答'),
n='SAUCER STREET 街区外星警报',s='飞碟降落在我的街区',b='在用真实地图生成的自家街区里，赶走外星体的竖屏3D防卫动作游戏。',
d='''熟悉的小巷，陌生的光。
一天夜里，飞碟降落在街区上空。成为防卫队员，守护小巷，在商店里寻找物资，平安返回基地吧。

■ 就在真实的街区
点击当前位置或搜索地名，游戏会用那里的道路和建筑轮廓生成地图。无需真的走过去。

■ 单手竖屏战斗
移动、射击、翻滚躲避。也可以开启自动射击，攻击附近的敌人。

■ 各种各样的外星体
行走的、飞奔的、爬行的、巨大的，还有中头目和最终头目。大招之前地面会出现粉色标记。

■ 乘坐降落的飞碟
加入燃料，就能从空中守护小巷。

■ 收集、制作、强化
改装脉冲、离子、光弹和轨道武器，强化背包和防护背心。

■ 请留意
· 无需注册，记录只保存在你的手机里。
· 此版本没有付费和广告。
· 游戏中有闪光场面，如有不适请立即休息。
· 走路或开车时请勿看屏幕。
· 获取地图和天气需要联网。

地图: OpenFreeMap © OpenMapTiles，数据 © OpenStreetMap 贡献者。天气: MET Norway (CC BY 4.0)。
联系: ssmjywyj@gmail.com''',
k='外星人,入侵,飞碟,UFO,街区,地图,防卫,动作,射击,3D,竖屏,单手,头目,收集',
a=['卡通或幻想暴力: 频繁(用发光武器赶走外星体；没有血和断肢，只有光粉)','写实暴力、持续的残酷暴力: 无','恐怖内容: 轻微(令人吃惊的外星生物)','性内容、裸露、脏话: 无','烟酒、药物: 无(恢复套件和净化剂是游戏内治疗物品)','赌博、付费随机商品: 无','用户聊天或公开内容: 无(昵称只显示在自己的手机上)','位置: 可选，不会显示给其他用户','闪光场面: 有','最终分级由商店和分级机构在问卷后决定。这里只是预先准备的回答。'],
p=['运营者收集的信息: 无(没有运营者服务器)','位置: 可选。精确到约100米的坐标用于查询地名(Nominatim)，精确到约1公里的坐标用于天气(MET Norway)，地图区块编号(约2公里)发送到OpenFreeMap','搜索的地名: 发送到Nominatim；无响应时发送到komoot Photon','广告跟踪、广告标识符: 不使用','出售信息: 否','传输加密: 是(HTTPS)','删除方法: 在浏览器中清除网站数据(若以应用发布，则删除应用)','面向儿童: 否','由于有信息发送到外部服务，提交前需要按当时的商店标准确认如何将位置和搜索词申报为“应用功能”。'])
import opencc
cc=opencc.OpenCC('s2twp');fx=lambda s:(lambda t:[t:=t.replace(a,b) for a,b in(('揹包','背包'),('運營者','營運者'),('應用程式功能','App 功能'),('“','「'),('”','」'),('聯網','連上網路'))][-1])(cc.convert(s))
conv=lambda o:fx(o) if isinstance(o,str) else type(o)(map(conv,o))
L['zh-Hant']={k:conv(v) for k,v in L['zh-Hans'].items()};L['zh-Hant']['n']='SAUCER STREET 街區外星警報'
os.makedirs(R,exist_ok=True)
for l,d in L.items():
  for k,m in(('n',30),('s',30),('b',80),('k',100)):assert len(d[k])<=m,(l,k,len(d[k]))
  h=d['h'];li=lambda a:'\n'.join('- '+x for x in a)
  open(os.path.join(R,l+'.md'),'w',encoding='utf8').write(f"# {d['n']}\n\n## {h[0]}\n{d['n']}\n\n## {h[1]}\n{d['s']}\n\n## {h[2]}\n{d['b']}\n\n## {h[3]}\n{d['d']}\n\n## {h[4]}\n{d['k']}\n\n## {h[5]}\n{li(d['a'])}\n\n## {h[6]}\n{li(d['p'])}\n")
  print(l,[len(d[k]) for k in'nsbk'])
