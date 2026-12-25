# 固定端强度在中面上的纵向信息

取[对称固定端柱](angle.md)，固定自由横截面 $B_R=[-4R,4R]^2$，让长度 $2k+2$ 改变。原三维 XY 耦合为 $\beta>0$，实际两端角都为零。将固定端删去，在两张紧邻端面的内层上加场表 $u,v$，各处原强度为 $\beta$。在同一图上把这两张纵向场表同时乘以 $\lambda>0$，写 $h=\lambda(u+v)$。中央真层为 $J$。以下有限图估计不预设磁场标度律，研究推导，待复核。

## 角与强度的两个 Fisher 信息

记 $X_i=\cos\theta_i$、$Y_i=\sin\theta_i$，$K_h(i,j)=\langle Y_iY_j\rangle_h$，$C_h(i,j)=\operatorname{Cov}_h(X_i,X_j)$。置
$$
       T_k(\lambda)=\lambda^2 u^{\mathsf T}K_h v,\qquad
       L_k(\lambda)=\lambda^2 u^{\mathsf T}C_h v,\qquad
       t_k=T_k(1).
$$
若 $x,y$ 分别是两端上任意实系数，按中面镜像彼此对应，则中面反射及条件独立给
$$
 \operatorname{Var}(\mathbb E[x\cdot X\mid J])=x^{\mathsf T} C_h y,
 \qquad
 \operatorname{Var}(\mathbb E[x\cdot Y\mid J])=x^{\mathsf T} K_h y .
$$
因此中面对共同转角的 Fisher 信息是 $4T_k(\lambda)$，对共同对数强度的 Fisher 信息是 $4L_k(\lambda)$。即使只沿两侧任意不同的有号强度掩膜求导，掩膜模逐点不超过一时，后一 Fisher 信息仍至多 $4L_k(\lambda)$。因为纵向协方差逐项非负，单侧预测的平方可把两个掩膜换成一，两侧之和再用三角不等式。

有
$$
 \boxed{\qquad
     2L_k(\lambda)\le\lambda T_k'(\lambda),\qquad
     2\int_1^\infty L_k(\lambda)\,\frac{d\lambda}{\lambda}
                                      \le t_{k-1}-t_k .
     \qquad}                                                        \tag{1}
$$
事实上由[全局旋转与正场比较](../../lee/response.md)，$m(h)=K_hh$，$D_v m=C_h v$，且 $(D_v K_h)_{ij}\le0$。于是
$$
   L_k=T_k+\lambda^3 u^{\mathsf T}(D_v K_h)(u+v).
$$
最后一项中只保留右端的 $v$ 就得到将右侧场强单独作对数微分的 $T_k$ 导数。两端分别相加，得到更精确的分解
$$
  \lambda T_k'(\lambda)=2L_k(\lambda)
     -\lambda^3 u^{\mathsf T}(D_v K_h)u
     -\lambda^3 v^{\mathsf T}(D_u K_h)v .                            \tag{2}
$$
后三项按所写符号均非负。令 $\lambda\to\infty$，两张内层也被固定，故 $T_k(\infty)=t_{k-1}$。固定有限格图时，可在两个场层上先用各自场方向的归一化 von Mises 概率作参考，移动场方向时同时换元，剩下的内部边作用及其相位导数一致有界，故可在强度极限后微分。(1) 得证。

设 $P_{k,\lambda}$ 是 $J$ 的全部真角的律。对任意固定 $M>1$，
$$
        \sup_{1\le\lambda\le M}
                  \|P_{k,\lambda}-P_{k,1}\|_{\rm TV}^2
           \le \tfrac12\log M\,(t_{k-1}-t_k).                        \tag{3}
$$
直接积分密度平方根的导数，其 $L^2$ 范数关于对数强度正是 $\sqrt{L_k}$。平方根的二阶距离控制总变差，故由 Cauchy 得 (3)。

## 在原强度取值

仍有固定横截面上的逐长度估计
$$
 \boxed{\quad
     2L_k(1)\le T'_k(1)
        \le C_\beta\log^2(2R)\,(t_{k-1}-t_k)+C_\beta R^{-4}.
 \quad}                                                             \tag{4}
$$
为证第二步，给两场分别取复数倍 $z,w$，用 $p(z,w)$ 记配分函数除以撤场配分函数后取对数。由[右半平面稳定性](../../lee/response.md#单点谱表示)，在 $\Re z,\Re w>0$ 内有全纯对数，选取正实处为实的支。无场坐标可先加正场再用 Hurwitz，简单连通性允许选支。因两场各只有 $O(R^2)$ 个项，
$$
                   \Re p(z,w)\le C_\beta R^2 (|z|+|w|).
$$
在以 $(3/2,3/2)$ 为心的半径 $5/4$ 双圆盘内，$\Re p$ 上界为 $C_\beta R^2$。中心的 $p$ 由 Jensen 非负。沿过中心的复直线使用圆盘上的实部上界，得半径 $9/8$ 双圆盘内 $|p|\le C'_\beta R^2$。故在以 $3/2$ 为心、半径一的圆盘内，$\lambda^2\partial_z\partial_w p(\lambda,\lambda)$ 同样至多 $C_\beta R^2$。这给 $L_k$ 的统一解析界。

为同时处理 $T_k'$，按[稳定多项式](../../lee/response.md#单点谱表示)允许每点的两个外场复变量 $h^+,h^-$ 分别取右半平面的任意值。在左端取 $z e^{\pm\mathrm i a}u_i$，右端取 $w e^{\pm\mathrm i b}v_i$。只要 $|a|,|b|$ 在足够小的固定圆盘内，仍在右半平面，配分积分的实部对数上界不变。于这四个变量的多圆盘内用同一论证，$T_k(\lambda)=\partial_a\partial_b p(\lambda,\lambda,0,0)$ 在半径一圆盘内有 $C_\beta R^2$ 界，$T_k'$ 在半径 $3/4$ 内也如此。

取 $N=C\lceil\log(2R)\rceil$ 充分大，以 $3/2$ 处的 Taylor 多项式 $P$ 一致逼近 $[1,2]$ 上的 $T_k'$，误差至多 $R^{-6}$，由几何余项即可。对次数至多 $N$ 的多项式，
$$
                 \max_{[1,2]}|P|\le (N+1)^2\int_1^2|P|.
$$
例如在 $[1,2]$ 上按平移缩放的 Legendre 多项式展开，第 $j$ 阶基函数上确界一，平方积分为 $1/(2j+1)$。现在 $T_k'\ge0$，所以最后积分至多 $T_k(2)-T_k(1)+R^{-6}$。由 (1) 后的强度极限得 (4)。

## 同一批较短柱

回到 $\beta_\chi$ 及标准柱的纪录半径 $R$，记 $T=t_R$。在 $\lceil R/2\rceil\le k\le R$ 内，
$$
 \begin{aligned}
   &T\le t_k\le C T,\qquad
     \sum_{k=\lceil R/2\rceil}^{R}L_k(1)\le C\log^2(2R) T,\\
   &\frac1R\sum_{k=\lceil R/2\rceil}^{R}
         \sup_{1\le\lambda\le M}
             \|P_{k,\lambda}-P_{k,1}\|_{\rm TV}^2
                                      \le C\log M\, T/R .
 \end{aligned}                                                       \tag{5}
$$
下界由[加一张固定中间层](../../large-charge/slab.md#固定中间层与极限)给长度单调。上界把靠左固定层分成有界多个直径至多 $R/20$ 的小片，按[两端分片](../../lee/series.md#串联与分片)逐片估计。每片都可在距其半径 $4m$ 之外加锁到另一端，$m=\lfloor R/10\rfloor$，再由[标准柱比较](../../os/vector/twist.md#把三维环带压到一个标准柱体)控制在 $C\mathcal T_m\le CT$。这里也覆盖 $k=\lceil R/2\rceil-1$，小 $R$ 调整常数即可。其余由 (3)、(4) 沿长度望远镜，使用[临界曲率正下界](../../lee/series.md#有限尺度判据)吸收余项。

因此在至少固定比例的同截面柱长上，真中面的端强度 Fisher 与端转角 Fisher 的比至多 $C\log^2(2R)/R$。即使有大曲率纪录，因 $T=o(R)$ 由[起点零刚度](../../continuity/onset.md)得到，中面对场强放大固定倍数的总变差在比例趋于一的柱长上仍趋零。另可取 $\log M=o(R/T)$。这里比较强度和转角，未把对强度的不可见性推广到对端角也不可见。
