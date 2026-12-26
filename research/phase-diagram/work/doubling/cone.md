# 一个平面外的记录对横向二阶矩的影响

研究推导，待复核。先取任意有限铁磁球面图，$N\ge2$，$V$ 个顶点，沿单位轴 $T$ 加齐次场 $h>0$，写 $\mu$ 为真实自旋律。取横轴 $Z\perp T$，记 $\mathcal U$ 为所有自旋在 $(T,Z)$ 平面外的投影。对确定的 $|f_i|\le1$，令 $Z(f)=\sum f_i Z_i$，其中 $Z_i=Z\cdot s_i$。记
$$
              K_f=\mu(|Z(f)|^2\mid\mathcal U).
$$
则 $H=hV\ge1$ 时，对所有固定 $q\in[1,\infty)$ 有
$$
 \boxed{\qquad
         \|K_f-\mu K_f\|_q\le C_q\frac{V}{h\sqrt H} .
       \qquad}                                                        \tag{1}
$$
这里 $f$ 可为复数表。平面半径允许依位置任意变化，不要求半径有下界。这个估计也不要求有序。后文在真实有序立方体的 $h\asymp L^{-2}$ 上使用，此时 $H\asymp L$。

## 真实测试和虚测试

只证实表，复表分开取实、虚两部即可。令 $X=\sqrt{h/V}\,Z(f)$，$W=\mu(X^2\mid\mathcal U)$，$w=\mu X^2$。条件于 $\mathcal U$ 后是铁磁圆周模型，给定各点半径 $r_i$，场沿 $T$、大小 $h r_i$，边耦合再乘 $r_i r_j$。零半径的点可删去。故
$$
           C(z)=\log \mu(e^{zX}\mid\mathcal U)
$$
在 $|z|<\sqrt H$ 上有从零取值为零的单值全纯支，由[实铁磁图的锥管无零点 (1)](../../../ising-to-o-n/work/continuity/cone-source.md#实铁磁图)。确实垂直复场模至多 $r_i|z|\sqrt{h/V}<h r_i$。无条件的对数矩母函数 $C_0$ 也适用同一锥管。两者均为偶函数，实部至多 $|z|\sqrt H$，因为 $|X|\le\sqrt H$。由实部界控制较小圆盘内的模，再用 Cauchy 及偶性，
$$
  |C(z)-z^2 W/2|+|C_0(z)-z^2 w/2|
                 \le C|z|^4/H\qquad (|z|\le \sqrt H/4).
$$
在实轴和虚轴上两份对数都为实数，因为相应指数矩为实且从一出发无零。令 $z=\sqrt{2s}$ 或 $\mathrm i\sqrt{2s}$，用 $\mu\exp C(z)=\exp C_0(z)$，有
$$
                 \mu e^{\pm s(W-w)}
                            \le \exp(C s^2/H)\qquad (0\le s\le H/32).
$$
取 $s=\sqrt H/32$ 即给出 (1)。实测试和虚测试分别控制两侧，单用退火四阶矩只能直接得到二阶的相同估计。

## 单轴递增测试的二阶配对

另取单位横轴 $Y$。设 $F=F((a_i)_i)$，$a_i=|Y_i|$，取值在 $[0,1]$、逐点不减且连续可微。设有另一个取值在 $[0,1]$ 的逐点不减测试 $P\ge F$ 及数 $0<u\le1$，使
$$
                  \sum_i a_i\partial_i F \le C_0 u^{-1}P .            \tag{2}
$$
其中 $\partial_i$ 是关于 $a_i$ 的导数。假设加权度及 $h$ 有固定上界，且逐点
$$
                       \partial_i F(a)\le C_0\partial_i F(a')
                 \quad\text{若只将第 } i\text{ 个坐标增大}.         \tag{3}
$$
那么对任意 $Z=Y$ 或 $Z\perp T,Y$，任何确定 $|f_i|\le1$，$1<q<\infty$，
$$
 \boxed{\qquad
        \big|\operatorname{Cov}_{\mu}(F,|Z(f)|^2)\big|
                \le C_q\frac{V}{hu\sqrt H}(\mu P)^{1-1/q}.
        \qquad}                                                       \tag{4}
$$
常数还依赖于 $C_0,N$ 和上述上界。若 $Z\perp T,Y$，$F$ 可由 $\mathcal U$ 读出，直接用 (1) 和 Hölder，实际不需 $u^{-1}$。

现在取 $Z=Y$。由 (1)，只剩
$\mu\operatorname{Cov}(F,|Y(f)|^2\mid\mathcal U)$。固定 $\mathcal U$ 后，$a$ 对给定半径的先验密度权为两份 Ising 配分的乘积，一份用 $a_i$、无场，另一份用 $\sqrt{r_i^2-a_i^2}$、非负场。这两份配分均有格条件，因为对数关于各自振幅的异点混合导数由两条 Griffiths 不等式非负，逐点同时反向也保留格条件。给定 $a$ 后 $Y_iY_j$ 的条件均值逐点不减，而 $T_i$ 的条件均值逐点不增。故
$$
 \operatorname{Cov}(F,Y_iY_j\mid\mathcal U)\ge0,\qquad
 \operatorname{Cov}(F,T_i\mid\mathcal U)\le0 .
$$
由首式，所剩协方差的绝对值由常表 $f=1$ 的情形控制。记 $S=\sum_i Y_i$，在此平面共同转动，取 $D Y_i=T_i$、$DT_i=-Y_i$。这不改变 $\mathcal U$。对 $FS$ 和 $S$ 分别分部后相减，
$$
     h\operatorname{Cov}(F,S^2\mid\mathcal U)
       =\operatorname{Cov}(F,\sum_i T_i\mid\mathcal U)
                               +\mu(S\,D F\mid\mathcal U).
$$
振幅零点不影响分部，可在几乎处处取导或先光滑逼近。因 $|DF|\le\sum_i\partial_i F$，取平均后只需估 $\mu(|S|\sum_i\partial_i F)$。

最后这一项回到真实自旋律。只给定第 $i$ 点外的所有自旋时，单点密度相对于球面先验上下界一致。若 $a_i<1/2$，移到 $a_i'\ge1/2$ 只使 $|S|$ 改变至多二，且 (3) 控制导数。对新点平均，再计入原有 $a_i\ge1/2$ 部分，得
$$
 \mu\left(|S|\sum_i\partial_i F\right)
        \le C\,\mu\left((|S|+2)\sum_i a_i\partial_i F\right)
        \le \frac{C_q}{u}\sqrt{V/h}\,(\mu P)^{1-1/q}.
$$
末步用 (2) 及 $\|S\|_q\le C_q\sqrt{V/h}$。该矩界由共同实场转动给出，实参数 $t$ 下对数矩母函数至多
$V(\sqrt{h^2+t^2}-h)\le Vt^2/(2h)$。除回 $h$ 即得 (4)。这里并未要求原 $N$ 维模型中单轴振幅表本身满足格条件。
