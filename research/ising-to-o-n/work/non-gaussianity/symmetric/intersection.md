# 快二荷纪录上两条独立普通桥的相遇二阶矩

**研究推导，待复核。** 三维临界零场球面模型，$N\ge3$ 固定，取[偶周期端点](../../continuity/endpoint.md)。以下估计不用 W。与[一泡图上界](../../large-charge/wirebubble.md)相比，取两条独立的同窗普通桥，只在与磁窗有间隙的盒中计实际时间相遇。快纪录上费用为**二荷盒和的平方**，没有对数或普通泡图因子。证明还给出相遇二阶矩的对角幂尾。

## 记号与结论

用[轴值包络](../twoplane/envelope.md)的 $g_r=G(re_1)$，$b_r=\sqrt{K(re_1)}$，$G(x)=\langle z_0\bar z_x\rangle$，$K(x)=\langle z_0^2\bar z_x^2\rangle$，$z=X+\mathrm iY$。取
$$
   1<\rho<7/6,\qquad B(l)=\max_{1\le j\le l}(j/l)^\rho b_j,
              \qquad B(R)\le C_0 b_R,\qquad Y_R=R^3 b_R^2 .
$$
因而 $\sum_{Q_R}K\asymp Y_R$，上界由轴向不增及 $2\rho<3$，下界由[轴点邻域](../../large-charge/endpointspread.md)。这样的半径包括[对数时间](../twoplane/budget.md)从起点算起的 $p$ 纪录，$p=3-\rho>11/6$。

取 $I\subset Q_{CR}$ 和 $f\ge0$，支撑于同一大盒，$I$ 与磁窗在同一坐标方向可由宽 $\delta R$ 的空带分开。要求
$$
      \langle X_f^2\rangle=1,\qquad
                           \|f\|_\infty\le C/(R^3\sqrt{g_R}).
$$
按[普通桥的时间规范](../tensor/cut.md#原格点恒等式)取两端同用 $f$ 的概率桥，写 $T_i$ 为在 $i$ 的总时间，$0\le T_i\le1$。在有限偶周期图先按实际 $X_f$ 二矩除，再取热力学极限。对固定 $R$ 可任取时间表的弱极限。记 $M_{ij}=\mathbb E[T_i T_j]$。则对某个 $\eta>0$，
$$
 \boxed{\qquad
     \sum_{i,j\in I:\,|i-j|\le l} M_{ij}^2
            \ \lesssim\ Y_R^2 (l/R)^\eta,\qquad 1\le l\le R .
             \qquad}                                                \tag{1}
$$
全和至多 $C'Y_R^2$，即 $\mathbb E(\sum_I T_i T_i')^2\lesssim Y_R^2$，撇号指独立副本。常数可依赖 $N,\rho,C_0,C,\delta$。若 $\sum_I\mathbb E T_i\gtrsim R^3 b_R$，独立相遇的一阶矩至少为 $cY_R$，故相遇量超过 $c'Y_R$ 的概率有正下界。

## 远反射给逐对增益

令 $D_i=X_i^2-Y_i^2$，取第三色 $Z$。由[对称矩阵切口 (1)](../tensor/cut.md#原格点恒等式)，对 $i\ne j$，
$$
                M_{ij}=\langle (X_f^2-Z_f^2)D_iD_j\rangle .         \tag{2}
$$
两枚都不在桥上时两种颜色的余图项相同。一枚在桥上时余图另一枚为零。两枚全在桥上时第一种保留全部时间，第二种给零。这里桥质量按实色 $X_f^2$ 取一，两磁端由 $\sqrt2 X$ 同时换回 $X$，未额外乘二。

取 $1\le r\le c_\delta R$，$r\le |i-j|<2r$。以 $i$ 为中心，读数 $D_iD_j-\langle D_iD_j\rangle$ 的六个距离 $4r$ 的反射范数都至多 $C B(r)^2$。确实反射平方中四个标签互距至少 $r$，把 $D$ 展开为同平面的两种二荷，以[分离多点 (1)](../twoplane/envelope.md#分离多点)并把全部距离下截到 $r$ 即得。由[跨空带的预测 (1)](../../continuity/prediction.md#结论)到达相隔 $\asymp R$ 的坐标面，反射范数再得 $(r/R)^{1/2}$。另一侧 $\|X_f^2-Z_f^2\|_2\le 2\sqrt3$。于是
$$
        \sup_{\substack{i,j\in I\\ r\le |i-j|<2r}}M_{ij}
                  \ \lesssim\ (r/R)^{1/2}B(r)^2 .                   \tag{3}
$$
对 $r\asymp R$，取空带中分面将 $D_iD_j$ 共同反射，反射平方中四个标签互距至少 $cR$。在该面直接作反射 Cauchy 即得 $O(b_R^2)$。以下可统一按 $r\le R$ 分壳，最后固定倍数的余壳都用 $O(b_R^2)$。

## 一访和高次时间

以 $U$ 表示边长 $O(r)$ 的一块与 $I$ 的交，$T_U=\sum_{i\in U}T_i$。对每个固定整数 $m\ge2$，
$$
     \mathbb E T_U\lesssim r^3 b_R,\qquad
     \mathbb E T_U^m\lesssim_m (r^3 B(r))^m\qquad(1\le r\le R).       \tag{4}
$$
第一式用[一访的盒上界](../twoplane/average.md#结论)，也可对单枚二荷和两普通腿直接作分离多点估计。下面给出同样的高次估计。

先只在互异点 $i_1,\ldots,i_m$ 求和。矩阵切口中将 $\prod T_{i_j}$ 的期望以 $\langle X_f^2\prod D_{i_j}\rangle$ 上控，因桥上始终保持第一色，任意余图中的 $D$ 字矩通过同平面 Fourier 展开非负。两普通端 $u,v$ 与全部标记有间隙，按[分离多点](../twoplane/envelope.md#分离多点)合计费用至多
$C g(\lfloor\min(|u-v|,\delta R)/4\rfloor)$，同点时按该文下截为一的约定使用有界费用。以 $f_uf_v$ 求和至多常数，用
$\sum_{l\le CR} (1+l)^2g(\lfloor l/4\rfloor)\lesssim R^3g_R$
和[普通增长 (1)](../twoplane/regular.md#结论)。在这条引文可把包络指数增大到任一 $3/2<\rho'<3$，因为这只减小包络。二荷的费用令 $d_j$ 为最近其它标记的距离，下截到一，上截到 $\min(r,\lfloor\delta R\rfloor)$，则
$$
              B(d_j)\lesssim_{\delta} B(r)
              \left(1+\sum_{k\ne j}(r/|i_k-i_j|)^\rho\right).
$$
乘积在块内求和至多 $C_m r^{3m}B(r)^m$。逐项展开后每个点至多一条出边。先按叶子求和，每次付 $O(r^3)$。剩余有向圈在一个顶点上先作 Cauchy，用 $2\rho<3$，同样只付 $O(r^3)$，然后按链求和完毕。长度二的圈也在此范围。常数项对应无出边。一般时间幂中重复点用 $T_i\le1$ 归到较低次，因 $r^3B(r)\ge b_1$，由归纳得 (4)。

## 二阶矩的幂尾

取 $m$ 充分大，$\theta=(m-2)/(m-1)$，使 $\eta_0=7/2-\rho(4-\theta)>0$。由 (4) 插值，
$$
       \mathbb E T_U^2
          \lesssim r^6 b_R^\theta B(r)^{2-\theta}.
$$
半径 $r$ 的点对由 $O((R/r)^3)$ 个放大块覆盖，故 (3) 给出
$$
 \begin{aligned}
      \sum_{r\le |i-j|<2r,\ i,j\in I} M_{ij}^2
       &\lesssim (r/R)^{1/2} B(r)^2 (R/r)^3 r^6
                                     b_R^\theta B(r)^{2-\theta}\\
       &\lesssim Y_R^2 (r/R)^{\eta_0}.
 \end{aligned}
$$
最后用 $B(r)\le(R/r)^\rho B(R)$。真正对角 $M_{ii}\le\mathbb E T_i\lesssim b_R$，平方和至多 $C Y_R$，并且 $Y_R\gtrsim R^{3-2\rho}$。按二进半径求和得 (1)，可取 $\eta=\min(\eta_0,3-2\rho)$。
