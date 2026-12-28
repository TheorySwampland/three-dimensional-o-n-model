# 近满盒归一把本轨道的活动系数定为八分之一

**原格推导，待复核。** 接 [C110](floor.md#结论)，本页对中位数有可比较性的一段给出常数。使用 [Z86–87](../sixshell/activity.md#在单个时刻取高度) 和 [近满盒集中 (2)](../pulse/cube.md#结论)。在同一格距上同时定义活动、原角真壁和正路径。内端荷采用中心点的约定，轨道内的真格反射可以互换共轭。

## 假设与结论

在 C110 的位置取出一条已见的三次正底轨道 $O$，$\chi\in O$。长度 $R\asymp d^{-\alpha}$ 现在作一，所有真壁在共同超滤上读取。设 $T=d^{-\gamma+o(1)}$ 是中心端近满盒的高度。明确地，取 $C=[-1,1]^3$，$C_\lambda=\lambda C$，
$$
 F^\lambda_\chi=\frac{1}{|C_\lambda|}
                 \int_{C_\lambda}E_P[Z_\chi(x)\mid S_R]\,d^3x,
              \qquad G_\chi=E_P[Y_{\bar\chi}(\infty)\mid S_R].
$$
各 $Z_\chi$ 在 $R$ 单位中归一，$Y_{\bar\chi}(\infty)$ 表共轭正点送到无穷远并乘回距离的六次方。用 (1) 中全部极限都沿同一次序的约定，要求
$$
 \boxed{\quad
      \lim_{\lambda\uparrow1}\lim
        P\left[F^\lambda_\chi G_\chi
                     \mathbf1_{\{|F^\lambda_\chi/T-1|>b\}}\right]=0
                              \qquad(b>0).
        \quad}                                                      \tag{1}
$$
例如 [共同单位](../sixshell/occupant.md#共同单位) 使用的 $T=M/a_*$，这一项本身不需要另一个中位数 $N$ 的条件。先取任一固定放大单位，再选本层实际字母使 $R$ 在 $d^{-\alpha}$ 的固定倍率内，最后按该文送放大单位。固定倍率按树步向一侧取整，倍数上盖不随外层极限变化。其余轨道内正底有相同 (1)，可同时反射。$T$ 是 (1) 的归一，不直接以原来的单点中位数 $M$ 代替。

在 Ga1 令局部项为实际触发项的负号版，见 [C108 的局部试验](width.md#将-ga1-的局部项取成同一份)。可用原来的对数幂半宽。对 C110 的三项之一，以 $f$ 表 Z86 的系数，再假定
$$
                            \limsup T |f|<\infty .                 \tag{2}
$$
例如所有允许三次正底的内端中位数均至少为 $cT$ 时，(2) 由 Z87 保证。则
$$
          \boxed{\qquad \lim T\langle v_\chi,f\rangle=1/8 .\qquad}  \tag{3}
$$
若改为 $z_0$ 本身，符号改成负号。常数中的八来自以半宽一的立方盒平均计中心高度，而在一个单位物理体积内计 $R^3$ 枚活动。

## 用同一段外路径

写 $F^\lambda=\sum_{\chi\in O} F^\lambda_\chi$，$G=\sum_{\chi\in O}G_\chi$。令
$$
  A=\{|F^\lambda/T-1|\le b,\quad G\ge d^{-\gamma+\varepsilon}\},
              \qquad X=F^\lambda\mathbf1_A,\qquad 0<b<1/4 .
$$
有
$$
     \lim_{\lambda\uparrow1}\lim P[F^\lambda G\mathbf1_{A^c}]=0,
                  \qquad \lim P[F^\lambda G]=|O| .                 \tag{4}
$$
异荷两点的真实配对趋零。要将 (1) 中的单项换成和，在 $F^\lambda_\chi$ 位于 $[T/2,2T]$ 时，其它项计入超过 $bT/2$ 的质量由 $C_b$ 倍异荷配对上盖。$G$ 太小时在每一固定 $\lambda$ 先用 [真一阶近似 (1)](../activation/floor.md#真壁上的小一阶) 对紧内点作平均，误差按 $m$ 配 $G$ 处理。具体地，先按内点位移逼近为有限和，取任意小固定精度，以各处的 $d^{\gamma-\varepsilon/2}$ 真一阶乘该门槛即可，最后撤精度。这证明 (4)。其次
$$
    0\le X\le (1+b)T,\qquad
              m_R(X)\le C_\lambda,\qquad PX\le C d^{\gamma-\varepsilon}.
$$

仍在 $S_{8R}$ 起步用 [C110 的外路径 (5)](floor.md#在第一张真壁先截高度)。其初始输入是真预测后的 $X$。在 $m_{8R}$ 下，预测有**与 $\lambda$ 无关**的界，因为可将 $X$ 放大到全部内点平均，在 $S_{8R}$ 配对时还原各内点并按固定正距计费。令 $V$ 为同一外路径在 $S_{8R}$ 的对偶函数，$\sigma>0$ 是预定的单步逼近精度。存在 $c_V\asymp1$ 使
$$
      \|V-c_V G_{8R}\|_{m_{8R}^*}\le C\sigma+o(1),\qquad
       G_{8R}=8^{-3}\sum_{\chi\in O}
                        E_P[Y_{\bar\chi}(\infty)\mid S_{8R}].        \tag{5}
$$
在 $R$ 的长度单位书写。此处在群不变部配对即可，先平均各个外点方向。式 (5) 用 [归一正乘积](../extended/ray.md#一维主项的两向乘积) 的行和 [无穷远探针的强对偶逼近](../pairball/exterior.md#作为内壁上的强对偶界)，轨道和归一包含在 $c_V$ 中。于是以 $c=8^{-3}c_V$ 写有
$$
              P(XV)=c\,P(XG)+O(\sigma)+o(1)\asymp1 .               \tag{6}
$$
配对式中总是对各固定 $\lambda,b$ 先取格距极限。最后先送 $\sigma$ 到零，再送 $\lambda$ 到一，最后送 $b$ 到零；$c$ 只需上下有共同常数，以下两边按同一 $c$ 相除。

## 内侧只留一枚

令 $Z_v$ 表 C110 的三种读数之一，$J_\theta=\sum_{|v|_\infty\le\theta R} Z_v$。对任意 $0<\theta<1$，有
$$
       \limsup |P(XV J_\theta)-P(XV)|\le C(1-\theta).              \tag{7}
$$
常数不依赖 $\lambda$ 充分靠近一、$b$ 或足够小的 $\sigma$。指明三步。

第一步，按 [C110 的大活动存在性](floor.md#所有异常都回到第一壁附近)，在 $XV\,dP/P(XV)$ 下，$B_{6R}$ 内至少一枚活动有权至多 $d^{J_*}$，例外为固定正幂。其证明在排除 $6R$ 以远的位置时只用给定 $\lambda$ 的 $m_R(X)$ 上盖。还可使整个 $B_{6R}$ 的绝对活动和超过某个固定常数后的尾贡献为 $o(1)$，由 [Z87 的同时计数 (3)](../sixshell/activity.md#近处的平移总和) 的多盒证明对 $P$ 取任意高幂，再乘路径总密度的模上界。

第二步，在同一改权下除去 $o(1)$ 的质量，$B_{6R}$ 内不可能有两枚 $|z_v|>d^{1/10}$。确实每一这样的分量中，至少有一处 $w$ 满足
$$
         |T_w|>d^{1/6}\quad\text{或}\quad
                      |\ell_{J_w}|>A_0\log(1/d).                   \tag{8}
$$
$A_0$ 为 Ga2 的高比门槛。否则分量至多 $C d^{-3\xi/2}$ 处，因能有大权的分量直径至多 $Kr$，$r=\lceil d^{-\xi/2}\rceil$，$K$ 为 Ga2 常数。故 $|T(C)|\le C d^{1/6-3\xi/2}=o(d^{1/10})$，也不能造成权取零的正尾。按 [局部小势](../analytic/nearpeak.md#两种地方门槛)，(8) 的单点 $q$ 概率至多 $d^{3\rho/4}$。只须在同心各比值不越过二倍时用 $d^{1-\tau_*/4}$ 的 $\rho$ 阶和截断余项，其余按对应盒的混合距离支付，截断精度先取充分高。

两个不同分量的见证 $w,w'$ 相距大于 $r$，各自只读对数幂半宽。对这两处真实二阶起步，再在 $S_{8R}$ 的四倍自由盒中切出各自小盒，每一对在 $m_{8R}$ 下费用至多 $C d^{3\rho/4}$。先舍 $X$ 用 $(1+b)T$，再按 (5) 用 $V$ 的对偶粗界，全部位置代价至多
$$
                      C T R^6 d^{3\rho/4}=o(1).
$$
因此除低权位置外所有活动的模之和至多 $O(R^3d^{1/10})=o(1)$，加上第一步的尾估计，得到 (7) 左侧将 $\theta$ 换成六时为零。

第三步，固定 $0<\zeta<1/4$。对 $|v|_\infty>(1+\zeta)R$ 至 $6R$ 的大活动，在估计其发生概率时将 $X$ 换成 $F^\lambda$，再撤同壁预测，还原为每个 $x\in C_\lambda$ 的内点。$V$ 按 $m^*_{8R}$ 费用计。每个内点可先在自己的 $\zeta R/100$ 小壁预测，再对该壁与活动的地方异常位置用同时切盒。后者用 $d^{1/8}$ 计，剩余总代价 $C_\zeta R^3 d^{1/8}=o(1)$。常数在所用固定 $\zeta$ 下可与 $\lambda$ 无关。对环带 $\theta R<|v|_\infty\le(1+\zeta)R$，只需估计低权位置，或用 $|z_v|$。为使 (2) 只需用在所选 $Z$，直接以它的和计费，负部用 $C R^3d^{\tau/2}$ 的逐值界。逐位置照 [C110 (8)](floor.md#单个三次系数的费用) 在 $S_{8R}$ 计费，付 $(1+b)T$，用 (2) 得上界
$$
   C T R^{-3}|f|\ \#\{v:\theta R<|v|_\infty\le (1+\zeta)R\}
                         +o(1)\le C'(1-\theta+\zeta)+o(1).
$$
各位置只用固定小壁的误差，至 $S_{8R}$ 的倍率有共同上界。送 $\zeta\downarrow0$ 得 (7)。

## 按第一壁上的真角积分

按 (2) 取极限使 $T f\to g$，由 Z86–87，$g=\sum_\psi g_\psi v_\psi$，$g_\psi\ge0$ 且轨道内相等。对于 $0<\theta<1$ 固定，先在 $S_R$ 给 $J_\theta$ 作真实预测，$\theta$ 固定时全部活动支撑严格在壁内。给任一 $0\le h\le1$ 的该壁测试，按 Z86 的同一份列有
$$
 \begin{split}
      T P[h V J_\theta]
        &= \sum_\psi g_\psi\!
                  \int_{C_\theta} P[h V F_\psi(x)]\,d^3x+o(1)\\
        &= c\sum_\psi g_\psi\!
                  \int_{C_\theta} P[h G F_\psi(x)]\,d^3x
                                      +O_\theta(\sigma)+o(1).
                                                                    \tag{9}
 \end{split}
$$
$F_\psi(x)=E_P[Z_\psi(x)\mid S_R]$，式中点读数按共同超滤逼近，等式按上极限误差理解。对 $h$ 可先限于群不变读数，下文只用这一情形。第一行对每个位置用半宽 $(1-\theta)R/16$ 的小壁，误差由 Z86 和真壁传递给 $O_\theta(T d^{\gamma+\kappa})=o(1)$。有界磁项的费用由 (5) 前的真一阶给 $C T R^3 d^{1/10}d^{\gamma-5\delta}=o(1)$，即使 $h$ 也读整张壁仍如此。单份平移列换成点制备并求积分，用 [正比例余量下的位移 (4)](../pulse/cube.md#任意严格内点的混合式) 及 [一枚点的壁读法](../extended/alphabet.md#一枚点的读法)。第二行用 (5)，再把无穷远点换回 $S_R$ 的行。此前没有把 $V$ 当作在 $S_R$ 支撑的读数。

在 (9) 取 $h=\mathbf1_A$，$A$ 如 (4)，$\lambda>\theta$。舍去 $A^c$ 的积分误差当 $\lambda\uparrow1$ 时趋零。确实轨道外的所有交叉配对已为零，轨道内只须用
$$
       \int_{C_\theta} P[\mathbf1_{A^c}G F_\psi(x)]\,d^3x
                        \le |C_\lambda|P[\mathbf1_{A^c}G F^\lambda]
                         \quad(\psi\in O).
$$
对 $h=1$，每一 $\psi\in O$ 的整项积分为 $8\theta^3$，因为同荷两点与无穷远配对为一。另一方面，由 $X=F^\lambda\mathbf1_A$ 和 $A$ 上的相对误差，
$$
     |P(XV J_\theta)-T P[\mathbf1_A V J_\theta]|
                    \le bT P[V |J_\theta|]\le C b+o(1).
$$
末步用 [C110 (8)](floor.md#单个三次系数的费用) 的同一估计，在 $S_{8R}$ 作，常数可与 $\theta$ 无关。对负活动直接用其负部总和 $C R^3 d^{\tau/2}$ 及 (5) 前的真一阶即可。

故 (6)、(7)、(9) 在依次送 $\sigma\downarrow0$、$\lambda\uparrow1$、$b\downarrow0$ 后给
$$
               \left||O|-8\theta^3\sum_{\psi\in O}g_\psi\right|
                                            \le C(1-\theta).
$$
令 $\theta\uparrow1$，轨道内各项相同，得到 (3)。这同时说明，若只保留半宽 $\theta R$ 的中心区，按 $XV\,dP/P(XV)$ 读出的活动比例在相同极限次序下恰为 $\theta^3$。
