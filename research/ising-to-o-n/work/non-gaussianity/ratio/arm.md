# 用两点的实际下降计算普通单臂的相对损失

**研究稿，待复核。** 三维最近邻临界自由 XY，取磁窗 Wick 反设 W。用[普通臂](../../xy-threshold/arm.md)的全格一访概率 $P(v)$ 及
$$
   g_r=G(re_1),\qquad b_r=\sqrt{K(re_1)},\qquad
   q_r=b_r/g_r,\qquad a_r=X_r/r^3,\qquad
   t_r=P(re_1)/g_r,\quad \tau_r=P(re_1)/a_r .
$$
$r,R,s$ 以下取二进，$\log$ 在本页取底二。对端点 $R$ 仅要求 $g_R\ge c_0 a_R$。对中间半径及小端点暂不要求任何比较。

## 按磁化率付费

对每个 $\epsilon>0$，
$$
 \boxed{\qquad
  \frac{\tau_s}{t_R}\lesssim_\epsilon
            (R/s)^\epsilon\left(\frac{a_s s}{a_R R}\right)^{1/2}
                   \qquad(1\le s\le R).
 \qquad}                                                            \tag{1}
$$
因 $g_s\gtrsim(R/s)g_R$，还有
$$
           \frac{t_s}{t_R}\lesssim_\epsilon
           (R/s)^\epsilon\left(\frac{a_s s}{a_R R}\right)^{3/2}.
                                                                    \tag{2}
$$
若 $g_s\gtrsim a_s$ 也成立，(1) 的 $\tau_s$ 可换成 $t_s$。这把[大信号密度的两种步长 (5)–(6)](../../embedding/association/peak.md#两个磁化率纪录之间)与区间内的实际增长合用。即使纯接触列存在，在磁化率接近最快增长的每段上，单臂相对损失都只能很小。

### 两种端点

固定 $0<\delta<1$。将 $s=2^i$ 后、$R=2^n$ 前的 $X_{2^j}/2^{\delta j}$ 纪录排成表，纪录只与 $i$ 以来的值比较，并在首尾加入 $i,n$。除首点外，每个表内半径 $v$ 有 $g_v\gtrsim_\delta a_v$ 及任意固定倍率比较。对 $R$ 用假设；对其它点，仅用 $X_v\ge 2^\delta X_{v/2}$。由外半壳得 $g_{v/2}\gtrsim_\delta a_v$，在 $v/4$ 上有反向的上界，由对数凸性推到任意固定大倍率。

有表内两点 $u<v$，可用
$$
        t_v\gtrsim (u/v)\tau_u .
                                                                    \tag{3}
$$
若 $v/u\le 2^M$，$M$ 为预先固定的任意正整数，$u$ 充分大且 $g_u\gtrsim_\delta a_u$，则
$$
                         t_v\gtrsim \tau_u                           \tag{4}
$$
的常数与 $M$ 无关，起始半径可以依赖 $M$。这两式是所引[大信号密度](../../embedding/association/peak.md#两个磁化率纪录之间)的结论，说明 (3) 在首点无需 $g_u\gtrsim a_u$ 的细节。

取 $x=ve_1,\ y=-ve_1$，$D_{wz}=C(0+w-y-z)/G(y)$ 为带背景的开迹核。若 $t_v\ge c\tau_u$ 已够。否则在 $E=\{u/8\le|z|\le u/4\}$ 上，由[三角式 (3)](../../embedding/association/three-shell.md#不同根的一次损失)
$$
      D_{0z}\ge P(z)-G(z)t_v\ge c'P(ue_1),\qquad
      D_{0x}\lesssim g_v t_v .
$$
这里只用 $P(z)\ge P(ue_1)$ 的位置比较与 $G(z)\lesssim a_u$。由 Wick 上界，$w\in E$ 时 $\sum_{z\in E}D_{zw}\lesssim X_u$。用[窗口二访的约分式 (9)](../thin/jump.md#从内纪录到过渡点)即得
$$
                     t_v\gtrsim\tau_u
                            \operatorname{Avg}_{z\in E} D_{zx}/g_v .
$$
在 $E$ 的固定正比例锥上，$D_{zx}\ge G(x-z)-G(x)G(y-z)/G(y)\gtrsim (u/v)g_v$，只在 $v$ 处使用轴向凸性及逐点尺度比较。这给 (3)，有界小半径可改用包含 $0$ 的固定半径窗口或按下段的固定步处理。对 (4)，改用两枚外端在 $v$ 的固定倍率壳上平均。仍有 $P(x),P(y)\le P(ve_1)$，柱内各二点比较只要求 $v$ 是上面所说的端点。平移平均的磁 Wick 亏损为 $o_M(g_v^2)$，正如所引 (6) 的证明。因 $v/u$ 的上界固定，可丢弃相对 $o_M(1)$ 的项，剩下的平均下界常数与 $M$ 无关。

起始半径有界的处理可直接将 $u$ 换成固定大二进半径。若该步的末端 $v$ 也有界，所有 $t,\tau$ 严格正，取有限个比值即可。若 $v$ 充分大，在固定大半径至 $v$ 的比较里只须 $v$ 处有上述性质。于是原始起点处 (3) 在改变绝对常数后仍成立。

### 纪录缺口的总长度

先从首点走到下一点。随后每次在向前 $M$ 格内有表中点时取最远的一个，若没有则走到下一点。步长以二进指标之差计。记 $L=n-i$，步数至多 $2L/M+3$，因为首步之后每相邻两步的和大于 $M$。把首步和所有长度大于 $M$ 的步称为长步，长度和为 $J$。起点低于 (4) 门槛的短步可直接用 (3)，其总长度有仅依赖 $\delta,M$ 的上界。由 (3)–(4) 及各个内部端点的 $t\asymp_\delta\tau$，有
$$
     \log(\tau_s/t_R)\le J+C_\delta(2L/M+3)+C_{\delta,M}.
$$
常数 $C_\delta$ 与 $M$ 无关。

每个长步两端相邻，故其间若跨度为 $d$，$X$ 增长至多 $C 2^{\delta d}$ 倍。只在末格用 $X_{2v}\lesssim X_v$。每个短步的增长至多 $C2^{2d}$ 倍，由[滑动红外](../../infrared/scale.md)。于是
$$
 (2-\delta)J\le 2L-\log(X_R/X_s)+C(2L/M+3)
             =\log(a_s s/(a_R R))+C(2L/M+3).
$$
由于右边的对数介于 $-C$ 和 $2L$，先取 $\delta$ 小再取 $M$ 大，可将首系数 $1/(2-\delta)$ 换成 $1/2$，合计只多付 $\epsilon L+C_\epsilon$。得到 (1)，进而有 (2)。

## 在任意两个二荷合格端点

设 $3/2<\rho\le\lambda<3$，大端 $R$ 二荷合格于指数 $\rho$，小端 $u$ 二荷合格于指数 $\lambda$，即 $b_l/b_R\lesssim(R/l)^\rho$、$b_l/b_u\lesssim(u/l)^\lambda$ 分别对全部较小半径成立。由[合格壳比较 (3)](../../embedding/association/residence-power.md#结论)两端都有 $t\asymp q,\ g\asymp a$。乘 (1) 的平方与 $q_u/q_R\lesssim (R/u)^\rho g_R/g_u$，得
$$
       \boxed{\quad q_u/q_R\lesssim_\epsilon
                  (R/u)^{\kappa+\epsilon},\qquad
                   \kappa=(\rho-1)/3 .\quad}                         \tag{5}
$$
这里只用大端的指数决定 $\kappa$。当小端仅有较宽合格性时，常数可以依赖其固定宽度。

## 寻找一条可用的本地腿

只要求大端 $R$ 合格于 $3/2<\rho<3$。则对任意
$$
                        \chi>\frac{3(\rho-1)}{11-2\rho}
$$
均有
$$
 \boxed{\qquad
     \min_{1\le h\le s}t_h\lesssim_\chi q_R (R/s)^\chi
                              \qquad (1\le s\le R).                  \tag{6}
 \qquad}
$$
这里 $h$ 亦可只取二进。特别 $\rho<14/5$ 时可取 $\chi<1$。此式针对[停止后的多偶极](dipole.md)，只需在可用小盒内**找到**一条短腿，长度可以小很多。

取 $\rho<\lambda<3$，$v,u\le s$ 分别最大化 $r^\lambda a_r,r^\lambda b_r$，均只在二进半径上取。$g_v\gtrsim_\lambda a_v$，因为 $X_v/v^{3-\lambda}$ 创纪录。又 $u$ 二荷合格于 $\lambda$。由[普通臂上界 (1)](../../embedding/association/residence-power.md#结论)用于 $v$，有
$$
 t_v\lesssim \frac{\max_{r\le v}r^\lambda b_r}{v^\lambda a_v}
       \le\frac{u^\lambda b_u}{v^\lambda a_v}
       \le\min\{C q_u,\ (u/s)^\lambda b_u/a_s\}.
$$
记 $T=\min(t_s,t_v)/q_R$，$H=R/s,\ M=s/u,\ J=a_s s/(a_R R)$。由 (2)、(5) 及大端合格性，
$$
 T\lesssim_\epsilon
       \min\big\{H^\epsilon J^{3/2},\
                     (HM)^{\kappa+\epsilon},\
                 H^{\rho-1}J^{-1} M^{-(\lambda-\rho)}\big\}.
$$
用第一项消掉第三项中的 $J^{-1}$，第二项消掉 $M^{-(\lambda-\rho)}$，得到
$$
 T^{5/3+(\lambda-\rho)/(\kappa+\epsilon)}
                \lesssim_\epsilon H^{\lambda-1+2\epsilon/3}.
$$
令参数 $\lambda$ 足够接近三，$\epsilon$ 足够小，所给幂任意接近
$$
 \frac{2}{5/3+(3-\rho)/\kappa}
             =\frac{3(\rho-1)}{11-2\rho}.
$$
即证 (6)。不需要把 $\lambda$ 真的取到三，也不要求在 $v$ 处保留荷二下界。
