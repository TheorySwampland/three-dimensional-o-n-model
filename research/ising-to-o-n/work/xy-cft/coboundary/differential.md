# 双层横向核的导数与无四次迹的相对折扣

**研究推导，待复核。** 任意有限铁磁 XY 图，加非负纵场。沿用[正场开路](../arm/vacuum.md#记号与抽路)和[双层折叠](../arm/fold.md)。以下从两层耦合下的真实横向核求导，控制已抽一条开放路径后的配分比，再用 Ginibre 将两条路径的损失相加。因而[正场折扣](../arm/fold.md#结论)可以**删去四次迹前提**，同时保留对原正场横向核的相对折扣。与[先抽纵向源路](source.md)相比，这里不支付零场二点的误差。

## 对任意内部边求导

在一张有限图上写 $s_i=(X_i,Y_i)=b(\cos\theta_i,\sin\theta_i)$，$b>0$。内部边在指数中按 $J_{ij}s_i\cdot s_j$ 计，场为 $\sum h_i X_i$，各项系数非负。置
$$
    m_i=\langle X_i\rangle,\qquad
    K(i,j)=\langle Y_iY_j\rangle,\qquad G(i,j)=K_0(i,j),
$$
其中 $G$ 只撤掉纵场。对任意四点 $a,b',i,j$ 有
$$
 \boxed{\quad
  \partial_{J_{ij}}K(a,b')
    \ge -m_i m_j K(a,b')
       -K(a,i)G(b',j)-K(a,j)G(b',i).
 \quad}                                                             \tag{1}
$$
两外端 $a,b'$ 允许非负线性组合。

记 $A=\langle Y_a Y_{b'}Y_iY_j\rangle$。由[正场的横色正相关](../arm/vacuum.md#路径对平方泡图的影响)，$A\ge K(a,b')K(i,j)$。按实颜色配对，$A$ 中 $a$ 与 $b'$ 实际相连的部分也出现在 $\langle Y_aY_{b'}X_iX_j\rangle$ 内，因其余两端间的路可由横色改为纵色而不改变权。其它两种配法先从 $a$ 抽路，在余图以撤场后的原图二点计价，其和至多为
$$
                     K(a,i)G(b',j)+K(a,j)G(b',i).
$$
故 $\langle Y_aY_{b'}s_i\cdot s_j\rangle$ 至少为 $2A$ 减去这一上界。再用[正场响应](../../lee/response.md)的纵向连通二点不超过横向二点，
$\langle s_i\cdot s_j\rangle\le2K(i,j)+m_i m_j$。相减得 (1)。此证法允许重合标签，也没有要求 $m_a,m_{b'}$ 小。

## 一条开放路径后的配分比

在原图取概率窗 $f$，假设
$$
     \max_{i\in\operatorname{supp} f}G(i,f)\le1,\qquad
          e=\max_{i\in\operatorname{supp} f}m_i\le1 .
$$
两份相同的图都取原非负场，在指数中添加 $t\sum_i f_i s_i\cdot s_{i'}$，$i'$ 是第二份的对应点。耦合后的横向核、撤场核、均值记为 $K^{(t)},G^{(t)},m^{(t)}$。两层各自取振幅削弱表 $p,q$，记 $B_{p,q}(t)$ 为在未耦合的这两张削弱图上取层间指数的期望，$B=B_{\mathbf1,\mathbf1}$。振幅在全部内部边、纵场、层间边及读数中同时使用。置 $c=K(y,f)$，$y$ 可在任意位置。

由[逐次穿层](../arm/fold.md#一条路径穿过两个副本)，对 $0\le t\le1/2$，
$$
 \begin{aligned}
 K^{(t)}(y,f)&\le c/(1-t), &
 K^{(t)}(y,f')&\le tc/(1-t),\\
 G^{(t)}(f,i)&\le 1/(1-t), &
 G^{(t)}(f,i')&\le t/(1-t),\\
        m_i^{(t)},\,m_{i'}^{(t)}&\le e/(1-t) &&(i\in\operatorname{supp} f).
 \end{aligned}                                                       \tag{2}
$$
这里第二行也只对 $i$ 在窗中要求。第一行的要点是从 $y$ 到第一次穿层位置的段在**原正场**抽取，积分后恰付 $c$，其余段每次按撤场行和付至多一。穿层 $k$ 次的总质量至多 $c t^k$。末行将最后一段合到同层原场，付至多 $e$。这些上界仅使用 $B_{p,q}/B\le1$，由 Ginibre 比较耦合导数即得。

对每根层间边应用 (1)，乘 $f_i$ 相加。由 (2)，
$$
 \begin{aligned}
 \frac{d}{dt}K^{(t)}(y,f)
 &\ge-\frac{e^2}{(1-t)^2}K^{(t)}(y,f)
       -\frac{tK^{(t)}(y,f)+K^{(t)}(y,f')}{1-t}\\
 &\ge -C(e^2+t)c .
 \end{aligned}
$$
积分后，从 $K^{(t)}(y,f)$ 中删去所有实际穿层路径。两端在同一层，需至少穿两次，故损失至多 $c t^2/(1-t)$。留下的正是第一层原正场的路径测度 $d\mu_{yf,h}(p)$ 乘上 $B_{p,\mathbf1}(t)/B(t)$。于是
$$
 \boxed{\qquad
       \int\left(1-\frac{B_{p,\mathbf1}(t)}{B(t)}\right)
                          d\mu_{yf,h}(p)\le C(te^2+t^2)c .
 \qquad}                                                             \tag{3}
$$
该比值损失只按实际路径平均控制，不能从此推出对所有削弱表的一致小量。

## 两条路径的损失相加

对两份任意削弱表，恒有
$$
          B_{p,q}\, B
                  \ge B_{p,\mathbf1}\, B_{\mathbf1,q}.                \tag{4}
$$
将 $B$ 恢复为耦合图和未耦合图配分之比，未耦合因子两侧恰好相消。耦合配分的对数关于各边强度及非负纵场单调，各混合二阶导数非负，这是用共同固定角表示纵场的 Ginibre 不等式。由 $p$ 到 $\mathbf1$ 及由 $q$ 到 $\mathbf1$ 各作直线插值。所有边场系数对这两个参数各自单调不减，混合二阶导数也非负，层间边的系数是两项的乘积。链式法则后对单位方形积分即得 (4)。因各比值介于零和一，记 $r(p)=1-B_{p,\mathbf1}/B$，得
$$
                0\le 1-B_{p,q}/B\le r(p)+r(q).
$$

取两条独立原正场路径，一条在第一层从 $f$ 到 $i$，另一条在第二层从 $i$ 到 $y$。由 (3) 先取远端为 $i$，再取为 $y$，有
$$
 \begin{aligned}
 &\sum_i f_i\iint(1-B_{p,q}/B)
                         d\mu_{fi,h}(p)d\mu_{iy,h}(q)\\
 &\quad\le C(te^2+t^2)\sum_i f_i K(f,i)K(i,y)
                +\int r(q)d\mu_{fy,h}(q)
       \le C'(te^2+t^2)c.                                            \tag{5}
 \end{aligned}
$$
第二项用了 $K(f,i)\le1$。这样只须在远端任意、近端为整窗的情形证明 (3)，无需把其中的 $f$ 换成单点。

## 传回相对折扣

再假设 $\min_{i,j\in\operatorname{supp}f}G(i,j)\ge g_*>0$ 和 $-\kappa_{4,0}(X_f)\ge d_*>0$。则存在只依赖 $g_*,d_*$ 的正数 $e_0,\delta,\lambda$，当 $e\le e_0$ 时对任意 $y$ 均有
$$
 \boxed{\begin{aligned}
          \langle Y_fY_y X_f^2\rangle_h
                        &\le (G(f,f)-\delta)K_h(f,y),\\
          K_{h+\lambda f}(f,y)&\le(1-\delta)K_h(f,y).
 \end{aligned}}                                                       \tag{6}
$$

具体地，在[折叠不等式](../arm/fold.md#折叠不等式)的单次穿越下界中，令 $D(p)=G(f,f)-G_p(f,f)$，则 $0\le D(p)\le1$。正项 $D(p)$ 前去掉 $B_{p,q}/B$ 的损失由 (5) 乘 $t$ 控制，负项直接去掉。该处原先用到平方泡图及四次迹的步骤便已全部替换。其余估计只用开路、行和、局部纵均值与折叠正性。写 $D_y=\int D(p)d\mu_{fy,h}(p)$，由[无场远腿下界](../pole/deficit.md#有限图定理)在 $f$ 内的严格性及 $G(f,i)-K_h(f,i)\le e^2/2$，有 $D_i\ge d>0$ 于窗内。一次穿越给下界 $tdc-tD_y-Ct(t^2+e^2)c$，同层上界为 $D_y+C(t^2+e^2)c$，反场误差 $Cte^2c$。因此
$$
                  (1+t)D_y\ge [td-C(t^2+e^2)]c .
$$
先固定充分小的 $t$，再取 $e_0$ 充分小，得 $D_y\ge d' c$。最后用[增加一次场](../arm/fold.md#转回响应)即得 (6)，按需要缩小 $e_0,\delta$。固定有限支撑的 $f,h$ 时，可先在充分大的自由盒保留前提的余量，再取无限自由耗尽极限。
