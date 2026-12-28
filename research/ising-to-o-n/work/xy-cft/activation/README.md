# 真实访问中的三次荷

三维零场最近邻临界自由 XY，研究推导，待复核。沿用[原问题](../result.md)和[单矩判据](../sixshell/summation.md)。将实际律上高似然样本的传递与完整物理空间的驻定选择对照。

| 编号 | 结论 | 上游与限制 |
| --- | --- | --- |
| Ac1 | [只需实际端的高于三次的余项传递即可控制最高矩](compare.md) | [驻定势](../analytic/positivepeak.md)、[反射对](../leaf/pairtest.md)、[薄圈](../leaf/mixwash.md)、[原权](../sixshell/excess.md) |
| Ac2 | **[一个聚点没有单独可留的三次非磁底轨道就有 W](visible.md)**。若 W 失败，每处均有一份在真实窗口中可见的正底，能在一份有限负幂高度下读出 | Ac1、[单点高度限制](../extended/admissible.md)、[实际对驻定的高度下界](../extended/wind.md)、[单矩判据](../sixshell/summation.md)。允许任意磁三次秩 |
| Ac3 | [高于三的幂只对细层近处需要，容许高度余项](cap.md) | Ac1、[任意三以下的两端幂](../trial/rate.md)、[两端余项相乘](../equator/remainder.md)、[实际三盒](../analytic/remote.md)。远处保留第三份实际壁费用 |
| Ac4 | **[实际反例可由半宽任意小负幂的字母事件，经真角壁预测在近负 $\rho$ 次的高度内见到正底](height.md)** | Ac2–3、[真实小势](../extended/entrance.md)、[小门槛](../analytic/nearpeak.md)、[正底外行](../extended/wind.md)。所取事件的概率上界为近 $\rho$ 次，下界为近 $2\rho$ 次 |
| Ac5 | **[在正向实际真空坐标上直接得到近 $\rho/2$ 次的上盖](forward.md)**。与正斜率使用同一份有限磁环带 | [完整轨道投影](../extended/orbit.md)、[驻定参照的高度限制](../extended/wind.md)、[一维乘积](../extended/ray.md)。允许依幂次精度选取坐标 |
| Ac6 | [用同一批折扣峰使主化漂移相对任意小，磁步有近 $N$ 次、完整物理速度有近 $\rho/2$ 次上界](velocity.md) | Ac5、[首出判据](../sixshell/summation.md)、[物理磁柱](../extended/letter.md)、[严格正斜率](../extended/slope.md)。W 失败时在任意聚点适用 |
| Ac7 | [四倍自由图上，任一小概率检验的预测也按平移体积稀释](spread.md) | [平移位置平均](../equator/disperse.md)、[自由盒差分](../concentration/wall-motion.md)、[互离切盒](../transmission/finite.md) |
| Ac8 | **[反例中一份实际端局部高比检验和一枚完整外测必须同时达到内外配对的临界幂](pair.md)** | Ac6、[反向半阶](../extended/egress.md)、[多层放大](../sixshell/amplify.md)、[最高矩恢复](../sixshell/excess.md)。内端检验在任何指定高幂下均可对驻定端稀有 |
| Ac9 | **[同一份高比事件给出一枚非零三次正底的真实点制备](profile.md)**。在每个中间时间比例可选取位置，真壁预测归一后高度为近负 $\rho/2$ 次 | Ac7–8、[物理能级筛选](../extended/endpoint.md)、[球面正锥](../pairball/shell.md)、[有限高度消去](../extended/admissible.md)。只在 W 的反设上 |
| Ac10 | [任一非磁荷在真壁及整面的振幅都以近负半阶为下限](floor.md)，两孔上的整个真空零区皆有密度上盖 | Ac6、[任意高带反向估计](../extended/descent.md)、[真一阶制备](../extended/small.md)、[整面分档](../extended/level.md) |
| Ac11 | **[实际高度指数给一份荷群距离](threshold.md)**。全部先前见证共同生成无低底的子群，长度为 $k$ 的词在整面高度至多近负 $k\rho/2$ 次 | [单轨道逼近](../extended/orbit.md)、[分荷](../extended/active.md)、[正底融合](../fixed/fusion.md)、[低底消失](../extended/restriction.md)、Ac10 |
| Ac12 | [先送格距再放大壁半径，两向振幅的对数指数各有极限](wall.md)。中心极限等于实际高度指数，两个极限夹住整面平方质量 | Ac10–11、[混合](../pairball/mix.md)、[两壁联合律](../pairball/wall.md)。可取无穷，未证上下限总相同 |
| Ac13 | [用有界磁制备与小真一阶非磁制备在远壁分解任一低能列](split.md) | Ac6、Ac10、[全带消元](../extended/small.md)。先对整个系数矩阵求逆，输出按两组配对分开 |
| Ac14 | **[两组投影及真实换算的磁与非磁交叉块至多近半阶](block.md)** | Ac13、[实际定标](../extended/moving.md)。不同能级两向传递，同能级用原检验的左逆。只要求从一开始把交叉块单独取左逆 |
| Ac15 | [任一有限带的非磁准确行作用在有界输入上至多近半阶](row.md) | Ac13–14、[准确行](../extended/terminal.md)。只含一枚非磁点的固定分离点词也有该上盖 |
| Ac16 | **[从最高矩中取得长度为固定负幂的窗口](envelope.md)**。在此窗磁步为 $O(d^\beta)$，$N<\beta<\rho$ 可预定 | [主化比较](../sixshell/divide.md)、[根距离](../sixshell/summation.md)、[解析弱原函数](../arrival/select.md)。用峰处正增量分付邻近步。整窗分处使用各自实零层参照 |
| Ac17 | **[在上述窗口内完整物理速度比半阶多出一个固定正幂](slow.md)** | Ac6、Ac16、[对称速度方程](../extended/matrix.md)、[正斜率](../extended/slope.md)。冻结速度矩阵后把慢分量积到幂次长段 |
