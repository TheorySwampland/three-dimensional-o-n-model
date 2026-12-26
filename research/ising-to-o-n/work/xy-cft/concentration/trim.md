# 先截裁再作平面有限差

**研究推导，待复核。** 在三维自由 XY 的 $\beta_\chi$ 伸缩协变磁子列上，设实分量二点为 $\delta_{ab}|x-y|^{-q}$，无接触，$1<q=2\Delta<3/2$。不要求柱曲率上界、反演律、正边界界、磁场全格距极限或连续真场的 Markov 性。下文从[等时局域性](../isolation/spacelike.md)得到平面报告的熵界，常数与平面尺寸及规则表中实际保留的点数无关。要点是截裁与求差的顺序。

## 一张平面表

给定
$$
               2q-2<\alpha<1,\qquad d=h^\alpha,\qquad 0<h\le1 .
$$
取一张与某固定反射面平行、相距至少 $d/3$ 的平面。反射面的另一侧可先给出任意磁报告 $\mathcal H$，由那一侧的真磁场及独立噪声产生。平面上取 $n$ 个位置 $z_i$，允许重复，任一半径 $h$ 的圆盘至多含固定个位置。取支在固定圆盘内的实面窗 $\psi$，有统一二阶范数上界。每个位置可独立选择颜色 $c_i$ 和一个切向坐标轴 $a_i$。记
$$
       X_i(z)=h^\Delta \Phi^{c_i}_{\rm plane}
                              (h^{-2}\psi((\cdot-z)/h)),\quad
       A_i=\sum_{\ell=0}^K(-1)^{K-\ell}\binom K\ell X_i(z_i+\ell h a_i).
$$
不同 $i$ 可选不同的 $\psi$。取整数 $K$ 足够大、$\varepsilon>0$ 充分小。对独立标准实高斯 $\xi_i$，取
$$
                  Y_i=\sqrt{\lambda_i}\,A_i+\xi_i,\qquad
                   0\le\lambda_i\le C_0 h^{\alpha+2-q-\varepsilon}.
$$
噪声也独立于前史和磁场。则存在 $\delta>0$ 使
$$
   \boxed{\qquad
            E\,D(\mathcal L((Y_i)_i\mid\mathcal H)\Vert\gamma_n)
                                     \le C n h^{\alpha+2+\delta}.
   \qquad}                                                         \tag{1}
$$
对于 $L^2$ 单位的面窗 $h^{-1}\psi((\cdot-z)/h)$，其真实磁信号为 $h^{1-\Delta}X_i$，所以 (1) 允许精度为 $C_0 d h^{-\varepsilon}$。若平面间距 $d$、切向间距 $h$，在尺寸 $L\ge1$ 的三维盒内对所有这些平面按顺序使用 (1)，总量为 $O(L^3 h^\delta)$。按时间平移平均不会改变代价。

## 有界等时插入的输入

取固定 $\zeta>0$ 使 $\zeta<1-\alpha$，令 $R=h^{1-\zeta}$。用 $X_i^B(z)=\max(-B,\min(B,X_i(z)))$，定义
$$
              A_i^B=\sum_{\ell=0}^K(-1)^{K-\ell}
                              \binom K\ell X_i^B(z_i+\ell h a_i).
$$
对于任一带重复的指标列 $i_1,\ldots,i_m$，若 $z_{i_l}$ 离其余每个位置均大于 $R$，称第 $l$ 条标签孤立。记孤立数为 $k$。所用输入是[同一平面上的有界有限差分估计](../isolation/spacelike.md)
$$
       \left\|e^{-(d/3)H} A_{i_1}^B\cdots A_{i_m}^B\Omega\right\|
                              \le (C_K B)^m (h/R)^{K k}.           \tag{A}
$$
这里 $H,\Omega$ 是平面反射空间的能量与真空。只用 $h$ 足够小，因而 $R\gg (K+1)h$ 且 $R\ll d$。对于有界等时磁乘子其算子范数至多上确界，见[等时乘子](../coboundary/power.md#平面反射空间)。按[等时磁酉的强预解逼近](../coboundary/segment.md)与[局域磁代数](../modular/local.md)可用类空交换。二阶面窗可保持支撑余量用光滑窗逼近，先在每一张有限表取极限，等时磁场二点的行和给真二阶收敛。将 $B$ 置于有限差**里面**后，(A) 的费用中无阶乘。

## 限幅的费用

由 $q<2$ 及面上 Wick 界，$\sup_{i,z}\|X_i(z)\|_p\le C\sqrt p$，$p\ge2$。所以
$$
                   E|A_i-A_i^B|^2\le C_K e^{-cB^2}.
$$
取 $B=h^{-\eta}$，$\eta>0$ 很小。将试验分成独立噪声的两份，信号分别是 $\sqrt{2\lambda_i}A_i^B$ 和 $\sqrt{2\lambda_i}(A_i-A_i^B)$。二者相加除以 $\sqrt2$ 恢复原表，独立纯噪声也复原。由数据处理和相对熵链式公式，可先估第一份对纯噪声的条件熵，再给足隐变量估第二份，后者代价为
$$
                      \sum_i\lambda_i E|A_i-A_i^B|^2
                              \le C_{K,M} n h^M
$$
对任一固定 $M$ 成立。外端仍按真实资料平均。这里未宣称给定所有外记录以后有统一的条件尾。

## 带重复的标号和

令 $p$ 为第一份给定 $\mathcal H$ 的条件报告密度，参考为纯噪声 $\gamma_n$。在条件 Hermite 展开后用反射 Cauchy。对 $P=A_{i_1}^B\cdots A_{i_m}^B$ 有
$$
              E |E[P\mid\mathcal H]|^2
                    \le E[P\,\vartheta P]
                    \le \|e^{-(d/3)H}P\Omega\|^2 ,
$$
第一式由反射另一端的普通二阶收缩，第二式用传播距离。故由 (A)，
$$
 \begin{aligned}
     E\int p^2\,d\gamma_n
      &=\sum_{m\ge0}\frac{1}{m!}
          \sum_{i_1,\ldots,i_m}
             \left(\prod_l 2\lambda_{i_l}\right)
                    E|E[P\mid\mathcal H]|^2\\
      &\le\sum_{m\ge0}\frac{z^m}{m!}
                        \sum_{i_1,\ldots,i_m} h^{2K\zeta k},
       \qquad z=C_K h^{\alpha+2-q-\varepsilon-2\eta}.
 \end{aligned}                                                       \tag{2}
$$
在标签集 $\{1,\ldots,m\}$ 上连边，位置距不超过 $R$ 就连，包括相同位置的不同标签。每个已指定位置的可选邻居数至多 $D=C h^{-2\zeta}$。单点分量的位置加权总数至多 $n h^{2K\zeta}$。一组 $l\ge2$ 个标签连通时，选一棵生成树，根取最小标签。按树从根向外选位置，至多 $n D^{l-1}$ 种，树至多 $l^{l-2}$ 棵。丢掉不同分量之间不能相邻的条件，再按标号分划加总，得到
$$
       \log E\int p^2\,d\gamma_n
             \le n z h^{2K\zeta}
               + n\sum_{l\ge2}\frac{z^l D^{l-1}l^{l-2}}{l!}
             \le n z h^{2K\zeta}+ C n z^2 D                        \tag{3}
$$
只须 $ezD\le1/2$。这里对每组只用一次生成树计数，没有在稠密组内再展开无界磁矩的配对。由实际资料下的 Jensen，(3) 上盖所需的平均条件熵。

先取 $\varepsilon,\eta,\zeta>0$ 充分小使
$$
                \zeta<1-\alpha,\qquad
                 2\varepsilon+4\eta+2\zeta<\alpha+2-2q .
$$
再取整数 $K$ 使 $2K\zeta>q+\varepsilon+2\eta$。于是 $zD\to0$，且 (3) 两项的幂均严格超过 $\alpha+2$，得到 (1)。剩下远离零的 $h$ 直接给足磁场，用单窗二阶矩即可。
