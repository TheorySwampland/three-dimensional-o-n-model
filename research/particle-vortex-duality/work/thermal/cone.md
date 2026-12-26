# 在原格低能谱锥中保留真实质量

**研究定理，推导待复核。** 三维各向同性零场最近邻自由 XY，$0<b\le\beta_\chi$。以下能量、主支动量均用格步一。写 $m=m_{\rm ax}(b)$。在每一非零整数荷 $q$ 的平面反射空间取 $g=|q|m$，在中性去真空空间取 $g=2m$，在整个真空正交补也可统一取 $g=m$。则对每个 $\eta>0$，有只依赖 $\eta$ 的原格截止 $c_\eta>0$，使联合谱满足
$$
                  \boxed{\quad
                    E\le c_\eta
           \quad\Longrightarrow\quad
             E^2\ge(1-\eta)(g^2+p_1^2+p_2^2).
                          \quad}                                   \tag{1}
$$
这里没有临界柱曲率或磁场标度假设。于是任意 $R\to\infty$，$R m\to\mu$ 的[有限能量直和](plate.md#共同的有限能量空间)上，按上述扇区有
$$
           H^2\ge|\mathbf P|^2+g_*^2,\qquad
           g_*=|q|\mu,\ 2\mu,\ \mu
$$
分别成立。荷可先在每格距的相应子空间上固定。这个结论用于[阈值谱权](weight.md)，不要求整个直和先有实现 Lorentz 变换的酉群。

## 一根轴和一个附加下界

在 $E\le b_0$ 有 $E\ge d$，其中 $d\ge0$ 可随温度或所取扇区变动。考虑额外空间动量 $p_y$，也允许只在 $|p_y|\ge k$ 上有该下界。取 $t,x$ 为时间和另一个空间坐标。所用子空间为上述全局荷或去真空空间，再附加所说的 $p_y$ 截断。对每个固定快度范围 $|a|\le A$ 和 $\epsilon>0$，在统一较小截止下，
$$
                   E\cosh a-p_x\sinh a\ge(1-\epsilon)d .
                                                                    \tag{2}
$$
若 $d$ 已大于所选截止，所论的低能谱为空。

给出[第三轴频率证明](../../../ising-to-o-n/work/xy-cft/modular/vector.md#从零快度传递第三轴的代价)在此的改动。首先在原时间方向取对应子空间稠密的局部读数 $F$，非零荷用整体角 Fourier 投影，去真空用中心化，暂不取 $p_y$ 截断。在
$\mathbb E[\overline{\theta F}\,\tau_x F]$ 中沿第三坐标的平移频率再乘 $\mathbf1_{|p_y|\ge k}$。这是相同的实格点读数在所有其余轴组上求第三坐标的 Fourier 测度，故可按[交域的指数相合](../../../ising-to-o-n/work/xy-cft/modular/tilt.md)拼接。$F$ 的荷及中心化在各轴读取时保持。真正用到下界 $d$ 的地方只有原轴的小快度盘。

具体先由[轴向低能谱锥](../../../ising-to-o-n/work/xy-cft/modular/sharp.md)选 $|p_x|\le(1+\sigma)E$。沿复快度 $\zeta=a+i\theta$，取 $t=\cosh\zeta,\ x=-i\sinh\zeta$。对任意预定大盘 $|\zeta|\le L$，先选 $\sigma$ 充分小使 $(1+\sigma)\tanh(L+1)<1$，再取各轴共同的能量截止 $b_1\le b_0$。由[四轴拼接](../../../ising-to-o-n/work/xy-cft/modular/vector.md#复快度的任意大固定圆盘)，有全纯 $G_N$，$|G_N|\le C_F$，在原轴实快度段及零点小盘内，与下式相差 $O_F(e^{-cN})$，
$$
        \int_{E\le b_1,\ |p_y|\ge k}
                     e^{-N(E\cosh\zeta-p_x\sinh\zeta)}\,d\nu_F .
$$
$\nu_F$ 是反射自配对的正谱。拼接误差指数与 $F,k,d$ 及温度无关。对足够小 $r=r_\epsilon>0$ 和 $|\zeta|\le r$，实部指数的代价至少 $(1-\epsilon/3)E\ge(1-\epsilon/3)d$。先定 $r$，再取 $L>A+2$ 足够大使三圆定理的小圆权重 $\log(L/A)/\log(L/r)$ 至少 $1-\epsilon/3$，这里可取 $A\ge1$。最后缩小结论中的能量截止至不超过 $c/2$。若 $d$ 不超过此截止，小圆的误差也被指数界吸收。三圆定理在实快度上给原格积分上界 $C'_F e^{-(1-\epsilon)dN}$。由于该处测度非负，送 $N\to\infty$ 并取稠密局部读数，便得 (2)。可先取有理快度，再作连续延拓。

## 两次用下界

第一次用[原格去真空和偶部谱隙](../mass/threshold.md#谱的下限)及[各荷配对](../mass/limit.md#不借用粒子极点的谱底)，取 $d=g$、$k=0$。交换 $x,y$ 读得
$$
                      E\ge |p_y|\tanh a
                                 +(1-\epsilon)g\,\operatorname{sech}a
                                  \qquad (0\le a\le A).
$$
取 $A$ 充分大，再取 $\epsilon$ 小，向量 $(\tanh a,\operatorname{sech}a)$ 所扫过的弧在第一象限充分密，故对任意 $\epsilon_1>0$ 在统一截止以下有
$$
                         E\ge(1-\epsilon_1)\sqrt{g^2+p_y^2}.
$$
第二次保留 $|p_y|\ge k$，用第一次的能量截止作为 $b_0$，取
$d=(1-\epsilon_1)\sqrt{g^2+k^2}$。按 (2) 在更小截止下得
$$
            E\ge |p_x|\tanh a
                  +(1-\epsilon)(1-\epsilon_1)\sqrt{g^2+k^2}
                                            \operatorname{sech}a .
$$
所有上界及截止与 $k$ 无关，可用有理 $k$ 从下方逼近 $|p_y|$。再次用第一象限圆弧，先使各损失充分小便得 (1)。乘 $R^2$ 后在任意固定物理能带取极限，再令 $\eta\downarrow0$，即得所写的直和结论。这里利用了频率的平移谱支撑，从未要求一荷谱在其质量处有原子。
