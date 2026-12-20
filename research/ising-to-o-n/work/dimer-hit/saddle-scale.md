# 接地鞍点的加权乘积与局部线性空间

这里记录用于[半径微分](saddle-radius.md)的线性估计。所有量只在鞍点上定义。顶点数 $n$ 固定，不限制最大电导。取严格正耦合，选点对 $a,b$，设鞍点二点函数满足 $G_{ia}\ge c>0$。记号接续[首个修正](saddle-first.md#归一化和权重)，为方便下文把该处的归一化 $M$ 改称 $T$。
$$
 \begin{gathered}
 T_{ij}=G_{ij}/(G_{ia}G_{ja}),\qquad k_{ij}=J_{ij}G_{ia}G_{ja},\qquad
 Q=T^{-1}=\mathcal L_k+e_a e_a^{\mathsf T},\\
 V=T^{\circ2},\qquad Z=V^{-1},\qquad K=Z T,\qquad
 q_i=2K_{ib},\qquad s_i=\sqrt{q_i}.
 \end{gathered}
$$
这里 $e_i$ 是标准基列。常数可依赖 $n,c$。对任意点对 $u,v$ 记
$$
 \rho_{uv}=\left(\sum_j q_j(T_{uj}-T_{vj})^2\right)^{1/2},
 \qquad t_i(u)=s_u+\rho_{iu}.
$$
按[接地恒等式](saddle-current.md)，$L_{uv,ab}=G_{ua}G_{va}G_{ba}\rho_{uv}^2/2$。在本文中所有主要估计都在非负权上成立。只在需要取对偶范数时使用完全正图上的 $s_i>0$，后者亦见[支撑判据](cubic/cross.md#共用的块)。

## 空间与约定

有限维实向量空间上引入三个范数，以单位球记号表示估计。例如 $F:H\to P$ 表示算子范数有仅依赖 $n,c$ 的上界，$F:H\to\lambda P$ 还多一个因子 $\lambda$。用标准坐标配对取对偶，星号表示对偶空间。写
$$
  \|u\|_H^2=u^{\mathsf T}Q u,\qquad
  \|u\|_B^2=\sum_j q_j u_j^2,\qquad
  \|u\|_P=\|Q u\|_{B^*}.
$$
因此 $P=T B^*$，等价的单位球是 $v=T h,\ |h_j|\le s_j$。有
$P\subset H\subset B$，这里的包含只表示范数控制。因为 $T$ 有界，$H$ 控制上确界范数，而点乘 $H\times H\to H$ 有界，后者直接展开电导能量即可。记 $D_v=\operatorname{diag}v$，$[v,A]=D_v A-A D_v$。

对每个位置 $i$ 定义三个空间。以 $I_i$ 表示由
$$
                (v-v_i)u,\qquad v\in P,\quad u\in H
$$
生成的空间，取上述单位球乘积的绝对凸包作单位球。$J_i$ 在 $I_i$ 之外再加常数列，取和空间的范数。向量与标量相加减表示在每一项上操作。$I_i$ 中的函数在 $i$ 为零。最后置
$$
       \|z\|_{E_i}=\|z\|_B+\sup_{\|v\|_P\le1}\|(v-v_i) z\|_H.
$$
每个 $I_i$ 都可同 $H$ 点乘，$E_i$ 也可同 $H$ 点乘而保持原范数的常数倍。$P\subset J_i\subset H$，且
$$
        \sup_{\|v\|_P\le1}|v_u-v_w|=\rho_{uw},\qquad
                  |z_u|t_i(u)\lesssim\|z\|_{E_i}.                  \tag{1}
$$
下文用 $F:X\times Y$ 表示双线性型在两个单位球上有界，等价于 $F:Y\to X^*$。所有单位球的线性组合估计也可逐生成元验证。

若 $h\in I_i$，对电导边 $g=uw$，有
$$
 |h_u|\lesssim \rho_{iu},\qquad
 \sqrt{k_g}|h_u-h_w|\lesssim
        \min(t_i(u),t_i(w)).
                                                                    \tag{2}
$$
事实上 $\sqrt{k_g}\rho_{uw}\lesssim \min(s_u,s_w)$，由[首项估计 (3)](saddle-first.md#归一化和权重)中 $Hq\lesssim q$ 得到，此处后一个 $H$ 是该文的耗散矩阵。对 $I_i$ 的生成元用一次乘积法则即得 (2)。

## 电流估计与交换子

以下逐项估计来自[首个修正 (3)、(9)](saddle-first.md)，
$$
 \begin{gathered}
 q\ge0,\quad \sum q_j=2,\quad s_a,s_b\gtrsim1,\qquad
 K\ge0,\quad Kq\lesssim q,\quad Ks\lesssim s,\\
 \sum_{v\ne u}(k_{uv}-Z_{uv})\,\rho_{uv}^2\lesssim s_u^2,\qquad
 Z_{uv}\le0\quad(u\ne v),\qquad 0\preceq Z\preceq Q.
 \end{gathered}                                                      \tag{3}
$$
对 $v\in P$，有
$$
       [v,Q],[v,Z]:H\to B^*,\qquad
              [v,T]:H^*\to P.                                      \tag{4}
$$
例如 $Q(vw)-v Qw$ 在 $j$ 的值是
$w_j(Qv)_j-\sum_l k_{jl}(v_j-v_l)(w_j-w_l)-\mathbf1_{j=a}v_a w_a$，由 (3) 得到所需界。对 $Z$ 亦然，因为 $Z\mathbf1=e_a$，$Zv=K Qv$，且边能量不大于 $H$ 能量。最后对逆矩阵取交换子。

更一般地，若 $C$ 对称，$C:H^*\to H$，$C:B^*\to P$，$[v,C]:H^*\to P$，则
$$
                       C:J_i^*\to E_i.                            \tag{5}
$$
先用 $C B^*\subset J_i$ 得 $B$ 范数，再写
$(v-v_i)C z=C((v-v_i)z)+[v,C]z$，用对偶即可。特别 $T:J_i^*\to E_i$。反向有 $Q:E_i\to J_i^*$，因为
$Qz$ 在常数列上的配对为 $z_a$，而 $(v-v_i)Qz$ 的 $H^*$ 范数由 (4) 控制。因此 $T$ 把 $J_i^*$ 同构到 $E_i$，等价常数一致。

还要用
$$
                    T Z:H\to H,\qquad T Z:E_i\to E_i.              \tag{6}
$$
第一项由 $Z\preceq Q$。$TZ=K^{\mathsf T}$ 保持 $B$ 范数的有界性，这是因为 $K_{jl}s_l\lesssim s_j$。对 $[v,TZ]$ 使用 (4) 和对偶，具体地写作
$$
            [v,TZ]=T\big([v,Z]-[v,Q]TZ\big):B\to H.
$$
这给出 (6) 的第二项。

## 电导逆算子的局部权

有
$$
                K_{jl}\,t_j(l)^2\lesssim s_j^2.                    \tag{7}
$$
先证每个实际边 $g=ju$ 上
$$
       k_g |T_{jl}-T_{ul}|^2 \,\rho_{jl}^2
                               \lesssim k_g \rho_{ju}^2.            \tag{8}
$$
令 $h=T(e_j-e_u)$，则 $h_a=0$。对 $p\in P$，记 $w=p-p_j$。待证的强一点形式是
$\|w h\|_H\lesssim\rho_{ju}$。用乘积恒等式
$$
     \|wh\|_H^2 =
     \langle w^2h,Qh\rangle+
            \sum_{x<y}k_{xy} h_x h_y(w_x-w_y)^2.
$$
首项为 $-w_u^2 h_u$，由 $|w_u|\le\rho_{ju}$ 与 $h$ 有界控制。和式绝对值由 (3) 至多为 $C\|h\|_B^2=C\rho_{ju}^2$。取 $l$ 处值并对 $p$ 取上确界，得到 (8)。

记 $\mathcal H_{jl}=\sum_{u}k_{ju}(T_{jl}-T_{ul})^2$。用
$$
   K=(2D)^{-1}(I-P_*)^{-1},\qquad
   P_*=(\mathcal H+e_a\mathbf1^{\mathsf T})(2D)^{-1},
   \qquad D=\operatorname{diag}(T_{ii}).
$$
$P_*$ 的列和一致严格小于一。由 (8)、(3)，有 $(P_*)_{jl}\rho_{jl}^2\lesssim s_j^2$ 以及 $P_*q\lesssim q$。如[简单路径估计](saddle-current.md#不随电导退化的损耗)，逆元由有限条简单路径的权重和控制。在每条路径上以三角不等式将 $\rho_{jl}^2$ 压到逐步增量的平方和。对每一增量用刚才的单步界，沿此前路径反复用 $P_*q\lesssim q$。于是 $K_{jl}\rho_{jl}^2\lesssim s_j^2$，再加 $Kq\lesssim q$ 即得 (7)。

## 鞍点对角反演

写 $\mathcal L_{\lambda}$ 为边权 $k_{uv}(\lambda_u+\lambda_v)$ 的 Laplace 矩阵。映射
$$
       \mathcal A\lambda=2D\lambda-\operatorname{diag}(T\mathcal L_\lambda T)
$$
中取矩阵的 $\operatorname{diag}$ 表示取对角列。该映射的逆为
$$
                 \mathcal A^{-1}z=T Z z-\tfrac12 z_a\mathbf1.       \tag{9}
$$
事实上
$\mathcal L_\lambda=Q D_\lambda+D_\lambda Q-\operatorname{diag}(Q\lambda)-\lambda_a e_ae_a^{\mathsf T}$，
故 $\mathcal A\lambda=V Q\lambda+\lambda_a\mathbf1$，在 $a$ 的值为 $2\lambda_a$。

除 $H$ 和 $E_i$ 之外，(9) 保持如下逐点界，允许常数变化。
$$
 \begin{aligned}
 &|z_u|t_i(u)^2\lesssim s_i^2,\\
 &|z_u|s_u[t_i(u)+t_l(u)]\lesssim s_i s_l,\\
 &|z_u| s_u\lesssim s_i s_l,\qquad
    |z_u|\lesssim1 .
 \end{aligned}                                                       \tag{10}
$$
这些条件分别使用。只须对 $K_{uv} z_u$ 在固定 $v$ 处验证相应界，再有限求和。第一条用 $\rho_{iv}\le\rho_{iu}+\rho_{uv}$ 和 (7)。第二条再用 $K_{uv}s_v\lesssim s_u$ 及 $K_{uv}s_v \rho_{uv}\lesssim s_u^2$。第三行同理。常数投影项由 $s_a\gtrsim1$ 处理。

## 对角与迹的两个用法

若对称矩阵 $B_0$ 满足 $B_0:H^*\to H$，则 $\operatorname{diag}B_0\in H$。若还满足 $B_0:H^*\to\lambda E_i$，则 $\operatorname{diag}B_0\in\lambda E_i$。用 $H$ 正交基把矩阵分解为至多 $n$ 项，第一因子保留较强的 $E_i$ 界，第二因子在 $H$ 有界，逐项相乘即可。

另一个规则用于微分估计。若一个矩阵值函数 $F$ 满足 $D_w F$ 在 $H$ 方向有界，需要估计反复出现的自由指标与导数指标重合的和，可以用恒等式
$$
       \sum_j u_j (B D_{e_j} F\,x)_j
        =\operatorname{tr}\big[h\longmapsto u\circ (B D_h F\,x)\big].
                                                                    \tag{11}
$$
右侧只要在 $H\to H$ 中一致有界，左侧就一致有界，因 $n$ 固定。这里 $D_h F$ 指方向导数，和向量的对角乘子 $D_v$ 以是否作用在函数上区分。后文用 $\partial[h]$ 表示这种导数以避免混淆。不能对任意 $j$ 直接把 $e_j$ 看成有界的 $H$ 方向。
