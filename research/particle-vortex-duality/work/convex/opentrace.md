# 正质量开盒的内部热均值

**研究引理，推导待复核。** 用原 GG 的共同中心，$r>0$，$s\in[1,S]$，$t=s/r^2$，$S$ 固定。在[真实有限格的开盒比较](../guard/open.md#开盒)中取物理边长 $A r$ 的立方 $D$，$A\gg1$。再取同心的内立方 $D'$，边长 $(1-\eta)Ar$，$0<\eta<1/8$ 固定。站点按最细格 $\epsilon=d5^{-N}$ 取整。记 $0$ 为原周期真空，$1$ 为开盒真空，后者保留 $D$ 的全部 Maxwell 项，只在 $D'$ 保留标量，标量作用保留全部站点对角势，跳跃只在两端都在 $D'$ 的键上。可按[开盒的极限构造](../guard/open.md#从一张环面取得)先给 $D'$ 外模长加质量到无穷，再令 $D$ 外 Maxwell 精度趋零。正文的局部估计对两项放宽的有限参数也成立。

## 结论

用 $D$ 中心为坐标原点，取非负光滑 $\phi$，在边长 $(1-2\eta)A$ 的立方内支撑，$\|\phi\|_\infty\le1$。置
$$
           U=\frac1{er^2}T_N(\phi(\cdot/r)).
$$
则对每个固定 $m>0$，
$$
   \boxed{\quad
       0\le\limsup_{r\downarrow0}\limsup_{N\to\infty}
            \limsup_{\rm vol}\ \big[E_0 U-E_1 U\big]
                                \le C_{m,\eta,S} A^{-m}.
       \quad}                                                      \tag{1}
$$
对 $s$ 在所列段上一致，各 $A$ 固定 $\phi$ 后送 $r$。有限格左差已非负，由[两参数的径向随机序](../diagonal/quadratic.md#两参数的副本比较)给出。极限用充分大的共同容许偶环面，允许冻结中心及趋零的质量误差。这里不假设开盒的完整场律有连续极限。下文证明上界，只需给 $E_1 U$ 一侧的下界。

## 停止高度与余地

选 $B_0$ 充分大，取
$$
         a=a_h=d5^{-h},\quad
         t=\frac{2B e^2}{a},\quad B_0\le B\le5B_0,\qquad
         g=e\sqrt a,\quad \mu=a\sqrt t=\sqrt{2B}\,g,\quad
         \ell=-\log g .
$$
先固定 $A,\eta,S,B_0$，再选[高处锐窗](action.md#任意固定的质量增量与锐窗)，最后送 $r\to0$。因此 $a\asymp_{B_0,S}r^2$。物理盒的余地取 $\eta A r$ 的充分小固定倍。在 $h$ 层有远大于任意固定倍 $\ell^4$ 的格步余地。用 $D'$ 内逐次缩小的盒容纳标记、共同小规范、积分标量盒 $\Lambda$ 和热窗支撑，彼此留上述余地。可舍入成完整的 $\ell^4$ 级块。以下各步在开盒的有限参数实现中进行，标记外的额外作用只进入保留因子。尺度小于固定物理长度时需要核对以下输入。

* 按[平面波的收缩标记](../guard/wave.md#给定粗层时原窗的局部分解)，停在任意 $j\ge h$ 时，移除几何及实际增广所需的额外宽度均至多 $C a_j(1+\ell_j)$，$\ell_j=-\log g_j$。故每次停在当前 $j$ 时，都能把原格非齐次项完全留在深保留区。共同物理支撑只会缩小。
* [真实标量点界与块界 (1)–(2)](../guard/half.md#结论)对正质量统一。按[开盒守卫](../guard/open.md#守卫不受外部精度影响)，各项只对支撑严格在 $D$ 内的读数使用，即可保留此前的理想标量混合矩序和真面的次高斯参数。因而在所需内盒上，局部的真实模长、分割、块均值和[反射规范的点界与块均值](../gauge/massive.md#规范与矩界)均成立。确实理想递推只读下属细胞和填面，真面平均只用后代，反射延拓只读本盒，取并集的站数为 $O_{A,B_0,S}(a_j^{-3})$。由此 $Z_j$ 和 $A_j/g_j$ 的各固定阶矩一致有界。任何规定的守卫失败概率仍小于 $g_j$ 的任意固定幂。这里不要求围绕读数放下一只固定边长 $d$ 的立方。
* 用[条件密度的局部替换 (4)–(5)](../current/heavy.md#条件密度的局部替换)只积分 $\Lambda$ 内标量。所需距离为 $C_J\ell$ 格步及标记余地，前者在本页实际的 $\eta A r/a$ 中有余。每个误差只乘不超过固定物理盒的格点数及给定次幂。故可用其中的 $d\mathsf m(y)$ 和未加软惩罚的标量条件概率 $\pi_y^0$，逐站圆盘 $|Z|\le\ell^3$，外部 $y$ 给定。$d\mathsf m$ 是质量 $1-O(g^J)$ 的正测度，规定误差幂 $J$ 可预取充分大。真实截断积分与这份条件积分在平均下相差 $O(g^J)$，对圆盘内固定阶多项式也成立，略增 $J$ 即可。

## 带权热插入

记 $F(x)=\phi(x/r)$，$\nu=5^{N-h}$，使用[不重排的热插入](../diagonal/insertion.md#定义与场界)。两份期望之差可以在 $T_N(F)$ 上直接作。停于 $h$，
$$
    (E_0-E_1)U=
       \frac1{e r^2}(E_0-E_1)
                       \sum_q C_h^\flat(q;F) +o_{B_0,A,\eta,S,\phi}(1).
                                                                    \tag{2}
$$
这里 $o(1)$ 按 (1) 的顺序读取。确实，逐层使用[中心涨落和近步修正](../guard/contact.md#条件投影)，各步的零数据常量及原中心相同，严格消去。中心涨落在第 $j$ 层单独停止，由上一节的几何和守卫给指定任意幂误差，最细层的越窗模长按同一理想矩序处理。

对其余步差 $D_j^\flat$ 用该节的同表抵消。在活跃真表上，单站的修正至多
$C_{B_0}a_j g_j^{4-\alpha}\ell_j^C$，齐次抵消再给 $C_\phi a_j/r$，其中 $0<\alpha<1/2$。所用输入界和[移动质量的跨层读数](../gauge/asymptotic.md#跨层读数)相同。故按热归一后的总误差至多
$$
          \frac{C}{r^2}\sum_{j\ge h}
                (r/a_j)^3 a_j g_j^{4-\alpha}\ell_j^C\,a_j/r
                    \le C' a^{1-\alpha/2}\ell^C .
$$
截尾的影响用单开关指数界和上述局部余地。这样证明 (2)，没有单独估计未中心化热场乘整个高处失败指标。

令 $\Omega$ 为覆盖热窗及余地的粗立方，严格位于 $\Lambda$ 内，$V=\#\Omega$，$V\asymp\#\Lambda\asymp(Ar/a)^3$。在两份积分中，按[层数据展开 (5)](../gauge/mean.md#插入的层数据展开)及[移动参数版本 (3)](../gauge/asymptotic.md#跨层读数)，
$$
   \frac1{e a^2}\sum_q C_h^\flat(q;F)
          =Z^{\mathsf T}P(y) Z+O_{B_0}(V g^{2-\alpha}\ell^C) .
                                                                    \tag{3}
$$
这里把 $Z$ 写成两实分量，在共同小规范中取
$$
   P(y)=\nu^{-3}(W_\nu+g L_{\mathcal A})^\ast
                     F(W_\nu+g L_{\mathcal A}),\qquad
                         P_0=\nu^{-3} W_\nu^\ast F W_\nu ,
$$
$W_\nu$ 是到最细站的自由插值，$L_\mathcal A$ 是经典标量插值对实角 $g\mathcal A$ 的一次系数，$F$ 取最细站的实际权重。解释此取法。原经典项逐最细站为临界解模方。零标量解及相位协变使标量场展开到二阶只有标量一次及标量一次乘一角，二阶项给上述 $g L_{\mathcal A}$。再平方并保留该项自身的平方，误差每站加 $O(g^2\ell^C)$。插值的经典负质量改动为 $O(a^2\ell^C)$。其它各层的插入按所引 (3) 的求和，数据方向只在后代多乘 $0\le F\le1$。因此 $P(y)\ge0$，$\|P_0\|\le C$，$\|P(y)-P_0\|\le C g\ell^C$，一次项只在两个实分量之间有矩阵元。各核有到胞的指数尾，均可在 $\Omega$ 内截断两端，变动小于指定幂。这里保留每个后代上的权重，未用 $O(a/r)$ 的误差替代细胞内的变化。

## 开盒内的单侧估计

按[条件协方差的记号](../gauge/massive.md#hessian-的分解)，取
$$
      H=(A_\nu)_{\Lambda\Lambda}+\mu^2I,\quad G=H^{-1},\qquad
      M=\partial_Z^2 V_0=H+L_y+T_0+U_0 .
$$
在 $d\mathsf m\,d\pi_y^0$ 下用尖括号记平均。该页 (2)–(5) 的输入在此处不变，具体为
$$
 \begin{aligned}
       &-C_{B_0}g^2 H\preceq T_0\preceq C_{B_0}g^2 H,\qquad
        \langle U_0^2\rangle\preceq Cg^4 I,\\
       &\operatorname{Tr}G\le CV,\quad
        \operatorname{Tr}G^2\le C V/\mu,\qquad
        \langle\|G L_y G\|_1\rangle\le C Vg/\sqrt\mu .
 \end{aligned}
$$
$\|\cdot\|_1$ 为迹范数。这里只用角及标量局部四阶矩、Hessian 的逐项估计和[迹不等式](../gauge/massive.md#迹估计)。这些估计不要求边界有正的固定物理距离，$V$ 的固定倍关系也可取独立于 $A,B_0$。上式中 $C$ 独立于 $B_0$。

用[分部积分的协方差下界](../gauge/massive.md#上下两个协方差界)，无须惩罚，也不需要内站均值的小量。具体地，令 $\chi$ 为圆盘积截尾，在半径 $\ell^3/2$ 内全为一，各坐标在 $3\ell^3/4$ 及以外为零。对 $Z-G\chi\,\partial_Z V_0$ 作二阶矩，截尾导数只在罕见集。由上节的条件替换及实际守卫，这些误差在平均下小于预定任意幂。因此
$$
 \begin{aligned}
  \left\langle Z^{\mathsf T} P(y)Z\right\rangle
    &\ge\left\langle\operatorname{Tr}
          P(y)[G-G(M-H)G]\right\rangle-o_{B_0}(Vg)\\
    &\ge\operatorname{Tr}P_0G-C Vg^2/\mu-o_{B_0}(Vg).
 \end{aligned}                                                      \tag{4}
$$
最后一步，$L_y$ 只在交叉分量上，故与 $P_0$ 配迹为零，同样 $P(y)$ 的一次项和 $G$ 配迹为零。剩余乘 $L_y$ 的项代价至多 $C Vg^2\ell^C/\sqrt\mu$。$T_0$ 项至多 $C_{B_0}Vg^2$，$U_0$ 项用 $\langle\|G U_0 G\|_1\rangle\le Cg^2\operatorname{Tr}G^2$。

## 自由边界误差

令 $G_\infty=(A_\nu+\mu^2 I)^{-1}$。对 $\Omega$ 内任意 $x$，距 $\Lambda$ 外至少 $d_0\ge c\eta A/\mu$ 格步。对任一固定 $m'$，
$$
      0\le G_\infty(x,x)-G(x,x)
                \le C_{m',\eta}\mu A^{-m'} .                        \tag{5}
$$
确实左差矩阵半正定，由延零后缩小极大化域得到。将 $v=G_\infty\delta_x$ 乘上一枚半径 $d_0/2$ 的切口，中心 $d_0/4$ 内为一。极值损失等于 $v$ 乘补切口 $\theta$ 的能量。因 $\theta(x)=0$，展开
$$
   \langle\theta v,(A_\nu+\mu^2)\theta v\rangle
       -\langle\theta^2 v,(A_\nu+\mu^2)v\rangle
$$
仅留切口二次差，第二项为零。由 $A_\nu$ 的指数尾，绝对值至多
$$
        C d_0^{-2}\sum_{|y-x|\ge d_0/8}|v(y)|^2
                       +C e^{-c d_0}\|v\|_2^2.
$$
按[自由核的低频下界](../gauge/green.md#粗协方差和插值)，
$\widehat A_\nu+\mu^2\ge c(|p|^2+\mu^2)$。各高阶导数有界，一阶导数是 $O(|p|)$，均由指数尾及偶性。对倒数求 $k$ 阶导数，绝对值至多 $C_k(|p|+\mu)^{-2-k}$，故 Plancherel 给 $\sum |y-x|^{2k}|v(y)|^2\le C_k\mu^{-1-2k}$。即得 (5)。从而 $\operatorname{Tr}P_0(G_\infty-G)\le C_{m',\eta}V\mu A^{-m'}$，因为 $P_0$ 可限于 $\Omega$，尾部无关。

## 相减

在周期真空，(3) 右侧二次型的期望有上界
$$
                 \operatorname{Tr}P_0 G_\infty
                        +C Vg^2/\mu+o_{B_0}(Vg).
                                                                    \tag{6}
$$
这是[大质量平均迹 (6)](../gauge/asymptotic.md#正质量端的平均迹)的带权形式。为避免在半径 $Ar$ 的盒上使用该页要求固定物理距离的上界，先按平移不变性平均。将 $F$ 在各粗胞的每个后代偏移分别求和，除以 $V$ 得一张单胞内、值在 $[0,1]$ 的权重。把该权重铺到一只固定物理边长的立方内部，按粗胞数平均。用该页固定物理余量的迹估计，对带权 $H_2,H_3$ 相同适用。所需界仅为二次型的范数、两实分量的结构及指数尾，均不依赖单胞权重。最后乘回 $V$ 即 (6)。这里平移的是原来 (3) 左侧的逐胞插入，故不要求角的规范选择保持平移。

用 (4)–(6) 于 (2)–(3)。因
$$
          \frac{a^2 V}{r^2}\le C A^3 r/a,\qquad
           \frac{g^2}{\mu^2}=\frac1{2B},\qquad
                    \frac{r\mu}{a}=\sqrt s ,
$$
先送体积、格距和 $r$ 的上极限至多
$$
                    C_S A^3/B_0+C_{m',\eta,S} A^{3-m'}.
$$
对每个 $A$ 可令 $B_0$ 任意大，因为实际两份原格期望均不依赖停止高度或锐窗。再取 $m'\ge3+m$，证得 (1)。
