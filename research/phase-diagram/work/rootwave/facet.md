# 化学势斜率若跳跃，接触面上磁化平方须严格凹

研究推导，待复核。三维最近邻单位球面，固定 $N\ge2$，$\beta>0$。取单平面化学势 $\mu$ 和同面实场 $hX$，令 $\mathcal P(\mu,h)$ 为[联合增压](biased.md)，$g(\mu)=\mathcal P(\mu,0)$，$e=g^*$。用 [同一平面的联合凸性](../../../ising-to-o-n/work/continuity/density-energy.md#二与齐次磁场的联合凸性)。给定实数 $\mu_0$，记
$$
     K=\partial\mathcal P(\mu_0,0),\qquad
     q_\pm=g'_\pm(\mu_0),\qquad
     b(q)=\max\{y:(q,y)\in K\},\qquad q_-\le q\le q_+ .
$$
这里 $\partial$ 为凸分析的次微分，$K$ 是紧凸集。其在第一坐标上的投影恰为 $[q_-,q_+]$，而第二坐标对称，$0\le b\le1$。因此 $b(q)$ 是按实场和偏移的支撑线定义的磁化上界，不假定两个不对易的观测在同一层有联合分布。

## 结论

若 $q_-<q_+$，则 $b(q)^2$ 在闭区间 $[q_-,q_+]$ 上**严格凹**，且 $b$ 在开区间上连续可微。更精确地令
$$
 \begin{aligned}
    L(v)&=\lim_{h\downarrow0}
               \frac{\mathcal P(\mu_0+hv,h)-g(\mu_0)}h
                =\max_{q\in[q_-,q_+]}[v q+b(q)],\\
    q(v)&=L'(v),\qquad m(v)=L(v)-v L'(v),\qquad v\in\mathbb R .
 \end{aligned}
$$
则 $L$ 实解析，$v\mapsto q(v)$ 严格递增且值域是 $(q_-,q_+)$。有
$$
 \boxed{\begin{aligned}
    \partial_\mu\mathcal P(\mu_0+hv,h)&\longrightarrow q(v),\\
    \partial_h\mathcal P(\mu_0+hv,h)&\longrightarrow m(v)=b(q(v)),\\
                  0&\le v^2 q'(v)<m(v).
 \end{aligned}}                                                      \tag{1}
$$
在开区间每个内紧段上，$b^2$ 甚至有严格负的统一二阶上界，按凹函数的分布导数理解。这里不要求 $q'$ 处处正。$e$ 若有一段非退化仿射区间，就在某个这样的 $K$ 上取得相同斜率。

取有质量温度，设 $\tau>0$ 为[零增压区间](../../../ising-to-o-n/work/continuity/charge-mass.md#定理)的右端点，$w>0$ 为该处[层谱原子](pole.md#结论)，用无场轴向核的定义。若在 $\mu_0=\tau$ 有 $q_+>0$，则 $q_-=b(0)=0$，且存在 $0<w_*\le w$ 使
$$
 \boxed{\qquad
       \lim_{q\downarrow0}\frac{b(q)^2}{2q}=w_*,
           \qquad
       \lim_{s\to\infty}s\,m(-s)=\lim_{s\to\infty}2s^2 q(-s)=w_* .
       \qquad}                                                      \tag{2}
$$
因而要排除这个端点的跳跃，只须排除正荷磁化上界的平方根起点。这里尚未排除该起点。对 XY，已有[首次抵达碰撞](landing.md)给出的整条实轴可微性。

## 沿场宽放大

先不要求斜率跳跃。$L$ 的实轴极限是有限凸函数在 $(\mu_0,0)$ 的单侧方向导数，故为 $K$ 的支撑函数。令 $L_h$ 表示上述差商。用[正场复域及相对估计](biased.md#联合复域与柱隙)，在 $\mu_0$ 的固定实邻域，$0<t\le1$ 时，$\partial_h\mathcal P(z,t)$ 对 $|\Im z|\le c t$ 全纯且一致有界，缩小 $c$ 后二阶 $z$ 导数至多 $C/t^2$。$t=1$ 时 $\mathcal P$ 本身有固定复域。因此
$$
   |\partial_\mu^2\mathcal P(z,h)|\le C/h
                 \qquad (|\Im z|\le c h)
$$
由 $t$ 从 $h$ 积到一得到。故在每个固定实 $v$ 紧段及其统一宽度的复带上，$L_h''(v)$ 有界。实轴上 $L_h$ 与其一阶导数有界，由局部 Lipschitz 及联合凸性即可。沿复直线积分得到正规族，故 $L$ 实解析且导数收敛。$q(v)$ 就是唯一极大点，给出 (1) 首行。第二行可将场换为 $t h$，对 $t$ 的差商极限为 $t L(v/t)$，实凸函数在可微点的斜率收敛即得。这里对 $\partial_h$ 求偏导时始终保持化学势固定。

若 $q_-<q_+$，由支撑函数有 $q(v)\to q_\pm$ 于 $v\to\pm\infty$。$q$ 非降且实解析，故没有常值段，严格递增。由[一阶跳跃界 (6)](biased.md#体压强的导数与一阶跳跃)有 $m(0)>0$，也可直接用解析性排除只有零高度的非退化线段。于是 $b$ 在整个开区间严格正，特别 $m(v)>0$ 于所有有限 $v$。

## 切线必须留有严格余量

固定实 $v$，对 $t>0$ 写
$$
               f(t)=\frac1{\sqrt t}\,m\left(\frac v{\sqrt t}\right)
                    =\lim_{h\downarrow0}
                        \frac{\partial_h\mathcal P(\mu_0+hv,h\sqrt t)}
                             {\sqrt t}.
$$
右端每项为 $t$ 的 Stieltjes 函数。这是[定向边的两种荷源](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)对正齐次场的 Lee–Yang 乘积。具体地，取固定周期图、固定实偏移，关于 $\zeta$ 的同面场配分为偶指数型整函数，根仅在虚轴且原点值正。设正虚根模长为 $r_j$，体积 $V$，代入场 $h\sqrt t$ 后上式右侧有限图版本为
$$
                  \frac{2}{h V}\sum_j\frac1{t+r_j^2/h^2}.
$$
取体极限及 $h\downarrow0$，按 $(1+y)^{-1}$ 重权将测度放在 $[0,\infty]$ 上，$t=1$ 的值给紧性。故
$$
             f(t)=a+\int_{[0,\infty)}\frac{d\sigma(y)}{t+y},
                      \qquad a\ge0,\quad\sigma\ge0 .
$$
由 $0\le m\le1$，$f(t)\to0$ 当 $t\to\infty$，所以 $a=0$。又 $f(1)>0$，故 $f'(1)<0$。计算 $m'(v)=-v q'(v)$，得到
$$
          -2 f'(1)=m(v)-v^2 q'(v)>0 .
$$
这给出 (1) 的严格不等式。

## 磁化上界的形状

凹函数 $b$ 在 $q(v)$ 的支撑斜率为 $-v$，不能有另一条不同的支撑斜率，否则 $q$ 会有常值段。故 $b'$ 连续且等于 $-v$。于是
$$
             (b^2)'(q(v))=-2v m(v),
        \qquad
             \frac{d}{dv}[-2v m(v)]=-2[m(v)-v^2 q'(v)]<0.
$$
这证明严格凹性，端点连续性用 $K$ 紧和 $b$ 凹即可。在 $v$ 的紧段上，最后的导数一致离零而 $q'$ 有上界，故 $(b^2)'$ 在对应 $q$ 段上每前进 $\delta$ 至少下降 $c\delta$，得到所述加强。

## 有质量的真空端点

在 $\mu_0=\tau$ 时，$g(\tau)=0,\ q_-=0$。若 $0<\mu<\tau$，则实场平方的凹性和[真空的二次系数 (2)](../../../ising-to-o-n/work/continuity/charge-mass.md#定理)给
$$
              \mathcal P(\mu,h)
                    \le\frac{h^2}{2}\sum_{l\in\mathbb Z} e^{\mu l}F_l ,
$$
这里 $F_l$ 是无偏移、无场的单分量层和。$e^{\tau l}F_l\to w$ 于 $l\to+\infty$，由[无场的谱边](diffusion.md#结论)也是严格正数。取 $\mu=\tau-s h$，固定任一 $s>0$，得
$$
                  L(-s)\le w/(2s).
$$
于是 $b(0)=0$，任意 $q>0$ 有 $b(q)\le\inf_{s>0}[s q+w/(2s)]=\sqrt{2w q}$。由严格凹性，$b(q)^2/(2q)$ 严格递减于开区间，极限 $w_*$ 存在、严格正且不超过 $w$。相应的右导数极限为 $\lim_{q\downarrow0}(b^2)'(q)=2w_*$，用上节计算得 $s m(-s)\to w_*$。再代回 $m(-s)^2/(2q(-s))\to w_*$ 即得 (2)。
