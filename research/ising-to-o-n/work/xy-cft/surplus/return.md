# 框外回返的二荷尺度

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。记 $g_l=a_l^2,\ b_l^2=C(2\cdot0-2l e_1),\ d_l=b_l/g_l$，见[原格两阶接线 (1)–(2)](../aperture/kernel.md#两阶接线)。本页先给原格点态估计，再用于[镜像白表](../operator/escape.md)和[固定后验门槛](posterior.md)。不要求 W。

## 在近端保持两枚同号

令 $x,y\in Q_{R/100}$，$l=1\vee|x-y|_\infty$。在完整全格取普通桥 $\mu_{xy}$，质量为 $G(x-y)$。有
$$
        \boxed{\quad
            \mu_{xy}\{\pi\not\subset Q_R\}
                         \le C b_R/d_l
                         = C g_l b_R/b_l .
              \quad}                                                \tag{1}
$$
同址时 $\pi$ 是普通根闭迹。对每一坐标面 $S$ 围成该盒，按[普通开迹的混合触面界 (1)](../../embedding/association/probe-mirror.md#混合界)，
$$
       \mu_{xy}\{\pi\cap S\ne\varnothing\}
           \le \big\langle z_x z_y
                   \bar z_{\theta_S x}\bar z_{\theta_S y}
                     \big\rangle^{1/2}.
$$
可以在关于 $S$ 对称的自由耗尽上先用，取有限步前缀传触面事件，右侧即全格矩。用 $\partial Q_{\lfloor R/2\rfloor}$ 和它的镜像分别作条件，两个内区独立。任一墙角下，由[任意角度与全对齐比较 (3)](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)，同号矩的模至多为全正壁的同号矩。该项由[局部比较 (4)](../amplitude/split.md#一个局部比较)及[接线的全正上界](../aperture/kernel.md#两阶接线)至多 $C b_R/d_l$。该处只用 $x+Q_{8l}$ 内的磁化统一可比于 $a_R$，且至多为 $Ca_l$。同址直接用全正二荷中心上界。乘两侧界、开根并对六面求和，即得 (1)。调整固定的 $1/100$ 为任一小于一的常数时，可先在端距不超过可用余量的小常数倍时用本证明，端距更大时只用普通二点及固定倍率比较。

特别在 $x,y\in Q_s,\ s<R/100$ 时，因 $d_s\lesssim d_l$，
$$
       \mu_{xy}\{\pi\not\subset Q_R\}
                    \lesssim g_s\, b_R/b_s .
                                                                    \tag{2}
$$
上界对整个小盒中的端距一致。它比单镜的一荷上界 $C g_R$ 再小一个严格尺度幂。

## 镜像报告与后验阈值

在[镜像白表 (1)](../operator/escape.md#结论)的全部假设下，保留该文记号。把原格中相对整个方框的小半径仍记作 $r$，格半径 $s=\lfloor rn\rfloor$。对任意 $\beta<1$ 充分接近一，其结论可加强为
$$
        \boxed{\qquad
        \limsup_{t\downarrow0}\limsup_{n\to\infty}
               E_{\rm 网} I(A:D\mid J)
           \le C_\beta(1+T)^{C_0}
                 \limsup_n (b_n/b_s)^\beta .
               \qquad}                                             \tag{3}
$$
这里 $t$ 是小窗宽，$T$ 是报告精度乘 $X_s$ 的上限，$J$ 包括网内的真角。具体地，在该文[避开全网或离开方框 (5)](../operator/escape.md#贴面两根和出框两根)里，出盒项用本页 (2)，盒半径为 $\lfloor n/4\rfloor$，端部小盒半径为 $5s$。可先令 $r$ 充分小，其余固定倍率可改常数。得到
$$
 E_{\rm 网} E\|C_{ij}\|_{\rm HS}
           \le C g_s b_n/b_s+C_{\delta,r}t^\kappa G(i-j)
$$
于两报告根高度绝对值皆不小于 $\delta s$ 时。两根高矩、贴面计数及 $t,\delta$ 的次序不变，证明 (3)。特别地，在任一伸缩不动场，由[固定场的二荷率 (3)](../pairball/charge.md#固定场的二荷率)可将 (3) 的右侧改为
$$
                       C_b(1+T)^{C_0} r^b,\qquad b<\Delta_2 .
$$
在一般聚点按[两阶增长 (1)](../aperture/kernel.md)可用 $b<1+2\alpha$，此时网密度选用[原格面时间](../operator/cantor.md)的共同阈值。

同样在[后验门槛 (1)、(3)](posterior.md#命题)的伸缩不动场上可取 **任意 $b<\Delta_2$**。只须把该文 (5) 中的 $b_0$ 取为 $b<b_0<\Delta_2$，再用 (7)。因[二荷能量的严格余量 (1)](../pairball/charge.md#结论)，特别可取 $2\Delta<b<\Delta_2$，此时任意 $O(r^{-d})$ 批小片、$d<b$，在同一网下有至少一片超过固定后验门槛的概率趋零。当这批片本身只作线性磁迹取样，选 $d>2\Delta$ 已足使其离散窗和在二阶中逼近整片磁迹，见[局部磁角的条件投影](../clock/atomic.md#互离网的条件投影)。单片门槛没有直接控制任意多片组成的联合后验。
