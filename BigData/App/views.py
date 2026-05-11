import joblib
from django.shortcuts import render
import pandas as pd
from pathlib import Path
from pyecharts import options as opts
from pyecharts.charts import *
from pyecharts.globals import *
import pymysql
import json


PREJOCT_PATH = Path(__file__).resolve().parent.parent

def ats(data):
    dic = {
        '在校生/应届生': 0,
        '1-2年经验': 0,
        '3-4年经验': 0,
        '5-7年经验': 0,
        '8-10年经验': 0
    }
    for n in data:
        if n <= 0:
            dic['在校生/应届生'] += 1
        elif n <= 2:
            dic['1-2年经验'] += 1
        elif n <= 4:
            dic['3-4年经验'] += 1
        elif n <= 7:
            dic['5-7年经验'] += 1
        else:
            dic['8-10年经验'] += 1
    data = sorted(dic.items(), key=lambda item: item[1], reverse=True)
    return data

def saly(data):
    dic = {
        '3-10万/年': 0,
        '11-30万/年': 0,
        '31-60万/年': 0,
        '61-90万/年': 0,
        '91-120万/年': 0
    }
    for n in data:
        if n <= 10:
            dic['3-10万/年'] += 1
        elif n <= 30:
            dic['11-30万/年'] += 1
        elif n <= 60:
            dic['31-60万/年'] += 1
        elif n <= 90:
            dic['61-90万/年'] += 1
        else:
            dic['91-120万/年'] += 1
    data = sorted(dic.items(), key=lambda item: item[1], reverse=True)
    return data

def solf(data):
    lst = []
    dic = {}
    for i in data:
        l = i.replace('[', '').replace(']', '').split(',')
        for j in l:
            lst.append(j.strip())
    for number in lst:
        # 如果数字已经在字典中，增加其计数
        if number in dic:
            dic[number] += 1
            # 如果数字不在字典中，将其添加到字典并设置计数为1
        else:
            dic[number] = 1
    data = sorted(dic.items(), key=lambda item: item[1], reverse=True)
    return data


        # Create your views here.
def ltop_chart(request, df):
    data = list(df['education'].value_counts().to_dict().items())
    pie = Pie(init_opts=opts.InitOpts(width='100%', height='262px'))
    pie.add(
        '', data,
        radius=['40%', '70%'],
        itemstyle_opts={
            'borderColor': 'white',
            'borderWidth': 1
        }
    )
    pie.set_colors(['#62c98d', '#2f89cf', '#4cb9cf', '#e0c828', '#e58c00', '#eb295b', '#00FF00'])
    pie.set_series_opts(
        label_opts=opts.LabelOpts(
            is_show=False
        )
    )
    pie.set_global_opts(
        legend_opts=opts.LegendOpts(
            orient='vertical',
            pos_left='300px',
            pos_top='15%',
            textstyle_opts=opts.TextStyleOpts(
                color='write'
            )
        )
    )
    return pie.render_embed()


def lbottom_chart(request, df):
    data = df['experience'].tolist()
    data = ats(data)
    nums = [[j for i, j in data]]
    radar = Radar(init_opts=opts.InitOpts(width='100%', height='262px'))
    radar.add_schema(
        schema=[
            opts.RadarIndicatorItem(name=data[0][0]),
            opts.RadarIndicatorItem(name=data[1][0]),
            opts.RadarIndicatorItem(name=data[2][0]),
            opts.RadarIndicatorItem(name=data[3][0]),
            opts.RadarIndicatorItem(name=data[4][0]),
        ],
    )
    radar.set_colors('#91C362')
    radar.add('', nums, areastyle_opts=opts.AreaStyleOpts(opacity=0.5, color='#91C362'), linestyle_opts=opts.LineStyleOpts(color='#91C362'))
    radar.set_series_opts(
        label_opts=opts.LabelOpts(
            is_show=False
        )
    )
    return radar.render_embed()


def mid_chart_map(request, df):
    data = list(df['location'].value_counts().to_dict().items())
    geo = Geo(init_opts=opts.InitOpts(width='1200px', height='800px'))
    geo.add_schema(maptype='china', itemstyle_opts=opts.ItemStyleOpts(color='#4C60FF', border_color='#213CC5'),
                   is_roam=False)
    geo.add(
        '',
        data,
        type_=ChartType.EFFECT_SCATTER,
        effect_opts=opts.EffectOpts(symbol_size=10)
    )
    geo.set_series_opts(
        label_opts=opts.LabelOpts(is_show=False)
    )
    geo.set_global_opts(
        visualmap_opts=opts.VisualMapOpts(
            is_show=False,
            max_=2000,
            min_=80
        ),
        legend_opts=opts.LegendOpts(is_show=False)
    )
    return geo.render_embed()

def mid_chart_line(request, df):
    data = list(df['location'].value_counts().to_dict().items())[:7]
    line = Line(init_opts=opts.InitOpts(width='100%', height='262px'))
    line.add_xaxis([i for i, j in data])
    line.add_yaxis('', [j for i, j in data])
    line.set_series_opts(
        itemstyle_opts=opts.ItemStyleOpts(
            color='#2F88CF'
        ),
        label_opts=opts.LabelOpts(is_show=False),
        linestyle_opts=opts.LineStyleOpts(
            width=2
        )
    )
    line.set_global_opts(
        xaxis_opts=opts.AxisOpts(
            axisline_opts=opts.AxisLineOpts(
                linestyle_opts=opts.LineStyleOpts(
                    color='#959EC2'
                )
            ),
            axistick_opts=opts.AxisTickOpts(
                is_show=False
            )
        ),
        yaxis_opts=opts.AxisOpts(
            axisline_opts=opts.AxisLineOpts(
                linestyle_opts=opts.LineStyleOpts(
                    color='#959EC2'
                )
            ),
            axistick_opts=opts.AxisTickOpts(
                is_show=False
            )
        ),
        tooltip_opts=opts.TooltipOpts(trigger="axis", axis_pointer_type="shadow")
    )
    return line.render_embed()

def rtop_chart(request, df):
    data = df['salary'].tolist()
    data = saly(data)
    bar = Bar(init_opts=opts.InitOpts(width='100%', height='262px'))
    bar.add_xaxis([i for i, j in data])
    bar.add_yaxis('', [j for i, j in data], category_gap='30%')
    bar.set_colors('#2F89CF')
    bar.set_series_opts(
        itemstyle_opts={
            "normal": {
                "barBorderRadius": [100, 100, 100, 100],  # 调整柱子圆角弧度
                "shadowColor": "rgb(0, 160, 221)",  # 调整阴影颜色
            }
        },
        label_opts=opts.LabelOpts(
            is_show=False
        )
    )
    bar.set_global_opts(
        xaxis_opts=opts.AxisOpts(
            interval=0,
            axisline_opts=opts.AxisLineOpts(
                linestyle_opts=opts.LineStyleOpts(
                    color='#959EC2'
                )
            ),
            axistick_opts=opts.AxisTickOpts(
                is_show=False
            )
        ),
        yaxis_opts=opts.AxisOpts(
            axisline_opts=opts.AxisLineOpts(
                linestyle_opts=opts.LineStyleOpts(
                    color='#959EC2'
                )
            ),
            axistick_opts=opts.AxisTickOpts(
                is_show=False
            )
        ),
        tooltip_opts=opts.TooltipOpts(trigger="axis", axis_pointer_type="shadow")
    )
    return bar.render_embed()

def rbottom_chart(request, df):
    data = df['solfware'].tolist()
    data = solf(data)[:30]
    data = [[i.replace('\'', ''), j] for i, j in data]
    wc = WordCloud(init_opts=opts.InitOpts(width='100%', height='262px', theme=ThemeType.LIGHT))
    wc.add('', data)
    return wc.render_embed()

def sklearnl(request):
    if request.method == 'GET':
        return render(request, 'sklearnl.html')
    data = {
        'salary': int(request.POST.get('salary')),
        'location': request.POST.get('location'),
        'experience': int(request.POST.get('experience')),
        'education': request.POST.get('education'),
        'solfware': len((request.POST.get('solfware').split('、')))
    }

    new_df = pd.DataFrame([data])
    print(new_df)

    label_encoder = joblib.load(os.path.join(PREJOCT_PATH, 'skl_pkl\\label_encoder.pkl'))
    model = joblib.load(os.path.join(PREJOCT_PATH, 'skl_pkl\\model.pkl'))

    new_df['location'] = label_encoder.fit_transform(new_df['location'])
    new_df['education'] = label_encoder.fit_transform(new_df['education'])

    y = model.predict(new_df)[0]

    fp = open(os.path.join(PREJOCT_PATH, 'skl_pkl\\data.json'), 'r', encoding='utf-8')
    json_data = str(json.load(fp)).replace(r'{', '').replace(r'}', '').replace(r'"', '').split(',')
    dic = {}
    for li in json_data:
        i, j = li.replace('\"', '').split(':')
        dic[str(i).strip()] = j.strip()
    ch = str(dic[str(y)]).replace('\'', '').replace(' ', '').strip()
    return render(request, 'sklearnl.html', {'ch': ch})



def all(request):
    con = pymysql.connect(host='localhost', port=3306, user='root', password='123456', db='job')
    df = pd.read_sql('select * from recru', con=con)
    chart = {
        'ltop_chart': ltop_chart(request, df),
        'lbottom_chart': lbottom_chart(request, df),
        'mid_chart_map': mid_chart_map(request, df),
        'mid_chart_line': mid_chart_line(request, df),
        'rtop_chart': rtop_chart(request, df),
        'rbottom_chart': rbottom_chart(request, df)
    }
    return render(request, 'index.html', chart)
