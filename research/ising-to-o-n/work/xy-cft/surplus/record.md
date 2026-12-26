# 二荷纪录上的混合场压强

**原格推导，待复核。** 三维最近邻铁磁 XY 在 $\beta_\chi$ 的自由穷竭。采用[齐次混合场](dipole.md)记号，作用中加 $h X_i+\lambda\cos2\theta_i$，$h,\lambda\ge0$。记 $m(h,\lambda),U(h,\lambda)$ 为一荷、二荷磁化，$p(h,\lambda)$ 为相对零场的单位点压强增量。令
$$
                 a_s=\sqrt{g_s},\qquad H_s=(s^3a_s)^{-1},
                                  \qquad\Gamma_s=s^3b_s.
$$
不假设磁场有全格距极限。沿用[全部二荷纪录](../operator/uniform.md#结论)的记号，半径 $s=2^j$，$Y_s$ 为零场真二荷二点在半径 $s$ 盒中的和。给定 $0<\sigma<1,\ D\ge0$，置
$$
       \mathcal F=\left\{j:\max_{0\le i\le j}
           \big[\sigma(j-i)+\log_2(Y_{2^i}/Y_{2^j})\big]\le D\right\}.
$$

## 结论

在全部 $j\in\mathcal F$ 上，对每个固定 $A<\infty$，一致于
$0\le h\le A H_s,\ 0\le\lambda\le A/\Gamma_s$，
$$
 \boxed{\begin{gathered}
           m(h,\lambda)\lesssim_A a_s,\qquad
           U(h,\lambda)\lesssim_A b_s,\qquad
           p(h,\lambda)\lesssim_A s^{-3},\\
           \operatorname{Av}_{x,y\in Q}G(x-y)\lesssim_A g_s,\qquad
           k_l\lesssim_A b_s^2(s/l)^{2\rho}\quad (1\le l\le s).
 \end{gathered}}                                                     \tag{1}
$$
$Q$ 为边长 $s$ 的格盒，$\rho=(3-\sigma)/2<3/2$ 是[二荷历史条件](dipole.md#结论)的指数。常数亦依赖 $\sigma,D$。若 $\lambda\asymp1/\Gamma_s$，二荷磁化、压强有同阶下界。若 $h\asymp H_s$，一荷磁化、二荷磁化、压强均有同阶下界。还有
$$
        \lim_{v\downarrow0}\ \sup_{j\in\mathcal F}
        \left[\frac{m(vH_s,v/\Gamma_s)}{a_s}
                +\frac{U(vH_s,v/\Gamma_s)}{b_s}\right]=0 .           \tag{2}
$$
特别在这些半径上，归一压强在第一象限原点一致具有零导数。

## 单一尺度的熵估计

先证 $m(v H_s,0)/a_s$ 在 $v\downarrow0$ 时一致趋零。按[末端纪录的起点 (4)–(5)](../operator/uniform.md#末端纪录使最后一个起点不能太远)，取固定 $0<\tau<\min(\sigma,\nu)$，其中 $\nu$ 是二荷盒和的正下幂。记 $\mathcal E_\tau$ 为精确纪录集，即 $\mathcal F$ 的定义中用 $\sigma=\tau,D=0$。对任一充分大 $j\in\mathcal F$ 可退回至多固定档，到达一枚属于 $\mathcal E_\tau$ 的起点，满足[相对预算 (1)](../operator/relative.md#结论)。两个半径的一荷、二荷轴值各自可比，故只需在这些起点证明。有限多个半径用[零场连续性](../../large-charge/pinnedcharge.md#两个直接推论与限制)。

暂把起点半径仍记为 $s$。用[硬表的衰减 (8)](../operator/relative.md#从起点的化学势传到较大半径)、(9) 取 $r=s$ 和 $h=v H_s$，得
$$
       U(v H_s,0)/b_s\lesssim (s/R)^\kappa+ v (R/s)^3
                           \quad(R\ge s\text{ 为二进半径})
$$
其中 $\kappa>0$。说明 (9) 对这一场强的适用性。若 $\epsilon a_s\le m(v H_s,0)\le\epsilon_0 a_s$，用[近区一枚场腿上界 (2)](../operator/envelope.md#结论)，全场双桥至少一端在 $Q_{5R}$ 内的部分至多 $C h m(v H_s,0) R^3 b_s$，两端都在外面的部分用硬外表。故上式在这个区间成立。若对某个 $\epsilon\in(0,\epsilon_0)$ 有 $m(v H_s,0)\ge\epsilon a_s$，可先按一次场连续性降低 $v$ 至取等。此时上述二荷上界取 $R/s\asymp v^{-1/(3+\kappa)}$ 趋于零，而同一[正场定标](../operator/envelope.md#结论)给 $U(vH_s,0)\gtrsim_\epsilon b_s$，矛盾。

又 $m(h,0)/h$ 不增，所以任意 $\eta>0$ 均有
$$
          s^3 p(vH_s,0)\le\eta v+C_\eta v^2
                      \qquad (v\ge0,\ j\in\mathcal F).            \tag{3}
$$

取边长为 $s$ 的整盒 $Q$ 铺满有限自由盒，共 $N$ 盒，写
$X_Q=H_s\sum_{x\in Q}X_x$，$V=\sum_Q X_Q^2$。只用 (3)，仍有
$$
        \log E_0 e^{tV/2}\le \tfrac t2 E_0 V+Nt\,\omega(t),
                        \qquad \omega(t)\longrightarrow0
                                      \quad(t\downarrow0),          \tag{4}
$$
一致于这些 $s$ 及 $N$。按[分盒一次磁化的平方](../pulse/entropy.md#分盒一次磁化的平方)，由零场的压强棋盘与 (3)，
$$
 P(f)=\log E_0 e^{\sum_Q f_Q X_Q}
           \le P(|f|)\le\sum_Q(\eta|f_Q|+C_\eta f_Q^2).
$$
令 $f=\sqrt t\,\xi$，$\xi_Q$ 独立标准高斯，$d_Q=E_{|f|}X_Q$。场号比较和纵向协方差比较仍给 $E_f X_Q^2\le E_0 X_Q^2+d_Q^2$。由凸性
$$
 \sqrt t\sum_Q d_Q^2
     \le P(|f|+\sqrt t\,d)
     \le \sqrt t\sum_Q\big[\eta(|\xi_Q|+d_Q)
                           +2 C_\eta\sqrt t(\xi_Q^2+d_Q^2)\big].
$$
先取 $\eta$ 小，再令 $t$ 足够小，即
$\sum d_Q^2\le C\eta\sum(1+\xi_Q^2)$。用 $e^{P(f)}$ 对高斯改权归一后，$\sum\xi_Q^2$ 的均值至多为 $C N$，常数与小 $\eta$ 无关。此处在 $P(f)$ 的上界中固定 $\eta=1$，令 $C_1t$ 足够小，对高斯再取 $\sum\xi_Q^2/4$ 的指数矩即可。故 $e^{tV/2}$ 倾斜后的 $V$ 均值至多 $E_0 V+C\eta N$，沿 $t$ 积分得 (4)。

混合场对零场的相对熵至多为 $N q$，其中
$$
                  q=s^3\big[h m(h,\lambda)+\lambda U(h,\lambda)\big].
$$
这由有限图 Jensen 和 Ginibre 增边给出。用 (4) 作熵测试后送自由穷竭，和[纯二次场的盒均值 (5)](../pulse/entropy.md#相对熵)一样，得到
$$
  0\le \operatorname{Av}_{x,y\in Q}
       [M(x-y)+G(x-y)-G_0(x-y)]
                      \lesssim g_s\big(\omega(t)+q/t\big).           \tag{5}
$$
两项贡献分别非负。零场盒均值为 $O(g_s)$，见[纪录的历史比较](../operator/envelope.md)。所以 $q$ 有界时 $G$ 满足[单盒条件 (1)](branch.md#含一次场时的四腿转向)。$q\to0$ 时，先固定 $t$ 再送 $t\downarrow0$，$M$ 的盒均值为 $o(g_s)$。

## 正的一次场与连续性

固定 $h>0$ 时，$\lambda\mapsto U(h,\lambda)$ 连续。给出一个只在一次场使用 Lee–Yang 的论证。固定 $\lambda\ge0$，写 $\lambda\cos2\theta=\lambda-2\lambda Y^2$。由[实铁磁图的锥稳定性](../../continuity/cone-source.md#实铁磁图)，有限自由图的齐次一次场配分在 $\Re h>0$ 无零点。单位点对数取正实轴上实值的分支，在紧集实部一致上有界，固定正实点的取值一致有界，故为正规族。正实轴的热力学极限由有限程压强存在，于是极限在右半平面解析。实轴导数就是 $m(h,\lambda)$，也可先取盒内平均再由固定内盒和全格夹逼。压强对 $\lambda$ 一致 Lipschitz，故固定 $h>0$ 时，左右割线夹逼给 $m(h,\lambda)$ 随 $\lambda$ 连续。

再用[两轴振幅格条件](../amplitude/patch.md#两个振幅向量)。令 $r_i=|X_i|$，其律加上二次场只多一个逐点权。给定 $r$ 后，纵号为铁磁 Ising，场 $h r_i$、边强度 $\beta r_i r_j$。纵号均值 $f_i(r)$ 逐坐标不减，且
$f_i(r)\ge\tanh(h r_i)\ge r_i\tanh h$。于是
$$
                 r_i f_i(r)-\tfrac12(\tanh h)\,r_i^2
$$
逐坐标不减，在 $r_i$ 本身的方向可直接求导。增 $\lambda$ 后振幅律随机增，故对 $\lambda'\ge\lambda$，
$$
        0\le U(h,\lambda')-U(h,\lambda)
            \le\frac4{\tanh h}
                    [m(h,\lambda')-m(h,\lambda)] .
$$
先在有限图作再送极限，即得所需连续性。常数允许随 $h\downarrow0$ 发散。

## 排除小剂量的二荷跳升

在 $\mathcal F$ 上有
$$
                \lim_{v\downarrow0}\sup_{j\in\mathcal F}
                         U(0,v/\Gamma_s)/b_s=0 .                    \tag{6}
$$
否则存在 $v\to0$ 的序列且左侧比值超过固定 $\epsilon\in(0,\epsilon_0)$。有限多个半径可略去。确实可把固定 $Q_R$ 外锁到零角使二荷磁化增大，在盒内先令两场趋零。此时中心二荷由[同号上界](../../large-charge/harmonic.md)至多是正边界一荷的平方，再由[正边界的幂降](../../large-charge/pinnedcharge.md#两个直接推论与限制)送 $R\to\infty$ 得零。固定每个 $s$，选充分小的 $h>0$ 使 $h s^3\le v$ 且 $U(h,0)<\epsilon b_s$，同样只需零场连续性。因 $U(h,v/\Gamma_s)\ge U(0,v/\Gamma_s)$，由上节在这条正一次场上可取
$$
                    0\le\lambda\le v/\Gamma_s,\qquad
                          U(h,\lambda)=\epsilon b_s .
$$
此时 $q\le(1+\epsilon)v$。由 (5) 及[混合场四腿转向 (2)](branch.md#含一次场时的四腿转向)，$U(h,\lambda)=o(b_s)$，矛盾。这里没有假定零一次场上的相变连续。

## 固定剂量

取 $0<\tau<\sigma$。对任意固定充分大 $n$，所有充分大 $j\in\mathcal F$ 均有
$$
                    j-k\in\mathcal E_\tau,\qquad n\le k\le K_n .
$$
这是[末端纪录的计数 (4)](../operator/uniform.md#末端纪录使最后一个起点不能太远)。具体地，对 $L\le j$，$y_j-\tau j$ 比截至 $j-L$ 的历史最大值高至少 $(\sigma-\tau)L-D$，其中 $y_i=\log_2 Y_{2^i}$。因单步增加有固定上界，只须 $L=K_n$ 足够大，便有超过 $n$ 次纪录。由 (6) 用在 $\mathcal E_\tau$，有固定 $c_0>0$ 使 $U(0,c_0/\Gamma_r)\le b_r$ 在这些 $r=2^{-k}s$ 成立。任给固定 $A$，取 $n$ 充分大，有
$$
                 \Gamma_r/\Gamma_s\lesssim (r/s)^{3-\rho}
                                   \le c_0/(2A+2).
$$
从而 $U(0,(2A+2)/\Gamma_s)\le b_r\lesssim_A b_s$。遗漏的有限个半径可放宽常数。对纯一次场用 (3)，对纯二次场用 $p(0,\lambda)\le\lambda U(0,\lambda)$，再用
$$
                p(h,\lambda)\le
                    \tfrac12[p(2h,0)+p(0,2\lambda)] .
$$
分别在两方向取 $H_s,1/\Gamma_s$ 的上割线，即得 (1) 第一行。若两种剂量至多为 $v$，改取 $vH_s,v/\Gamma_s$ 的上割线，由 (3)、(6) 得 (2)。上割线可先用于有限盒的平均磁化，不需要在 $\lambda$ 轴上对极限压强求导。

此时 (5) 给 (1) 的 $G$ 上界。再把 $n$ 取大，使上面的 $r$ 还满足 $U(h,\lambda)\le\epsilon_0 b_r$，只用[二荷轴值下降](../../continuity/prediction.md#逐点的尺度比较)给 $b_r/b_s\gtrsim(s/r)^{1/2}$。在这个 $r$ 上用[二荷上界 (2)](dipole.md#结论)，其中历史指数为 $\rho'=(3-\tau)/2$。先得到
$$
              k_l\lesssim_A b_r^2 (r/l)^{2\rho'}
                                         \qquad (1\le l\le r).
$$
只需其中 $l=r$ 的上界，以便在 $l\ge r$ 由轴值递减得 $k_l\lesssim_A b_s^2$。对 $l<r$，回到 $s$ 处的[二荷证明](dipole.md#逐腿与吸收)，目标函数为 $B_l=b_s(s/l)^\rho$。此时 $U\lesssim_A b_s$，因此逐腿估计仍成立，常数可依赖 $A$，其中裸双荷的费用多一个固定因子。取 $Z=\max\{1,\max_l\sqrt{k_l}/B_l\}$。若实现最大值的 $l$ 满足 $l/s$ 有固定正下界，按前面的 $\rho'$ 上界及 $r/s$ 的固定下界，$Z$ 有界。否则在这处 $l$ 的总开路份额一次矩中，$U/B_l\lesssim_A(l/s)^\rho$ 任意小，故同一吸收仍得 $Z$ 有界。这就证明 (1) 的最后一式。

一次场的下界由[全体纪录的一次场压强 (1)](../operator/uniform.md#结论)及 Ginibre。二次场的下界按[局部一阶项](turn.md#加回一次场)，在 $Q_s$ 上取场 $\eta/\Gamma_s$，$\eta$ 固定充分小。[一盒真指数矩 (2)](../../non-gaussianity/radiallaw/charge.md#结论)直接适用，分母有界，分子的一阶项至少 $c\eta b_s$。沿半个相应强度区间积分给压强下界。
