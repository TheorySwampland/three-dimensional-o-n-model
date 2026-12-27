# 同温度立方体方差扣除后的真实邻温比较

研究推导，待复核。三维最近邻球面，固定有限 $N\ge2$。记 $p(\beta,h)$ 为体压强，$p(\beta)=p(\beta,0)$，$P_\beta(h)=p(\beta,h)-p(\beta)$，$M_\beta=\partial_h P_\beta$，$S(\beta)$ 为单实色零场磁化率，允许无穷。沿用[零场比热余量](../pressure/remainder.md#结论)的
$$
  H_0(\beta)=\sup_{\varnothing\ne B\text{ 有限}}
                   |B|^{-1}\operatorname{Var}_{\pi_\beta}
                                         \sum_{x\in B} U_x .
$$
固定 $\beta$ 满足 $m_*(\beta)=0$。不要求 $\beta$ 是某个可和分支的端点，邻域内允许有任意多个相界。

## 比较

记 $Q(\beta,r)=p(\beta+r)+p(\beta-r)-2p(\beta)$。给定 $r$ 及上限 $h_0>0$，设
$$
  J=\inf_{\substack{|u-\beta|\le r\\0<h\le h_0}}
            \inf_{\lambda\in\mathbb R}
              (\partial_u^2+2\lambda\partial_u\partial_h
                                     +\lambda^2\partial_h^2)p(u,h),
               \qquad Q_*=Q(\beta,r)-Jr^2 .
$$
则 $Q_*\ge0$。任取 $0<\epsilon\le1/2$、$|\gamma-\beta|\le\epsilon r$ 和 $0<h\le h_0/2$，
$$
 \boxed{\quad
     (1-\epsilon)P_\beta(h)-Q_*\le P_\gamma(h)
                      \le (1-\epsilon)^{-1}P_\beta(h)+Q_* .
       \quad}                                                      \tag{1}
$$
而且
$$
               \liminf_{r,h_0\downarrow0}J\ge H_0(\beta).          \tag{2}
$$
事实上在所取矩形内，$\tilde p(u,h)=p(u,h)-J(u-\beta)^2/2$ 仍联合凸。正场由 Hessian，延至零场用连续性。以 $\beta$ 或 $\gamma$ 为中点，写成另一点权 $1-\epsilon$ 与第三点权 $\epsilon$ 的凸组合，第三点仍在所用区间且只取零场。由[两温凸比较 (3)](../pressure/fold.md#一次跨越)，零场 Jensen 差至多为 $Q_*$，因为可减去 $\tilde p(\beta,0)$ 的支撑直线。用 $P(h/(1-\epsilon))\le(1-\epsilon)^{-2}P(h)$ 得 (1) 的上界。交换两点后仍在同一矩形内，故 $P_\gamma(h)\ge (1-\epsilon)[P_\beta(h)-Q_*]$，也得到下界。式 (2) 即[正场二阶型的联合下极限 (5)](../pressure/remainder.md#立方体的全部线性组合)。这里 $N=2$ 只用其中 $m=0$ 的论证，固定有限块后先对线性组合取下确界，再用零场平移不变极限的旋转对称，磁线性项与能量交叉项消失。

## 不读比热以外的附加费用时

设
$$
               H_0(\beta)<\infty,\qquad
       Q(\beta,r)=r^2 H_0(\beta)+o(r^2)\qquad(r\downarrow0).
                                                                    \tag{3}
$$
这是对指定端点的额外条件。在任何 $h\downarrow0$ 上，对每个固定 $C$，有
$$
 \boxed{\quad
    |\gamma-\beta|\le C\sqrt{P_\beta(h)}
       \ \Longrightarrow\
       \frac{P_\gamma(h)}{P_\beta(h)}\longrightarrow1,\qquad
       \frac{M_\gamma(h)}{M_\beta(h)}\longrightarrow1 .
       \quad}                                                       \tag{4}
$$
取任意固定小 $\epsilon$，在 (1) 用 $r=(1+C)\sqrt{P_\beta(h)}/\epsilon$、$h_0=4h$。由 (2)、(3) 有 $Q_*=o_\epsilon(P_\beta(h))$。先送 $h$ 到零再缩小 $\epsilon$ 即得第一项。对 $h(1\pm\delta)$ 同样成立，因为在此区间增压可比。$M$ 不减且 $M(h)/h$ 不增，故用前后差商夹住 $M_\gamma(h)$ 即得第二项，差商误差除以 $M_\beta(h)$ 至多 $o_\delta(1)+O(\delta)$。全部比较对实际齐次温度成立。

更一般地，记 $b_\beta$ 为增压反函数，$D=|\gamma-\beta|$。若 $\beta\in\mathcal D_N$，则
$$
 \boxed{\qquad
      \lim_{D\downarrow0} D^{3/4} S(\gamma)=+\infty,\qquad
      S(\gamma)\gtrsim X_{\lceil A D^{-2/3}\rceil}(\beta)
                                  \quad(A\ge1\text{ 固定}).
       \qquad}                                                     \tag{5}
$$
第二项的比较常数与 $A$ 无关，小温差门槛可依赖 $A$。$X_l$ 为零场点积盒和。确实给定任意 $\lambda>0$，取 $h=b_\beta(\lambda D^2)$。按 (4)，
$$
        S(\gamma)\ge\frac{2P_\gamma(h)}{h^2}
                          \gtrsim\frac{\lambda D^2}{h^2}.
$$
由[发散点的统一弱场下幂](../disorder/average.md)，$h\lesssim(\lambda D^2)^{11/16}$，故右侧至少为 $c\lambda^{-3/8}D^{-3/4}$。先固定 $\lambda$ 让 $D$ 趋零，再令 $\lambda$ 任意小。另按[盒窗棋盘比较](../response/ratio.md#三个同尺度量)有 $X_{\lceil(\lambda D^2)^{-1/3}\rceil}\lesssim\lambda D^2/h^2$，取 $\lambda=A^{-3}$。这对全部邻温，包括同一端点两侧可能出现的分散可和分支，给出了[有限二阶商下界 (2)](../pressure/fold.md#一次跨越)的严格增益。单侧实际穿越半径的另一限制见[同温曲率扣除](escape.md#可和分支的任一有限端点)。

## 不假设二阶差商收敛时

反向地，若 $\beta\in\mathcal D_N$ 且沿任何一列可和 $\gamma\to\beta$ 有 $D^{3/4} S(\gamma)\le C_0$，则
$$
           \liminf \frac{Q(\beta,2D)}{(2D)^2}
                                  \ge H_0(\beta)+c_{C_0}.          \tag{6}
$$
在 (1) 中取 $\epsilon=1/2$、$r=2D$、$h=aD^{11/8}$、$h_0=2h$。由 $P_\gamma(h)\le S(\gamma)h^2/2$ 和发散点的下幂，
$$
                 Q_*\ge(c a^{16/11}-C_0 a^2/2)D^2 .
$$
先选 $a$ 固定充分小，再用 (2) 即证。$H_0=\infty$ 时 (6) 解作商趋无穷。这里没有从零场热力学压强的可微性推出 (3)，也没有证明未读出的曲率必为零。

## 所有固定阶的弱场剖面

在 (3) 下，对同一温差和任意固定整数 $k\ge0$，
$$
        \partial_z^k \left[\frac{P_\gamma(hz)-P_\beta(hz)}
                                      {P_\beta(h)}\right]
                 \longrightarrow0
                     \qquad(\Re z>0)                               \tag{7}
$$
在紧集上一致。这里的延拓由正实轴连续选取对数。例如可以保留 $h\,\partial_h M/M$，其在两温的差趋零，不要求任何一条单独收敛。

在有限周期上用[实场虚根乘积](../targetclock/projection.md#格上估计)于均匀非负表，归一到零场后取对数，得到若干 $\log(1+t_j z^2)$ 的和除体积，$t_j>0$，允许可数和。对右半平面的任意紧集 $K$，
$$
                 |\log(1+t z^2)|\le C_K\log(1+t)
                           \qquad (z\in K,\ t\ge0).
$$
取小 $t$ 的级数、大 $t$ 的增长界及中间段紧性即可。固定逆温 $\alpha$ 和场 $h>0$ 后，用正实轴的体极限及正规族得 $|P_\alpha(hz)|\le C_K P_\alpha(h)$。再将 $\alpha$ 取为 $\gamma$ 及 $\beta$，(4) 给差商在右半平面局部有界。在每个正实 $z$ 处 (4) 仍适用，因 $P_\beta(hz)\asymp_z P_\beta(h)$，故极限为零。恒等定理及 Cauchy 给出 (7)。
