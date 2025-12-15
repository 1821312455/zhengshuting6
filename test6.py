import streamlit as st

#修改标签页的文字和图标
st. set_page_config(page_title="vedio",page_icon="📽")
                    
st.title("喜人奇妙夜第二季🎥")

st.markdown("**纯享版系列**📺")
#st.markdown('***')                   

#视频合集
videos =[
           { 'url':"https://upos-sz-mirrorcosov.bilivideo.com/upgcxcode/61/12/34681261261/34681261261-1-192.mp4?e=ig8euxZM2rNcNbR17WdVhwdlhWRBhwdVhoNvNC8BqJIzNbfq9rVEuxTEnE8L5F6VnEsSTx0vkX8fqJeYTj_lta53NCM=&uipk=5&gen=playurlv3&os=cosovbv&og=hw&mid=0&nbs=1&platform=html5&trid=2d5417e0ebee461f9074a66c1cc3c7fh&deadline=1765765924&oi=771356656&upsig=b7d7787f73f249ebff7697a889a74ad4&uparams=e,uipk,gen,os,og,mid,nbs,platform,trid,deadline,oi&bvc=vod&nettype=0&bw=927758&f=h_0_0&agrr=1&buvid=&build=0&dl=0&orderid=0,1",
             'title':"旧矿工故事",
             'text':"十人部落",
             'yuju':"哎呀，好烦啊~"
        },{
            'url':"https://upos-sz-mirrorcosov.bilivideo.com/upgcxcode/70/70/34662647070/34662647070-1-192.mp4?e=ig8euxZM2rNcNbRVhwdVhwdlhWdVhwdVhoNvNC8BqJIzNbfq9rVEuxTEnE8L5F6VnEsSTx0vkX8fqJeYTj_lta53NCM=&os=cosovbv&og=hw&oi=771356656&deadline=1765765986&uipk=5&nbs=1&trid=d662898060e043539c4d3f9989bbaa3h&platform=html5&mid=0&gen=playurlv3&upsig=d68689938fffb894ab8cb436cf182db9&uparams=e,os,og,oi,deadline,uipk,nbs,trid,platform,mid,gen&bvc=vod&nettype=0&bw=741452&buvid=&build=0&dl=0&f=h_0_0&agrr=1&orderid=0,1",
            'title':"奈何桥北",
            'text':"十人部落 X 五花八门",
            'yuju':"喝~汤~！！喝了赶紧拱"
        },{
           'url':"https://upos-sz-mirrorcosov.bilivideo.com/upgcxcode/55/51/34615135155/34615135155-1-192.mp4?e=ig8euxZM2rNcNbRBnWdVhwdlhWUHhwdVhoNvNC8BqJIzNbfq9rVEuxTEnE8L5F6VnEsSTx0vkX8fqJeYTj_lta53NCM=&og=hw&nbs=1&oi=771356656&mid=0&platform=html5&trid=ddb440485aba4db2bc54f56c44345bah&deadline=1765766483&uipk=5&gen=playurlv3&os=cosovbv&upsig=4fe40359c16eda4eb909cfa4af5fb005&uparams=e,og,nbs,oi,mid,platform,trid,deadline,uipk,gen,os&bvc=vod&nettype=0&bw=1277737&buvid=&build=0&dl=0&f=h_0_0&agrr=1&orderid=0,1",
           'title':"真假美猴王",
           'text':"双高胎",
           'yuju':"为师嗯啊的不爱吃桃！！"
          },{
            'url':"https://upos-sz-mirrorcosov.bilivideo.com/upgcxcode/18/38/34615853818/34615853818-1-192.mp4?e=ig8euxZM2rNcNbRahbdVhwdlhWughwdVhoNvNC8BqJIzNbfq9rVEuxTEnE8L5F6VnEsSTx0vkX8fqJeYTj_lta53NCM=&mid=0&oi=771356656&nbs=1&gen=playurlv3&os=cosovbv&deadline=1765766541&trid=c29d03946d514873905d332a92bb075h&uipk=5&platform=html5&og=hw&upsig=dab489f0a30a3fc424a95b075259df34&uparams=e,mid,oi,nbs,gen,os,deadline,trid,uipk,platform,og&bvc=vod&nettype=0&bw=1377225&dl=0&f=h_0_0&agrr=1&buvid=&build=0&orderid=0,1",
            'title':"西线有战事",
            'text':"五花八门",
            'yuju':"你三十来岁了跟我装Children？"
          },{
            'url':"https://upos-sz-mirrorcos.bilivideo.com/upgcxcode/73/51/34655175173/34655175173-1-192.mp4?e=ig8euxZM2rNcNbRznWdVhwdlhWhHhwdVhoNvNC8BqJIzNbfq9rVEuxTEnE8L5F6VnEsSTx0vkX8fqJeYTj_lta53NCM=&gen=playurlv3&os=08hbv&og=hw&uipk=5&platform=html5&deadline=1765770168&oi=2067284620&nbs=1&trid=f74f2e73a3ec4b009abc7f7094ef254O&mid=0&upsig=8493dcbf09e72f84e31b72bca64685ae&uparams=e,gen,os,og,uipk,platform,deadline,oi,nbs,trid,mid&bvc=vod&nettype=1&bw=1116668&agrr=1&buvid=&build=7330300&dl=0&f=O_0_0&orderid=0,3",
            'title':"旧警察故事",
            'text':"小力士",
            'yuju':"天王老子来了 ？！？"
          },{
              'url':"https://upos-sz-mirrorcos.bilivideo.com/upgcxcode/39/79/34626667939/34626667939-1-192.mp4?e=ig8euxZM2rNcNbRg7zdVhwdlhWNahwdVhoNvNC8BqJIzNbfq9rVEuxTEnE8L5F6VnEsSTx0vkX8fqJeYTj_lta53NCM=&mid=0&gen=playurlv3&nbs=1&deadline=1765770564&oi=2067284620&platform=html5&os=estgcos&og=cos&trid=1301ce623e4346d49a59e2cfe727a27O&uipk=5&upsig=21cc44905ee7c86ada3337380ac7f7b2&uparams=e,mid,gen,nbs,deadline,oi,platform,os,og,trid,uipk&bvc=vod&nettype=1&bw=1023685&buvid=&build=7330300&dl=0&f=O_0_0&agrr=1&orderid=0,3",
              'title':"风云再起",
              'text':"OK!BOOM",
              'yuju':"螺蛳粉它只是臭！但是不脏！"
              }]

#判断有没有ind
if 'ind' not in st.session_state:
     st.session_state['ind']= 0

#显示当前视频标题
c_video = videos[st.session_state['ind']]
st.markdown(f"### 🎬 {c_video['title']}")

# 显示当前视频
c_video = videos[st.session_state['ind']]
st.video(c_video['url'], autoplay=True)

# 显示当前参演队伍、经典语句

st.markdown(f"**参演队伍**: {c_video['text']}")
st.markdown(f"**经典语句**: {c_video['yuju']}")

st.markdown('***')
def play(i):
    st.session_state['ind'] = int(i)

#横向集数按钮、点击切换集数
for i, c in enumerate(st.columns(6)):
    c.button(str(i+1), use_container_width=True, on_click=play, args=[i])
   
#for i in range(len(videos)):
#   st.button(str(i+1),use_container_width=True,on_click=play,args=([i]))


    
    






