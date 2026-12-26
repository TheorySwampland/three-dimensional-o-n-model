# 相隔两段的异号荷源与化学势增压下界

**研究推导，待复核。** 三维最近邻单位球面，固定任意有限 $N\ge2$。取 $\beta\in\mathcal D_N$ 且 $m_*(\beta)=0$。$G$ 是严格零场偶周期极限的点积。沿用[化学势与实场比较](../neutrality/plateau.md)中的单平面化学势增压 $g$、实场磁化 $M(h)$ 与
$$
       \chi(h)=M(h)/h,\qquad r(h)=(hM(h))^{-1/3},
         \qquad C(r)=\chi(h(r)).
$$

## 结论

令 $R$ 为充分大实数，$\ell=\log R$，$L=\lceil 40 R\ell\rceil$，$a=R^3g(1/R)$。当 $a\le 1/2$ 时有
$$
 \boxed{\qquad
       G(8Le_1)\ \lesssim\ \frac{C(R)}{R^3}\,a^{17/13}\ell^{1/2}.
      \qquad}                                                      \tag{1}
$$
因此不再限制 $a$ 时也有
$$
 \boxed{\quad
       g(\mu)\gtrsim
               |\mu|^{64/17}\log^{-65/34}(1/|\mu|),\qquad
       e(v)\lesssim |v|^{64/47}\log^{65/94}(1/|v|).
       \quad}                                                       \tag{2}
$$
这里 $e=g^*$。确实在 (1) 用[轴下界 (3)](../../../ising-to-o-n/work/periodic-threshold/chord.md#一轴向读数和标签链) $G(8Le_1)\gtrsim L^{-2}$ 得
$$
      a\gtrsim (R/C(R))^{13/17}\ell^{-65/34}.
$$
再用 $C(R)\lesssim R^2$，得 (2) 首式。$a>1/2$ 时自动满足。对偶化时有正贡献的正 $\mu$ 满足 $\mu^{47/17}\lesssim v\log^{65/34}(1/\mu)$，按 $\mu\le v$ 与否即得次式。对每个固定有序点，(2) 也由[正刚度](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/stiffness.md#结论)直接成立。

这将任意分量的[全尺度指数](../neutrality/sum.md)从 $34/9$ 降到 $64/17$ 并付对数。XY 另有[更强的逐截面估计](../../../ising-to-o-n/work/lee/series.md#化学势压强与横向质量)。下面不要求偏移后的横截面单调，也不把化学势当作真实温度。

## 随机层与源表

在边长为 $8L$ 倍数的周期立方盒，按[整层抽稀](thinning.md#随机启用整层)取时间段，长度 $8L$，独立入选概率
$$
                         f=\tfrac12 a^{1/13}.
$$
令 $S$ 为入选段的并。每当入选段后紧跟未选段，在入选段内取中间 $2L$ 层的所有点 $i$，配给下一段相同位置 $j=i+8Le_1$。记这些有序对为 $E$，全部 $j$ 为 $B$。每个点至多作一次首点和一次末点，$\mathbb E\#E=f(1-f)V_0/4$，$V_0$ 为体积。令
$$
           u=t\mathbf1_S,\qquad v=t\mathbf1_B,\qquad 0<t\le1 .
$$
记 $F,a_i,b_j,A_{il},W_{ij},K_{ij}$ 如[稀疏荷源](thinning.md)。下面用平均
$$
        \langle U\rangle_E=
              \frac{\mathbb E\sum_{(i,j)\in E}U_{ij}}{\mathbb E\# E},
             \qquad
        w(t)=\langle \sqrt{K_{ij}}\rangle_E .
$$
取 $h=2\sqrt f\,t$，$x=R^3 hM(h)$。体积趋于无穷时，实场量取其平移不变极限。缩写 $b=a/R^3$。

## 以转移范数付出化学势

在 $0<t\le1$ 上一致有
$$
  \limsup \frac{\mathbb E\sum_i a_i}{f V_0}
   =\limsup \frac{\mathbb E\sum_j b_j}{f V_0}
   \lesssim b .                                                       \tag{3}
$$
确实两和均不超过 $F$。给每张入选表，在时间层上取实表 $\phi$，在 $S$ 取 $L/R$，在 $B$ 取 $-L/R$，相邻层差至多 $1/R$。可令其余各未选段在两端由邻接入选段线性降至零，再在中间按需降至 $-L/R$，也可直接在相邻的指定值间线性内插并于长空段中部置零。差非零的层间至多为入选段数的 $C L$ 倍。逐点荷守恒允许把两源换成 $e^{-\phi}u,e^\phi v$，同时在各时间键加相应差值的化学势。

设横截面面积为 $V$，时间周期长为 $n$。无源一步转移记为 $K_\sigma$，$\sigma$ 是该步的化学势。由[整数荷分解](../../../ising-to-o-n/work/continuity/density-energy.md#一扇区和横截面的拼接)，其范数为正，$\log(\|K_\sigma\|/\|K_0\|)$ 为偶凸函数。在乘积迹中，各层的源乘法算子范数至多 $\exp(V e^{-L/R})$。一份转移用迹范数，其余用算子范数，无源分母至少为 $\|K_0\|^n$。迹范数与算子范数之比至多 $e^{C V}$，可直接以对角核积分上控前者，以常数测试下控后者。故
$$
 \frac{\mathbb E F}{nV}
    \le C f V^{-1}\log(\|K_{1/R}\|/\|K_0\|)
                               +e^{-L/R}+C/n .
$$
先固定 $R$ 送边长趋于无穷。首项极限为 $C f g(1/R)$。由[先前全尺度界](../neutrality/plateau.md#增压与定荷能) $a\gtrsim R^{-7/9}$，余下的 $R^{-40}$ 可吸收。得到 (3)。这里特别用到只有入选段及其附近才需付化学势。

## 沿异号射线积分

令 $C_0=C(R)$。在
$$
                 a^3\le x\le x_*:=a^{10/13}
$$
上，相配的 $r$ 属于 $[R,R/a]$。由[平台估计 (2)–(4)](../neutrality/plateau.md#两个场端的估计)，
$$
  \chi(h)\asymp C_0,\qquad
  \delta(h)=1-h M'(h)/M(h)\lesssim x^{2/5}+(a^3/x)^{1/5},
         \qquad \xi^2(h)\lesssim R^2(1+a/x) .
$$
由 (3) 和[抽稀估计 (2)](thinning.md#随机启用整层)，
$$
 \begin{aligned}
      \limsup\langle b_j\rangle_E
           &\lesssim R^{-3}\min(a,x/f),\\
      \limsup\left\langle\sum_l A_{il}\right\rangle_E
           &\lesssim R^{-3}\frac{x}{f}\,D(x),\\
      D(x)&=x^{2/5}+(a^3/x)^{1/5}
                         +f^{-1}\sqrt{(x+a)\ell}.
 \end{aligned}                                                       \tag{4}
$$
固定正场的二阶矩及导数取体极限，可用[正场尾与切面](../disorder/overlap.md#正场尺度)及[实场谱](../rootwave/window.md#结论)。在更大的 $t$ 上，(3) 也给第二行左端至多 $C b$，因 $\sum_l A_{il}\le a_i$。

以 $t_0,t_*$ 对应 $a^3,x_*$。由[射线微分 (4)](thinning.md#一次只动一种符号)和 Cauchy，
$$
 |w'(t)|\le \frac2{t^2}
        \sqrt{\left\langle \sum_l A_{il}\right\rangle_E
                            \left\langle b_j\right\rangle_E}.
$$
在 $t=1$，由 $K_{ij}=W_{ij}\le a_i$ 得 $\limsup w(1)\lesssim\sqrt b$。从一积分到 $t_*$ 再付至多 $C b/t_*$。在余下区间用 (4)，由 $1\le d\log x/d\log t\le2$ 及 $t\asymp\sqrt{x/(f C_0 R^3)}$ 得
$$
  \limsup w(t_0)
     \lesssim \sqrt b+\frac b{t_*}
       +\sqrt{\frac{C_0}{R^3}}
          \int_{a^3}^{x_*}\sqrt{\min(a,x/f)\,D(x)}\ \frac{dx}{x}.
                                                                        \tag{5}
$$
积分从有限盒取上极限合法，因为固定 $R$ 后 $t_0>0$，各右端均可用 $\mathcal A\le\sum a_i\le F$ 和一致的配分上界控制。

在 (5) 末项的平方根内，第一幂次的最大值为 $a x_*^{2/5}=a^{17/13}$。第二项在 $x=fa$ 取最大值，至多 $C a^{18/13}$。最后一项在 $x=x_*$ 至多为 $C a^{17/13}\sqrt\ell$。各段可按几何级数积分，惟 $fa\le x\le a$ 上的常数部分另付 $O(1+|\log a|)$，该部分在根号内仅为 $O(a^{1+1/2-1/13}\sqrt\ell)$，足够吸收。若 $fa<a^3$，只需限制到相交部分。又
$$
     b/t_*\lesssim\sqrt{C_0/R^3}\, a\sqrt{f/x_*}
                   \lesssim \sqrt{C_0/R^3}\,a^{17/26}.
$$
因 $C_0\gtrsim R^{9/8}$，$a\gtrsim R^{-7/9}$，同一上界控制 $\sqrt b$。至此得
$$
     \limsup w(t_0)\lesssim\sqrt{C_0/R^3}\,a^{17/26}\ell^{1/4}.
                                                                    \tag{6}
$$

## 从低端回到严格零场

固定 $t_0$，先把第二表增到 $t_0\mathbf1$，再把第一表增到 $t_0\mathbf1$。每一步用[单表积分 (3)](thinning.md#一次只动一种符号)，对端点对平均用 Cauchy。前两种表上，$i,j$ 的一阶导数平均均至多 $C t_0 C_0$ 加趋零误差。这由[抽稀估计首行](thinning.md#随机启用整层)除以 $t_0$ 得到，因两点在各自的表中均为活动点且配对无重用。末表同一结论来自齐次实场 $2t_0$，用 $\chi(2t_0)\le\chi(2\sqrt f\, t_0)$。故 $w(t_0)$ 换成齐次实场下 $\sqrt{(T+H)(8Le_1)}$，上界只须加 $C t_0 C_0$，其中
$$
              t_0 C_0\lesssim \sqrt{C_0/R^3}\,a^{3/2}f^{-1/2}.
$$

先送周期边长趋于无穷。由[沿齐向实场撤场 (3)](../neutrality/shoulder.md#任意分量的撤场费用)，与零场 $\sqrt{2G(8Le_1)/N}$ 的差至多
$$
           C\int_0^{2t_0}\chi(s)\,ds
                    \lesssim M(2t_0)\log R \lesssim t_0 C_0\log R .
$$
末一步之前使用[零磁化实场弱幂](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/bubble.md#结论)，先在 $[0,(2t_0)^{250}]$ 积分，再用 $M$ 不减。$t_0$ 至少为 $R$ 的固定逆幂。若 $a^{3/2} f^{-1/2}\ell>a^{17/26}\ell^{1/4}$，则 $a\gtrsim\ell^{-13/14}$。由[轴向平均](../../../ising-to-o-n/work/periodic-threshold/chord.md#一轴向读数和标签链)及 $X_R\lesssim C_0$，
$$
          G(8L e_1)\lesssim X_R/(R^2 L)
                              \lesssim (C_0/R^3)\ell^{-1},
$$
这里用[盒和的滑动比较](../disorder/overlap.md#取零场和正场的几何平均)。而 $a^{17/13}\ell^{1/2}\gtrsim\ell^{-5/7}$。故这时 (1) 也成立。其余情形把撤场误差吸收进 (6)，平方即证 (1)。
