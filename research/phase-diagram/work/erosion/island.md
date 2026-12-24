# 稀薄弱区与压低磁窗时的温度响应

研究推导，待复核。在[单磁窗极小化](window.md)中把每一个候选点换成一个中间强度固定的盒子。假定有中间温带，可以使所得图的**所有**耦合至少为 $\beta_\chi-o(1)$，同时保持磁窗相对值按幂次趋零。再调整弱区内部强度，能使磁窗几乎全部温度响应集中在弱区。这一步会让弱区内强度趋向磁化率起点。

## 结论

假设三维最近邻零场 XY 中 $\beta_\chi<\beta_c$。取自由立方盒 $V$，记 $U_R(J)=\sum_{x,y\in Q_R}G^J_{xy}$，$Q_R=[-R,R]^3\cap\mathbb Z^3$。$G^J$ 是有限盒普通点积。各点给正数 $\rho_v$，在每条近邻键上取
$$
  J_{vw}=\sqrt{\rho_v\rho_w},\qquad
  b_v=\partial_{\log\rho_v} U_R
     =\tfrac12\sum_{e\ni v}J_e\partial_{J_e} U_R .
$$
于是 $b_v\ge0$，且 $\sum_v b_v$ 是全部边同时按相同倍数升高时的对数参数导数。$U_R(\beta)$ 指同一盒内各边强度均为 $\beta$。

存在一个闭区间 $I=[a,b]\subset(\beta_\chi,\beta_c)$，$a<b$，及常数 $c>0$，使下列事实同时成立。可选趋于无穷的半径 $R$ 和足够大的有限自由盒 $V_R\supset Q_R$，还可要求 $V_R$ 包含任意事先指定的更大盒。在这些盒上有稀薄点集 $S_R$ 和固定的 $\alpha_v\in[0,1]$，$\alpha_v=1$ 于 $S_R$ 外。这里的集合与表都不用知道 $\beta\in I$。它们满足
$$
 \begin{aligned}
   &\sum_{v\in S_R}(R+|v|_\infty)^{-2}\le R^{-c},\\
   &\sup_{|w|_\infty\le C_0 R,\ L\ge R^\eta}
          \frac{|S_R\cap(w+Q_L)|}{L^2}\longrightarrow0
               \qquad(C_0<\infty,\ \eta>0).
 \end{aligned}                                                        \tag{1}
$$
对几乎每个 $\beta\in I$，在这同一列上存在 $\gamma_R=\gamma_R(\beta)\to\beta_\chi$。置
$$
                   \rho_v=\beta^{\alpha_v}\gamma_R^{1-\alpha_v}.
$$
则
$$
 \boxed{\begin{aligned}
       U_R(J)&\le R^{-c} U_R(\beta),\\
       \frac{\sum_v b_v}{U_R(J)\log R}&\longrightarrow\infty,\qquad
       \frac{\sum_v \alpha_v b_v}{\sum_v b_v}\longrightarrow0 .
 \end{aligned}}                                                       \tag{2}
$$
令 $K_R=\lceil\exp(\sqrt{\log R})\rceil$。所选表还可要求 $|\alpha_v-\alpha_w|\le |v-w|_\infty/K_R$。按 $b_v$ 归一抽取一个点，则以趋一概率，以该点为中心半径 $\sqrt{K_R}$ 的盒子与 $V_R$ 相交部分全部属于 $S_R$，并且其中每条键的强度都趋近 $\beta_\chi$，按概率读此一致收敛。这是 (2) 末式和上述连续性直接给出的。尤其几乎全部响应来自**两个端点都在弱区**的键。

这没有把弱区强度与 $\beta_\chi$ 的差控制到该小盒的有限尺度窗口，也没有在均匀温度上得到 (2) 的响应发散。

## 一段温带和两侧尺度

用全格自由态写 $X_R(\beta)=\sum_{x\in Q_R}G_\beta(x)$，对二进 $R$ 定义
$$
  q(\beta)=\liminf_R\log_R(R^2/X_R(\beta)),\qquad
  q=\lim_{\beta\downarrow\beta_\chi,\ \beta>\beta_\chi} q(\beta).
$$
由 Ginibre，$q(\beta)$ 不增。由[严格幂次](../xy/endpoint.md#结论)和[倒数和下界](../../../ising-to-o-n/work/infrared/inverse.md#结论)，$0<q\le1/2$。取 $b>\beta_\chi$ 足够近使 $q(b)>p=31q/32$，令 $a\in(\beta_\chi,b)$。于是全格、$\beta\le b$ 上有
$$
       X_R(\beta)\le C R^{2-p},\qquad G_\beta(x)\le C(1+|x|_\infty)^{-1-p},
              \qquad \sum_{Q_R}G_\beta(x)^2\le C R^{1-2p}.             \tag{3}
$$
中间一步用[轴向及盒平均比较](../xy/endpoint.md#在磁化起点构造轴谱)，或先沿轴向取较小半径的一范数内球。

固定 $\beta_\chi<s<a$，取任意大的二进 $R$ 使 $X_R(s)\ge R^{2-33q/32}$，这由 $q(s)\le q$ 可行。于是对充分大有限自由盒，均匀强度 $s$ 给出
$$
                         U_R(s)\ge c R^{5-33q/32} .                  \tag{4}
$$
这里可用内窗与 $X_{R/2}\ge c X_R$，再取自由极限。

## 固定强度的屏障

另固定 $\beta_\chi/2<d<\beta_\chi$。以下只需 $R$ 对 $d$ 足够大。先在强度 $b$ 的有限自由盒上选一组中心 $D\subset V$。令
$$
 \alpha_v(D)=\min(1,\max(0,\operatorname{dist}_\infty(v,D)/K_R-1)),\qquad
                    \rho_v=b^{\alpha_v(D)}d^{1-\alpha_v(D)},
$$
空集的表恒为一。于是 $S_R=\{v:\alpha_v(D)<1\}$ 位于各中心的 $2K_R$ 邻域。这里只为极小化加上端点系数，记
$$
      U^w(\rho)=\sum_{x,y\in Q_R}\sqrt{\rho_x\rho_y}G^J_{xy}.
$$
它和 $U_R(J)$ 在 $d\le\rho\le b$ 时双向可比。

若新添一个中心 $v$，则 $v+Q_{K_R}$ 中的 $\rho$ 全部变为 $d$。允许在这以后再把任意多处半径降低。在这样的图中，把 $v$ 的参数由零升到 $d$，$U^w$ 的增加至多为
$$
                       C_d w_v,\qquad
             w_v=\frac{R^2}{(R+|v|_\infty)^2}.                      \tag{5}
$$
证明用[局部替换](barrier.md#局部替换)，把那里直接用小参数的部分换成亚临界指数下降。具体地，$d<\beta_\chi$ 时 $G_d$ 可和，故按[穿界比较](../../../ising-to-o-n/work/infrared/scale.md)选固定盒使跨界系数行和小于 $1/2$，迭代得 $G_d(y)\le C_d e^{-c_d |y|_\infty}$。对 $v$ 和它的邻点 $i$，置 $u_i=\sum_{x\in Q_R}\sqrt{\rho_x}G^J_{ix}$。估计从 $i$ 到 $x$ 的核时，以 $v+Q_{\lfloor K_R/2\rfloor}$ 为内区。内区自由核用 $G_d$ 控制，外接项对每个穿界边付 $C_d e^{-c'_d K_R}$ 再乘外段全图核。此处也允许 $x$ 在内区。按所引穿界式 (6) 的走法，始终未离开内区的链受自由内区核控制。离开的链切在首次越界，若先前曾经到过 $x$，只须再舍去该点产生的至多为一的目标半径因子。内区自由核的行和有界，若 $|v|_\infty>4R$ 则这一直达项为零。外段求 $x$ 和至多 $C R^2$，若 $|v|_\infty>4R$ 则至多 $C R^3/|v|_\infty$，都用 (3)。故 $u_i\le C_d\sqrt{w_v}$。由[两腿配对上界](../../../ising-to-o-n/work/infrared/sharpness/bubble.md#闭迹损耗)，
$$
  \partial_{\sqrt{\rho_v}}U^w\le
        2\mathbf 1_{v\in Q_R}u_v+\sum_{i\sim v}\sqrt{\rho_i}u_i u_v ,
$$
积分得 (5)。

## 以闭迹访问点为新中心

取 $R=2^n$，令
$$
        \epsilon=R^{-q/4},\quad \lambda=R^3\epsilon,\quad
        W_k=2^{(2-p)k},\quad k_* =\lfloor\log_2(\epsilon R)\rfloor .
$$
在每层 $k$ 用边长 $2^k$ 的不交格点块 $B$ 铺满全格，$w_B=\min_{v\in B}w_v$。最小化
$$
  U^w(\rho(D))+\lambda\Psi(D),\qquad
  \Psi(D)=\sum_{v\in D} w_v+
    \sum_{k=0}^{k_*}\frac{W_k}{(1+k)^2}\sum_B w_B
              (e^{c_0|B\cap D|/W_k}-1).
$$
取充分小的固定 $c_0>0$。极小解满足
$$
                          \Psi(D)\le C R^{2-p+q/4}.                 \tag{6}
$$
这是与空集比较并用 (3)。和[删点极小化](window.md#磁窗损失)一样，在当前图上取根为 $j\in Q_R$ 的双流闭迹，访问集记 $A$，设 $X_j^w=\sum_{v\in Q_R}\sqrt{\rho_j\rho_v}G^J_{jv}$。由[闭迹损耗 (5)](../../../ising-to-o-n/work/infrared/sharpness/compensation.md#损耗与二访)，
$$
           (X_j^w)^2\le 2\rho_j\mathbb E_j
                    [U^w(\rho)-U^w(\rho t)],
$$
$t$ 是闭迹后的平方半径比例。直接把 $A$ 的点全部设为零给更大损耗。再把中心表改成 $D\cup A$，保留 $A$ 的零值，其余参数只降不升。最后把 $A$ 上的参数逐个恢复到 $d$，每点用 (5)。所以
$$
          (X_j^w)^2\le C\mathbb E_j\left[
             \lambda(\Psi(D\cup A)-\Psi(D))+ C_d\sum_{v\in A} w_v
                                     \right].                       \tag{7}
$$
这里用 (5) 时其它未恢复中心仍可为零。

由 (3) 保证[保留根的指数矩 (3)](window.md#一个保留根的指数矩)可在每块用 $c_0/W_k$。取 $R$ 足够大使 $\lambda\ge C_d$，于是 (7) 右边至多
$$
 C\lambda\sum_v G_b(j-v)^2
      \left(w_v+\sum_{k\le k_*}
        \frac{w_{B_k(v)}}{(1+k)^2}
                 e^{c_0|B_k(v)\cap D|/W_k}\right)
$$
对 $j\in Q_R$ 求和。首先
$\sup_{j\in Q_R}\sum_v G_b(j-v)^2 w_v\le C R^{1-2p}$，由 (3) 分壳得到。其次 $\sup_v\sum_{j\in Q_R}G_b(j-v)^2\le C R^{1-2p}$。把指数减一的部分用
$$
  \max_{k\le k_*}\frac{2^{3k}}{W_k}\Psi(D)
       \le C(\epsilon R)^{1+p}R^{2-p+q/4}\le C R^3
$$
支付。故 $(X_j^w)^2$ 之和至多 $C\lambda R^{4-2p}$，由 Cauchy 有
$$
          U_R(J)\le C U^w(\rho(D))
             \le C R^{5-p-q/8}=C R^{5-35q/32}.                     \tag{8}
$$
常数可统一，因为 $d\ge\beta_\chi/2$。

(6) 还给出了 (1)。确实各中心膨胀后第一项至多为 $C K_R^3 \Psi(D)/R^2$。对于 $L\ge 2^{k_*}$，只用此项，(1) 第二式左边至多 $C_{C_0} K_R^3 R^{-p+3q/4}=o(1)$。对于 $R^\eta\le L<2^{k_*}$，固定个数的边长 $2^k\asymp L$ 块可覆盖中心所在的加厚盒。逐块用 (6) 给 $|B\cap D|\le C W_k\log R$，故膨胀后比值至多 $C K_R^3 L^{-p}\log R=o(1)$。

## 在同一组中心上反求温度

取 $s_j\downarrow\beta_\chi$ 和 $d_j\uparrow\beta_\chi$，使 $d_j<\beta_\chi<s_j<a$，且 $\sum_j\log(s_j/d_j)<\infty$。在每一步按 (4) 选足够大的 $R=R_j$、$V_R$，使对 $d=d_j$ 的上述构造也适用。在该步固定所得 $\alpha_v$。对 $\beta\in I$ 和 $\gamma\in[d_j,s_j]$ 记
$$
           H(\beta,\gamma)=U_R(J),\qquad
                \rho_v=\beta^{\alpha_v}\gamma^{1-\alpha_v}.
$$
由 (4)、(8) 和 Ginibre，
$$
      H(\beta,d_j)\le C R^{5-35q/32},
               \qquad H(\beta,s_j)\ge c R^{5-33q/32}.               \tag{9}
$$
取
$$
  5-69q/64\le t\le5-67q/64,\qquad H(\beta,\gamma)=R^t .
$$
对充分大的 $R$ 和所有上述 $\beta,t$，方程有唯一解 $\gamma$，且 $\partial_{\log\gamma} H>0$。确实 (9) 保证有非零变化，而各键协方差乘配分平方后是非负系数幂级数，故只要在一张正强度图上严格正，在全部正强度图上就严格正。用 $H$ 的解析性即可微分解。写 $B=\sum_v(1-\alpha_v)b_v$，则
$$
       -\partial_{\log\beta}\log\gamma=\frac{\sum_v\alpha_v b_v}{B},
           \qquad
       \partial_t\log\gamma=\frac{H\log R}{B}.                       \tag{10}
$$
两项都非负。将两项在 $(\log\beta,t)$ 的固定矩形上积分，和至多 $C\log(s_j/d_j)$。故可取每一步一个确定的 $t_j$，使两项在 $\beta$ 上的积分之和对 $j$ 可和。于是几乎每个固定 $\beta\in I$ 上，两项同时趋零。由 (9) 和 $67/64>33/32$，$H/U_R(\beta)\le C R^{-q/64}$。这就证明 (2)。

这里只反求弱区的一个共同强度，中心表在整个矩形上没有变化。若能排除这种局部趋于 $\beta_\chi$ 的稀薄区域独自承载几乎全部温度响应，就能排除假设温带。
