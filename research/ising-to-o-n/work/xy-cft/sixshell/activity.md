# 以真角上的分隔清点把单个活动的三次系数压至内端高度的倒数

**原格研究推导，待复核。** 在[非磁三次主部 (1)–(2)](cubic.md#结论)的同一实际列上，固定 $0<\alpha<1/200$，$R\asymp d^{-\alpha}$。取 $Z=z_0$ 为[实际活动](../gas/component.md#各位置的权)，也可取 $|z_0|$，或 $Z=\mathbf1_{\{1+z_0\le d^J\}}$，$J>0$ 固定。位置代表可用共同私有数。$f$ 是把 $Z$ 投到半宽 $R$ 的实际真壁后，按 $R^3$ 归一的三次非磁系数，包含同一次选择的全部轨道。设 $a=|f|$。

## 在单个时刻取高度

只需讨论 $a\ge d^{\gamma+\kappa/2}$。取极限使 $f/a$ 收敛，则
$$
 \boxed{\begin{gathered}
                f/a\longrightarrow\sum_{\chi} c_\chi v_\chi ,\\
          c_\chi\le0\quad(Z=z_0),\qquad
          c_\chi\ge0\quad(Z=|z_0|\text{ 或低权指标}).
 \end{gathered}}                                                    \tag{1}
$$
每个 $v_\chi$ 是[允许出现](../extended/admissible.md#结论)的三次非磁正底，真格对称可按原来基的约定取轨道和。对任一 $c_\chi\ne0$，在 $R$ 单位将 $\chi$ 的正底与无穷远的共轭点放在同一张真壁上，记 $F_\chi,G_\chi,\mu_\chi=F_\chi G_\chi\,dP$ 如[两端 (2)](../pairball/wall.md#两端)。取任意高度列 $T_\chi>0$，只要求有固定 $b>0$ 满足
$$
                    \liminf\mu_\chi(F_\chi\ge T_\chi)\ge b .
$$
则在同一份极限下
$$
                        \boxed{\qquad
                           \limsup a T_\chi<\infty .
                        \qquad}                                    \tag{2}
$$
特别可取这一半径的中位数。若已选到[两向中位数 (1)](../extended/quantile.md#结论)的时刻，(2) 给 $a\lesssim 1/M$，这里不损失 $d$ 的任意小负幂。并不需要先取大半径的近满盒平均。若只知道所有非零方向中某一枚系数的极限非零，(2) 只对这枚荷的高度作断言。

## 近处的平移总和

取 $0<\delta<1/100$ 固定，$I=\{i\in\mathbb Z^3:|i|_\infty\le\delta R\}$，$n=|I|$。定义 $Z_i=\tau_i Z$，先在同一份真角与字母上求和。给定任意固定 $H>0$，存在固定 $K_H$ 使
$$
 \boxed{\quad
           m_R\left[\left(\sum_{i\in I}|Z_i|-K_H\right)_+\right]
                               \le d^H .
       \quad}                                                       \tag{3}
$$
在 $Z=z_0$ 时还有逐样本 $\sum_{i\in I}(Z_i)_+\le 2n d^{\tau/2}$，$\tau=1/20$。低权指标成立的位置一定有大活动。取 $r=\lceil d^{-\xi/2}\rceil$，大于 $2d^{1/2}$ 的位置两两距超过 $r$，且各自有 $D_i$。其余项总模至多 $2nd^{1/2}=o(1)$。

若出现 $k$ 个大位置，为每个 $D_i$ 用自身 $r/16$ 的起壁，四倍盒互离且包含在 $Q_R$ 内。$D_i$ 只读 $O(L^8)$ 半宽的字母，$q(D_i)\le d^{1/4}$。按[真二阶起步](../equator/remainder.md#一枚外部乘子)在每一处有 $m_{r/16}(D_i)\le C d^{1/8}$。用[同时切盒](../transmission/finite.md#一份真场上的多盒)，在四倍大自由盒中该组联合命中至多 $C_k d^{k/8}$。给定 $S_R$ 后大壁内核不变，故同样是大壁的 $m_R$ 上盖。这里只在确定名单上算未加位置选择的 $D_i$，所需私有处理各自局部；代表的选择虽可读整组，不要求其判据逐项分离。至多 $C_k R^{3k}$ 份名单，损失的总模逐格至多 $2n$。取 $k(1/8-3\alpha)>H+3\alpha+1$ 即得 (3)，例如 $K_H=2k+2$。

取 $c=1/32$ 的[有界磁扣除 (2)](cubic.md#结论) $Y_c$。令
$$
     X=\frac{R^3}{n a}
          \left(\left[\sum_{i\in I} Z_i\right]_{-K_H}^{K_H}
                              -\sum_{i\in I}\tau_iY_c\right)
$$
用实截断，私有数先在截断中保留，然后可条件平均。由 (3) 取 $H>\gamma+2$ 和 $nd^{1/10}=o(1)$，
$$
 \begin{aligned}
      \|X\|_\infty &\le C_{\delta,H}/a,\\
      \limsup m_R\left(X-W_3(t(R))\,f/a\right)&\le C\delta .
 \end{aligned}                                                      \tag{4}
$$
确实每一份平移的余项在自己的 $cR$ 壁的 $m$ 至多 $C R^{-3}d^{\gamma+\kappa}$，再传到公共壁只损失固定常数，因为可以在四倍大自由盒内切出自己的四倍盒。求和后归一，误差至多 $C d^{\kappa/2}$。把三次点移回同一中心的费用由[实际点的格差](../extended/band.md#平移误差)或同一极限上[正底位移 (5)](../pairball/wall.md#移动一个端点)给出。后一做法先按[实际行的壁识别](../extended/alphabet.md#一枚点的读法)和上游结论，将 $f/a$ 的非零极限各项换成正底点，固定小壁误差只需一次。对所有平移统一传到外壁后再取平均，不乘以 $n$。

## 只给外测作一次真实截断

在 $R$ 壁取
$$
                        B_\chi=G_\chi\mathbf1_{\{F_\chi\ge T_\chi\}} .
$$
由[真壁双侧 (3)](../pairball/wall.md#两端)，有 $m_R^*(B_\chi)\le C$ 及 $P B_\chi\le(1+o(1))/T_\chi$。各个正底点按原格、缩点、送远的共同次序读。由 (4) 可得
$$
       \left|\lim P[X B_\chi]
           -c_\chi\lim\mu_\chi\{F_\chi\ge T_\chi\}\right|\le C\delta .
                                                                    \tag{5}
$$
确实 $W_3(t(R)) f/a$ 在本壁的 $m$ 中由这些正选列逼近。对 $\psi\ne\chi$，$0\le P[F_\psi B_\chi]\le P[F_\psi G_\chi]\to0$，只用完整的异荷配对为零及逐格正性。没有假定真格点列本身严格保荷。因此只要 $c_\chi\ne0$，先取 $\delta$ 充分小，再用 (4) 第一项乘 $P B_\chi$ 即得 (2)。

最后在 (5) 单独改取 $T_\chi=d^{-\gamma+1/500}$。由[全部非磁正底的下限 (2)](../activation/floor.md#真壁上的小一阶)所取质量趋一。若 $Z=z_0$，(4) 中的 $X$ 满足
$$
            P[X_+B_\chi]\le
                \frac{C R^3}{a}(d^{\tau/2}+d^{1/10})d^{\gamma-1/500}
                         \longrightarrow0 .
$$
这里 $\tau/2-3\alpha-1/500-\kappa/2>0$。若 $Z$ 是非负的两类，$X_-$ 有同样估计，只须扣磁一项。令 $\delta\downarrow0$ 便得到 (1) 的符号。此处无需中位数的下界在所有荷之间一致，只在固定的有限组三次层检验。

若要一个不指定子列的版本，在每一时刻给所有允许正底取上述正质量门槛，且各门槛都在 $[d^{-\gamma+\eta},d^{-\gamma-\eta}]$，其中 $0<\eta<\kappa/2$ 固定。则 $a\le C \max_\chi T_\chi^{-1}$。否则经反例子列可设 $a\ge d^{\gamma+\kappa/2}$ 且 $f/a$ 有极限，取其中一个非零方向就与 (2) 矛盾。若某些荷的真实中位数没有所要求的上盖，可以先截小其门槛。本项并未比较两种方向的中位数。
