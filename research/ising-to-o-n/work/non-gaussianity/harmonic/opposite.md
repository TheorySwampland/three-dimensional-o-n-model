# 两种实场反向时的横向协方差

**研究推导，待复核。** 取[反向角谱隙](resonance.md)的零场有限铁磁球面图，$N\ge3$，两枚非负窗 $f,w$。先给任意实场 $H$，保留三根空轴 $X,Y,Z$。令
$$
  T_H(f,w)=\langle Z_f Z_w\rangle_H,\qquad
  H_\vartheta=H+u f X + v w(\cos\vartheta\,X+\sin\vartheta\,Y),
      \qquad u,v\ge0,\quad 0\le\vartheta\le\pi .
$$
这里的 $X,Y,Z$ 同时表示相应坐标方向。设
$$
            G=T_H(f,w),\qquad Q=uv\,T_{H_0}(f,w).
$$
$H_0$ 指两批场同向。以下不要求场弱、模型临界或图齐次。

## 结论

有
$$
 \boxed{\begin{aligned}
     T_{H_0}(f,w)
        &\le\min\{T_{H+u f X}(f,w),T_{H+v w X}(f,w)\}\le G ,\\
      0\le T_{H_\vartheta}(f,w)
        &\le C T_{H_0}(f,w)\min\{1+Q,\ (\pi-\vartheta)^{-1}\}.
 \end{aligned}}                                                     \tag{1}
$$
反向处第二个代价取无穷。因此
$$
       \|\operatorname{Cov}_{H_\pi}(s_f,s_w)\|_{\rm op}
                                \le C G(1+uvG).
                                                                    \tag{2}
$$
任意角度还可将 (1) 的左端横向核换成
$\|\operatorname{Cov}_{H_\vartheta}(s_f,s_w)\|_{\rm op}$，或在两端分别以模至多 $f_i,w_i$ 的逐点向量作标记，控制相应两读数的协方差。这由[仅留一根轴](../../continuity/last-axis.md#两个比较)逐对应用后按窗求和。对同向实场，只断言按加入场的原窗读两个端点的比较。

## 角核的部分分式

写 $P(x)$ 为 $H_\vartheta$ 的配分，$x=\cos\vartheta$。它只依赖此内积，由空轴的整体旋转得到。两批场的单位方向各自向空轴 $Z$ 独立转动参数 $p,q$。新内积为 $x\cos p\cos q+\sin p\sin q$，故取混合二次导数得到
$$
                  (\log P)'(x)=uv\,T_{H_\vartheta}(f,w).
                                                                    \tag{3}
$$
先设 $uv>0$。由[反向场与两荷源](../../longitudinal-zero/terminal.md#反向实场和两种荷源)，$P(-1+2y)$ 是两荷单变量生成式，额外实场仍与读出的两根轴正交。因此由[两荷实稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)有
$$
             (\log P)'(x)=c_*+
                     \sum_j\frac{c_j}{1-c_j(1-x)},\qquad
           0<c_j<1/2,\quad c_*\ge0,\quad c_*+\sum_j c_j=Q .
                                                                    \tag{4}
$$
具体地，逼近中所有根实且小于 $-1$，因为在 $y\ge0$ 上各系数非负且配分有正常数项。按 $x=1$ 处根的倒距离排降序，逐个取极限。由 (3) 其和有界，去向无穷远的根在对数导数中至多剩常数。$P$ 在整个 $[-1,1]$ 上严格正。$uv=0$ 时由连续性取限。

同向上界由[正角曲率](resonance.md#正角曲率始终至多两倍交叉强度)给出，写在该证明的行列式里，得到的是更精确的
$$
             Q\le u v\, T_{H+u f X}(f,w).
$$
确实取该处背景窗 $u f/2$、增量窗 $v w/2$ 且参数一。两份迹之和恰为 $v\langle X_w\rangle_{H+u f X}$，由在 $X,Z$ 平面作共同旋转等于右边。交换两批场得另一侧。单批场同 $G$ 比较可在另一批强度趋零时取极限。这里原证明的行列式、根表及同号导数性质在原有 $H$ 下原样适用，源反演只用空平面的两种荷。

## 反向附近

写 $D(\vartheta)=\log P(1)-\log P(\cos\vartheta)$，则 $D'(\vartheta)=\sin\vartheta\,(\log P)'(\cos\vartheta)$。由[实角代价 (2)](aperture.md#实角代价的一阶界)，在 $[\pi/2,\pi]$ 有 $D'\le C Q$，因为原实场 $H$ 在条件角图上是常数项。另一半角区间按 (4) 直接有 $(\log P)'(\cos\vartheta)\le2Q$。这给 (1) 中的逆角度项。

若 $Q=0$，由 (4) 已知结论。否则取 $d=c/(1+Q)$。对任一 $c_j$ 必有 $1-2c_j\ge d^2$，因为若相反，在 $\pi-d$ 代入该项对 $D'$ 的贡献至少为 $c'/d$，矛盾于上界。这里的 $c$ 是足够小的绝对常数。于是每项在 $x=-1$ 的值至多为它在 $x=-\cos d$ 的两倍。由 (4) 的单调性，
$$
             (\log P)'(x)\le2(\log P)'(-\cos d)
                             \lesssim Q(1+Q)
                                 \quad(-1\le x\le1).
$$
这证明 (1)。并且若 $Q(1-\cos\vartheta)<1$，(4) 直接给
$$
       T_{H_\vartheta}(f,w)\le
        \frac{T_{H_0}(f,w)}{1-Q(1-\cos\vartheta)} .
$$
特别是弱交叉响应时，允许把角转到完全反向，同时保留趋于一的相对上界。
