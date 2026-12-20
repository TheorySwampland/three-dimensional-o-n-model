# 深部首次命中的小阶界与放大后的磁谱

**研究稿，待复核。** 三维零场最近邻 XY，先在 $\beta_\chi$ 作自由盒穷竭。假定按方差归一的磁场每个标度子列极限的四点满足 Wick 分解，简称 W。写 $z_x=e^{i\theta_x}$，$G(x)=\langle z_x\bar z_0\rangle$，$K(x)=\langle z_x^2\bar z_0^2\rangle$，轴值为 $g(r),k(r)$。用最大范数，$Q_r=\{|x|\le r\}$，记
$$
 X_r=\sum_{Q_r}G,\quad A_r=X_r/r^3,\quad D_r=X_r^2/r^3,\qquad
 Y_r=\sum_{d=1}^r d g(d),\quad Z_r=X_rY_r/r^2 .
$$
本页不预设普通或荷二二点的幂律。用到[临界反射 (2)](../os/reflection.md)及[自由态位置与滑动红外比较](../infrared/scale.md)，特别有
$$
 r g(r)Y_r\gtrsim1,\quad Z_r\gtrsim1,\quad D_r\lesssim Z_r,\quad
 \frac{X_s}{s^2}\lesssim\frac{X_r}{r^2}\quad(s\ge r).
$$
其中 $X_r\lesssim rY_r$ 由立方壳求和得到。

## 结论

在关于镜面 $x_1=0$ 的对称自由盒里，用[单份折叠](../sector/fold.md)的真空，令 $F$ 为触面迹所过的点集。另在独立自由盒里取物理源 $u-v$ 的普通有向流，逐点配对出入半边得到开迹 $\gamma$，用 $\mu_{uv}$ 表示除以真空配分的测度，总质量为有限盒二点。始终先固定几何，两个自由盒分别穷竭。取 $B=a+Q_r$，$n=a_1\ge4r$，$u,v$ 与 $B$ 的距离均至少为 $r$。有
$$
 \boxed{\quad
 \limsup_{\rm box}\mathbb E_F\mu_{uv}\{\gamma\cap F\cap B\ne\varnothing\}
        \le o(1)\, A_r^2\sum_{x\in B} g(2x_1)
                  \qquad(r\to\infty).
 \quad}                                                            \tag{1}
$$
小阶对 $a,n,u,v$ 一致，不要求 $g(n)\gtrsim A_n$。这里计一条**普通开迹**和一份独立真空的相交，未证明 $F$ 自身的命盒上界。

对任意固定 $0<\delta<1/100$，有
$$
 \boxed{\quad
 \frac{g(R)}{A_R}\le
       C\frac{X_R Y_{\lfloor\delta R\rfloor}}{R^2}
                       + o_\delta(1)D_R .
 \quad}                                                            \tag{2}
$$
第一项的常数与 $\delta$ 无关。特别地，W 迫使每个固定 $0<\sigma<1/2$ 都有
$$
 \boxed{\qquad
      \lim_{R\to\infty}\max_{1\le l\le R}
           (l/R)^\sigma\, l^{3/2}g(l)=+\infty .
 \qquad}                                                           \tag{3}
$$
进一步，若在某列 $R\to\infty$ 上 $Z_R\le M<\infty$，则有 $c_M>0$，同时对每个固定 $0<\delta<1$ 和每个固定二进整数 $t\ge1$，
$$
 \boxed{\quad
 \liminf_R\frac{Y_{\lfloor\delta R\rfloor}}{Y_R}\ge c_M,
 \qquad
 \liminf_R\frac{X_{tR}}{t^2 X_R}\ge c_M .
 \quad}                                                            \tag{4}
$$
两下极限均沿原列。因而在这种列上，$Y_R$ 的固定比例必须来自任意薄的相对浅层，向外又必须出现任意长的近乎平坦磁谱区间。以下分别证明。

## 荷二比趋零时的单访

若 $\limsup_{|x|\to\infty}K(x)/G(x)^2=0$，则 $\sqrt{k(\lfloor r/8\rfloor)}=o(A_r)$，这里用轴值递减和位置比较。由[普通单访](../switch/visit/ordinary.md)及[逐腿反射 (1)](pointmirror.md)，对 $x\in B$，
$$
 \lim_{\rm box}\mu_{uv}(x\in\gamma)
     =\langle z_u z_v\bar z_x^2\rangle
     \le C\sqrt{k(\lfloor r/8\rfloor)G(x-u)G(x-v)}=o(A_r^2).
$$
对折叠点由[局部时间 (5)](../sector/residue/fold-moment.md)，其概率至多 $2g(2x_1)$。独立性及并集界证明 (1)。

## 荷二比有正上极限时的首次命中

现在假定 $\limsup_{|x|\to\infty}K(x)/G(x)^2>0$。这只用于调用[镜面根与普通探针相遇 (2)](rootcollision.md)的[任意端距版本](enddirection.md)。点 $x$ 处的有限盒镜像二点记为 $b_x$，在折叠真空中按 $\Lambda_x$ 偏置再按接合份额选出一条触面迹 $P$，记根律为 $\mathbb P_{*,x}$。另从 $x$ 向 $u$ 独立抽一条按源配分归一的普通开迹 $\eta$。上述输入给出
$$
 \limsup_{\rm box}
  \Pr_{*,x;\,x\to u}\{\#(P\cap\eta\cap(x+Q_{\lfloor r^{1/10}\rfloor}))\le1\}
                       =o(1)                                      \tag{5}
$$
对 $x_1\ge r$、$|u-x|\ge r$ 一致。说明截断半径。取相遇定理的全部充分大下降纪录 $l$ 满足 $l^{30}\le r$，它们给出的相遇门槛趋于无穷，探测点在半径至多 $3r^{1/30}$ 内。两端距离更大时仍可用同样一组指标。把探测时只保留的前缀放大至整条迹只会增加共同点。无需对单个 $u-x$ 假设荷二下界。

用首次碰到 $F\cap B$ 的点 $x$ 分解左端。给定 $F$，在首次命中**后的离开边** $x\to y$ 切开，因终点在盒外总有这一步。前段保留全部回避条件，后段用 Ginibre 去掉此前的削弱，对应质量至多
$$
 \sum_{y\sim x}\frac{\beta_\chi}{2}\,G(y-v)\,
        \mu_{xu}\{\eta\text{ 离开起点后不再碰 }F\cap B\}
        \,\mathbf1_{\{x\in F\}} .                                 \tag{6}
$$
这里右侧 $\mu_{xu}$ 仍是普通流所在的有限自由盒测度。确实，[开迹切路 (7)](../sector/fold.md)在离开边以前把到达 $x$ 作为前段末次停止，后段两端的弱化因子至多一。前段按顶点序列反向保权，可直接把所有物理箭头与接合反转。这样回到起点也算碰到 $F\cap B$。同样的切口见[最后命中](foldpotential.md#首次停止与最后一次命中)。

除去宽 $\lceil r^{1/10}\rceil$ 的盒边带。对内区 $x$，根偏置后 (6) 的回避要求使 (5) 中的共同点最多只有起点。去掉偏置时，令 $k_x$ 为 $x$ 处的接合数。给定几何，在 $x\in F$ 上均匀单纯形给 $\mathbb E[\Lambda_x\mid\text{几何}]\ge1/(k_x+1)$。因此归一化的 $\eta$ 与真空联合落在 (6) 的几何事件的概率，至多
$$
 b_x\mathbb E_{*,x;\,x\to u}
       \left[(k_x+1)\mathbf1_{\{\#(P\cap\eta\cap(x+Q_{\lfloor r^{1/10}\rfloor}))\le1\}}\right] .
$$
由[根处度数控制 (2)](rootisolation.md)的证明，$k_x$ 在根律下二阶矩一致有界，故 Cauchy–Schwarz 及 (5) 给上极限 $o(1)g(2x_1)$。恢复 $\mu_{xu}$ 的总质量，再乘 (6) 的第一因子，两者各至多 $C A_r$。盒边带不要求 (5)，只用单点命中上界 $2g(2x_1)$。

横向边带在 $\sum_{x\in B}g(2x_1)$ 中所占比例为 $O(r^{-9/10})$。轴向由[相对差分 (1)](relativegradient.md)，从最靠面的层起向内 $c\min(r,n/\log^2(2+n))$ 层均不小于最大值的固定倍。因 $n\ge4r$，轴向边带比例至多 $C r^{-9/10}\log^2(2+r)$。求和完成 (1)。

## 放回六面停止

取 $u=0,\ v=Re_1$，盒半径 $s=\lfloor R/4\rfloor$。在 $Q_s$ 的六面各放两份独立折叠参数，与普通流独立。按[首次停止](foldcharge.md)沿开迹逐次试验。到达边界必停。以下先固定 $R,\delta$，再送全部自由盒界至无穷。记 $l=\lfloor\delta R\rfloor$。

若距致停面为 $0\le d<l$，按[浅层切路](foldcharge.md#浅层用差分)，同面另一份参数给前段入步质量上界 $C(d+1) A_R/R$。致停均值为 $g(2d)$，余段普通二点至多 $C A_R$。每层至多 $C R^2$ 个点，总质量至多
$$
        C R A_R^2\sum_{d<l}(d+1)g(2d)\le C R A_R^2 Y_l.
$$
若停止点 $y$ 在 $Q_l$，忽略顺序，用独立的单点命中界和普通单访上界 $G(y)G(y-v)$。由于致停面距 $y$ 至少 $cR$，这一部分总质量至多 $C A_R^2 X_l\le C R A_R^2 Y_l$。

余下每个可能致停点均属于一份触面点集，且距该面及两个普通端点均至少为 $l$。按面将候选区盖以 $O_\delta(1)$ 个半径 $\lfloor l/16\rfloor$、中心在候选区的立方盒，例如取这一距离的极大分离网。对每个盒用 (1)，其中 $A_{\lfloor l/16\rfloor}\le C_\delta A_R$，各镜像二点也至多 $C_\delta A_R$。故余下质量至多 $o_\delta(1)R^3 A_R^3$。三部分上界之和至少为 $g(R)$，除以 $A_R$ 得 (2)。

## 向内的必要条件

若 $Z_R\le M$，则 $g(R)/A_R\gtrsim1/Z_R\ge1/M$ 乘固定常数，且 $D_R\le C M$。对固定 $\delta<1/100$ 在 (2) 沿列取极限，得
$$
 \liminf_R \frac{Y_{\lfloor\delta R\rfloor}}{Y_R}\ge c/M^2 .
$$
其余固定 $\delta<1$ 由单调性得到，证明 (4) 第一式。若 (3) 不成立，沿某列 $g(l)\le C R^\sigma l^{-3/2-\sigma}$ 对 $1\le l\le R$ 成立。则 $Y_R\le C_\sigma\sqrt R$，$Z_R\lesssim Y_R^2/R$ 有界，且 $Y_R\gtrsim\sqrt R$ 由临界反射得出。可是 $Y_{\lfloor\delta R\rfloor}\le C_\sigma \delta^{1/2-\sigma}\sqrt R$，与刚证的下界矛盾。这给出 (3)。

## 向外的必要条件

仍取 $Z_R\le M$ 的任意列。对所有二进整数 $t\ge1$ 同时抽取使
$$
               F_t=\lim_R \frac{X_{tR}}{t^2 X_R}
$$
存在的子列，滑动红外界给共同上界。先说明 $F_t\ge c_M/t$。由位置比较，
$$
 Y_{tR}\le Y_R+C X_{tR}/R .
$$
确实增量至多 $R^{-1}\sum_{d\le tR} d^2 g(d)$，和式由缩小三倍的立方壳控制。记 $q=X_{tR}/X_R\ge1$，因 $X_R\lesssim RY_R$，有
$$
            c t^2 R^2\le X_{tR} Y_{tR}
                       \le C q^2 X_R Y_R\le C M q^2 R^2.
$$
这给出声称下界。

在 (2) 取半径 $tR$ 与 $\delta=1/(200t)$。对固定 $t$，$D_{tR}\le C t D_R$，误差趋零，且浅层只需 $Y_R$。故
$$
       \limsup_R \frac{g(tR)}{A_{tR}}\le C M F_t .
$$
由外壳上界 $X_{2tR}\le X_{tR}+C(tR)^3 g(tR)$，得到
$$
                     F_{2t}\le F_t/4+C M F_t^2 .
$$
若某个 $F_t$ 小于只依赖 $M$ 的充分小常数，此后每次倍增都至多保留 $3/8$，与 $F_{2^j t}\ge c_M/(2^j t)$ 矛盾。每个固定 $t$ 均可先取实现下极限的子列再抽取，常数一样，故原列有 (4) 第二式。

特别地，取[轴向磁谱](exponent.md)中不增的 $S(r)\asymp X_r/r^2$。对任意固定整数 $m$，沿该列充分大的 $R$ 有 $S(2^m R)/S(R)\ge c'_M>0$，常数与 $m$ 无关。取 $m$ 依次增大再对半径作对角选择，在这 $m$ 步中 $\log(S(r)/S(2r))$ 的和一致有界。分成长度 $\lfloor\sqrt m\rfloor$ 的完整区间，至少一段的和趋零。因此出现长度趋于无穷且总降幅趋零的二进区间。这里未把固定倍数的下极限当作对任意随 $R$ 增大倍率的一致下界。

临界性通过反射下界、位置和尺度估计以及 (5) 所引的根相遇证明使用。(3) 允许早先一个较大的峰支撑当前半径的加权最大值，(4) 也还允许平坦磁谱区间。尚未由此推出 $D_R$ 逐尺度发散或全尺度平方泡图比较。
