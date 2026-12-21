# 有序相的有限环同时达到平方长度和线性半径

三维、固定 $N\ge3$ 和正紧逆温区间，场为 $hX$，$0\le h\le1$。先取正场周期体极限，零场沿 $X$ 撤场。此处只研究[有限闭环](finite.md)，既不算开链，也不算零场无限路径。以前[盒内一阶访问](../../phase-diagram/length.md)给出有序温度返回路平均长度发散，[有限环同时估计](../../phase-diagram/wick.md)控制一批环的局部占用。下面用[步数和半径的一致上界](../arm/visit.md)确定两种尾的幂次，并在一个尺度上同时保留它们。这是研究推导，待复核。

## 结论

以 $\mathcal M$ 表示平均访问强度，按原点每次有限环访问各计一份。另记 $\mathcal M^w$ 为把每份改计 $1/(N+2n_0)$，其中 $n_0$ 为全部配对数，含场腿。用 $C$ 表示被选环，$\ell$ 是格边长度，$D=\max_{z\in C}|z|_\infty$，$V_R(C)=\sum_{z\in Q_R}n_z(C)$。写 $a_h=\nu_{\beta,h}(X_0^2-Y_0^2)$。

任给 $a_*>0$ 和 $A<\infty$。若 $a_h\ge a_*$ 且 $h R^2\le A$，对充分大 $R$ 存在仅依赖上述固定参数的 $0<c<1<B$ 使

$$
 \boxed{\quad
   \mathcal M^w\big(cR\le D\le BR,\ cR^2\le V_R(C)\le\ell\le BR^2\big)
                         \ \ge\ c/R .
 \quad}                                                              \tag{1}
$$

在每个固定零场有序温度，$a_0\ge m_*^4>0$，故对所有 $R,l\ge1$ 有

$$
 \boxed{\begin{aligned}
    \mathcal M(D\ge R)&\asymp\mathcal M^w(D\ge R)\asymp R^{-1},\\
    \mathcal M(\ell\ge l)&\asymp\mathcal M^w(\ell\ge l)
              \asymp\sum_{\gamma:0\to0,\ |\gamma|\ge l}w(\gamma)
              \asymp l^{-1/2}.
 \end{aligned}}                                                       \tag{2}
$$

特别地，在按原点访问取样、给定 $\ell\ge l$ 后，$D/\sqrt l$ 紧且依概率远离零。这里指两侧尾可一致做小，未给出整条环的布朗缩放极限。对照[按场腿取样的开链](occupation.md)，两类对象的长度权不同。所有温度均有 (2) 中的上界，且上界只需 $N\ge2$。

## 二次旋转和一阶矩

下面以 $C_0,C_1,\ldots$ 表示常数。将[两次转动](../../phase-diagram/length.md#一两次旋转给出有限环的下界)用于有场态，取两个互异横轴 $Y,Z$，$W(0,y)=\nu_{\beta,h}(Y_0 Z_0 Y_y Z_y)$。转动生成元在 $X,(Y+Z)/\sqrt2$ 平面，截断在 $Q_R$ 为一，$Q_{2R}$ 外为零，邻差 $O(1/R)$。对 $B_R=\sum_{Q_R} Y_i Z_i$，其二次变分的均值仍为 $a_h|Q_R|$。对作用的负号 $S$，二次变分上界只多了场项，

$$
     \|\partial^2 S\|_\infty\le C_0(R+hR^3).
$$

分部积分给 $\nu((\partial S)^4)\le3\|\partial^2 S\|_\infty^2$ 及
$\nu(\partial^2 B_R)=\nu(B_R[(\partial S)^2-\partial^2 S])$。由 Cauchy 和 $W\ge0$，将半径缩小一倍即得

$$
   \sum_{y\in Q_R} W(0,y)\ge c_0 a_h^2 R/(1+h R^2)^2 .                \tag{3}
$$

对 $y\ne0$，[切开闭环的两次访问](../../phase-diagram/infinite.md#二闭标记同环的上界)给
$$
       W(0,y)=\frac2N\int\frac{n_y(C)}{N+2n_y}\,d\mathcal M^w .
$$
这在正场上先由有限图计数，传到极限用[闭标记尾](finite.md#闭环的误判)。去掉 $y=0$ 的有界项，得到

$$
          \int V_R\,d\mathcal M^w\ge c_1 R                          \tag{4}
$$

于 (1) 的参数范围和充分大 $R$。两根横轴只在需要读出这项下界及下面使用横向迹估计时要求。

## 局部高占用的代价

在所有参数上，由[访问上界](../arm/visit.md)对一份闭环边副本应用[删边式 (3)](finite.md#闭环的误判)，得到
$$
           \mathcal M(D\ge R)\le C_1/R,\qquad
           \mathcal M(\ell\ge l)\le C_1/\sqrt l .                    \tag{5}
$$
确实，原点每次访问用两份入射边，故可将六条边上计数之和除二。对同点两标签，[开环式 (3)](../../phase-diagram/length.md#二开环与一次额外访问)还给
$$
       \sum_{\gamma:0\to0,\ |\gamma|\ge l}w(\gamma)
                         =\frac2N \mathcal M^w(\ell\ge l),\qquad l\ge1.
$$

需要 $V_R$ 的一致高占用控制。令 $U_C=V_{2R}(C)/R^2$。由[同时加权式 (7)](../../phase-diagram/wick.md#四三维盒内不带尺度修正的尾界)，有

$$
            \mathbb E\exp\left(c_2\sum_C\min(U_C^2,U_C)\right)
                                                           \le C_2.  \tag{6}
$$

说明在正场下的一致性。该文 (5) 本就在有场有限图上用两横轴的相反边源证明。固定盒先送体积，必要时再撤场，左边只留有限长闭环再去截断。右边只用盒上横向二点矩阵。其行和至多 $C R^2$、Hilbert–Schmidt 范数平方至多 $C R^4$，由[任意块相关](../../continuity/maximal.md)逐点求和即可。以足够小的 $c/R^2$ 乘盒内一次访问为势，因而迹比较的谱范数条件及右边常数对场和温度一致。

由平移平均和包含 $x+Q_R\subset Q_{2R}$（$x\in Q_R$），

$$
 \int V_R\,\mathbf1_{\{V_R>bR^2\}}\,d\mathcal M
   \le |Q_R|^{-1}\,\mathbb E\sum_C V_{2R}(C)^2\mathbf1_{\{U_C>b\}}
   \le C_3 R e^{-c_3 b},\qquad b\ge0 .                              \tag{7}
$$

最后一步把 $U_C\le1$ 时的平方直接求和，对其余项用 (6) 中和的平方乘尾事件。特别地，$\int V_R\,d\mathcal M\le C_3 R$，并有 $\int V_R^2\,d\mathcal M\le C_4 R^3$。

## 同时截断

在 (4) 左侧依次去掉下列几部分，所有上界可用较大的 $\mathcal M$。

* $D<\delta R$ 时，$V_R=V_{\lceil\delta R\rceil}$，由 (7) 代价至多 $C_3(1+\delta R)$。
* $V_R<\delta R^2$ 时，用 $V_R\le \min(\ell,\delta R^2)$ 在该事件上积分，由 (5) 代价至多 $C_5(1+\sqrt\delta R)$。
* $D>B R$ 或 $\ell>B R^2$ 时，由 Cauchy、(5) 和 $V_R$ 的二阶矩，代价至多 $C_6 R B^{-1/4}$。

先取充分小的 $\delta>0$ 和充分大的 $B$，剩余部分至少为 $c_1 R/2$。在其中 $V_R\le B R^2$，相除即得 (1)。在零场固定有序温度上改变 $R$ 的常数倍，由 (5) 得 (2)。给定 $\ell\ge l$ 时，大半径尾由 (5) 的第一式除以 (2) 的长度下界。小半径尾可用 (7) 在半径 $r$ 处，因 $D\le r,\ell\ge l$ 蕴含 $V_r=\ell$，得到

$$
     \Pr_{\mathcal M}\{D\le r\mid \ell\ge l\}
                 \le C (r/\sqrt l)\exp(-c l/r^2) .
$$

取 (7) 中门槛为 $l/2$ 即可避免等号问题。$\mathcal M^w$ 的条件律同理。

## 长度奖励在零处的单侧大小

令 $r_\beta(t)=N\sum_{\gamma:0\to0}w(\gamma)e^{-t|\gamma|}$，只取零场。由分部求和，所有 $t\in(0,1]$ 有
$$
        0\le 1-a_0-r_\beta(t)\le C\sqrt t,\qquad
                  0\le-r_\beta'(t)\le C/\sqrt t .
$$
有序温度两式均取得所写的阶，常数允许依赖温度。第一式由 (2) 即得，第二式下界用 (1) 在 $R$ 为 $t^{-1/2}$ 的整数部分时保留一个固定比例长度带。上界在 $r k(r)\to0$ 时都可换成对应的小量，$k(r)$ 见[访问界](../arm/visit.md)。这里固定背景，只给读出的游走改权。[真实变温](../../phase-diagram/return.md#只比较返回级数)还涉及背景度数的变化，本文没有给出它的符号。
