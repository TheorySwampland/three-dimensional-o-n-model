# 连续对数宽度配对后的单键平均

**格点平均恒等式及条件结论，研究推导待复核。** 固定三维零场自由 XY 的 $\beta_\chi$。沿用[单键传递](scale.md)的 $z_x,G,g,X_k,A_k,D_k,\lambda_k$。这里不预设尺度律。让两个端的**对数尺度**在中档左右等距移动，按宽度的倒数平均。换序后两端的权相差一个有界离散或连续 Hilbert 变换乘趋零系数。这使平移项自动消去，并把反演项放回同一份正权下。下面还证明这个权保留真实的非高斯复返分量。

## 原格量与条件

写 $r(t)=\lfloor 2^t\rfloor$，按[双倍阶平均](../average.md#一个可在原格计算的量)取盒单位。设 $Y=(y_1,\ldots,y_{4m})$ 为互异点表，支在 $x_1>0$。前半取 $z$ 后半取 $\bar z$，记
$$
  H_t(Y)=A_{r(t)}^{-2m}\prod_{i\le 2m}z_{[r(t)y_i]}
                         \prod_{i>2m}\bar z_{[r(t)y_i]},
       \qquad S_t(Y)=E H_t(Y).
$$
$O_m$ 为其中任意非空开集，闭包紧含于上述构形域，逐点反演 $I y=y/|y|^2$ 保持 $O_m$。令 $w_d(Y)=\prod_i|y_i|^{-2d}$，$1/2\le d\le1$。对中心 $t$，置 $k=r(t-1)$，普通键差为 $D_k=z_{(2k+1)e}-z_{2ke}$，$e=e_1$。取
$$
   B_{t,h,d}(Y)=\frac{k}{A_k}E\left[D_k\left(
      \bar z_{ke}H_{t-h}(Y)+\bar z_{(3k+1)e} w_d(Y) H_{t+h}(IY)
                                           \right)\right].
$$
取仅依赖 $O_m$ 的固定 $h_0\ge4$ 足够大。对 $T\to\infty$ 定义
$$
 J_{T,d}(Y)=\frac1{T\log T}
        \int_{\substack{h\ge h_0,\ t-h\ge1,\ t+h\le T}}
                                 B_{t,h,d}(Y)\,dt\,\frac{dh}{h}.
$$
分离点在任一固定档内可按最近格点读，所以两个积分在每个有限 $T$ 上只涉及有限个格点量。

若对无界多个 $m$，有
$$
    \boxed{\qquad
       \liminf_{T\to\infty}\min_{1/2\le d\le1}
                  \int_{O_m}[-J_{T,d}(Y)]_+\,dY=0 ,
       \qquad}                                                       \tag{1}
$$
则有**同一条**非高斯共形磁场子列，维数 $1/2<\Delta<1$，可选为双向复返场。尚未在 XY 证明 (1)。正部在所有中心及所有宽度平均之后取。只将第二个端改为同一未倒置的构形并取权一时，下文会无条件给整个平均 $O_m(1/\log T)$。该消去本身不推出 (1)。

## 换序消去端权差

定义 $\lambda(t)=\lambda_{r(t-1)}$，在 $[1,T]$ 外延成零。令
$$
   W_T^\pm(t)=\frac1{\log T}\int_{h_0}^{T}
                                 \lambda(t\pm h)\frac{dh}{h},
                 \qquad W_T=\tfrac12(W_T^++W_T^-).
$$
这些量非负且一致有界。由[键公式 (1)](scale.md#原格公式)，在两个端使用所列点词得
$$
       B_{t,h,d}(Y)=\lambda(t)\big(w_d(Y)S_{t+h}(IY)-S_{t-h}(Y)\big)
                       +O_m(2^{-h/2}).
$$
确实同一侧标签两两相距至少固定倍的端尺度，故同侧配对费用仍为常数。所有跨端估计及反射移带在点词上不变。$h_0$ 足够大以留出内侧与外侧的空带。

换序，保留单端落在 $[1,T]$ 的条件，略去另一端的边缘损失至多 $C_m (T\log T)^{-1}\int_{h_0}^T 2h\,dh/h$。两个端分别得到 $W_T^-,W_T^+$。由 Plancherel 有
$$
       \|W_T^+-W_T^-\|_{L^2(\mathbb R)}
                         \le C \sqrt T/\log T .
$$
其乘子除常数外是 $(\log T)^{-1}\int_{h_0}^T\sin(\xi h)\,dh/h$，小于 $1/|\xi|$ 的部分用 $|\xi| h$，其余用分部积分。故一致于 $Y\in O_m$ 和 $d$，
$$
 \boxed{\quad J_{T,d}(Y)=\frac1T\int_1^T W_T(t)
                \big[w_d(Y)S_t(IY)-S_t(Y)\big]\,dt
                      +O_m(1/\log T).\quad}                         \tag{2}
$$
即使 $\lambda(t)$ 震荡，也不需为端权差另选子列。

## 慢权不会删掉正斜率的表

对 $[1,T]$ 上任意可测 $0\le F\le1$，
$$
 \frac1T\int_1^T W_T F\,dt
    \ge c\left(\frac1T\int_1^T \lambda F\,dt\right)^2
                                   -O_{h_0}(1/\log T).               \tag{3}
$$
令 $b=\lambda F$，左边至少是常数乘
$$
       \frac1{T\log T}
          \iint_{|u-v|\ge h_0}\frac{b(u)b(v)}{|u-v|}\,dudv .
$$
对每个二幂 $h_0\le s\le T$，把区间切成长度至多 $s$ 的相邻段，至多 $2T/s$ 段。由各段积分的平方和，$|u-v|\le s$ 上的未带权双积分至少为 $s(\int b)^2/(2T)$。去掉 $|u-v|<h_0$ 损失至多 $C h_0 T$。逐项乘 $1/s$ 并求和，用 $\sum_{s\ge l}1/s\le 2/l$ 对二幂成立，即得 (3)。

令 $P_t$ 为尺度 $r(t)$ 的盒单位场律。在同一列 $T$ 上取三种经验测度的联合弱极限
$$
 \nu_T=\frac1T\int_1^T\delta_{P_t}\,dt,\qquad
 \mu_T=\frac1T\int_1^T W_T(t)\delta_{P_t}\,dt,\qquad
 \widetilde\nu_T=\text{整数 }j\le T\text{ 的双向表前缀经验律}.
$$
分别记极限为 $\nu,\mu,\widetilde\nu$，其中 $\mu$ 允许未归一。极限 $\nu$ 的支撑包含 $\widetilde\nu$ 的零号边缘的支撑。事实上写 $t=j+u$，$0\le u<1$，由[盒单位的连续变标](../../non-gaussianity/selection/return.md#结论)，$\nu$ 为零号边缘按倍率 $2^u$ 变标再取 $u$ 平均。有限个端部的误差无关极限。变标对倍率和场律都连续，故包含 $u=0$ 的支撑点。

对任意 $P_t$ 的聚点 $P$，若其分离二点不恒为零，则沿趋于它的序列 $\lambda(t)$ 有严格正的极限。记 $C_P(x)$ 为盒单位下的点积二点密度，$M_P(a)$ 为点积二点在最大范数半径 $a$ 中的质量，包括可能的原点质量。由于 $k/r(t)\to1/2$，用[分离差商收敛](../../ward/flux/chart.md#结论)及盒边界零质量，
$$
 \lambda(t)\longrightarrow
        \Lambda(P)=-\frac{\partial_1 C_P(e/2)}{16 M_P(1/2)} .        \tag{4}
$$
确实 $A_k/A_{r(t)}\to8M_P(1/2)$，另有 $k/r(t)\to1/2$。由[正 Yukawa 叠加](../../non-gaussianity/spectrum/rank.md)，非零分离核具有严格负的径向导数。纯接触时 (4) 仍成立并为零。右侧在聚点集上连续，分母由固定倍程下界严格离零。因而对一切连续 $0\le F\le1$，(3) 给出
$$
                \mu(F)\ge c\,\nu(\Lambda F)^2 .                    \tag{5}
$$
这说明 $\operatorname{supp}\mu$ 含 $\operatorname{supp}\nu$ 中所有非纯接触的点。允许 $m$ 改变时 $h_0$ 也改变，(5) 中的 $c$ 仍可取同一常数，因为 $h_0$ 固定时只影响 (3) 的余项。

## 应用双倍阶平均

对满足 (1) 的每个 $m$ 固定达到下极限的序列，连同 $d\to d_m$ 及三种测度抽取极限。由 (2) 和分离核紧性，$\mu$ 平均的 $4m$ 阶核在 $O_m$ 上满足相应单侧反演，交换 $Y,IY$ 后得等号。解析延拓给全部分离构形，故[双倍阶平均引理](../average.md#双倍阶的平均反演强制逐场反演)把 $\operatorname{supp}\mu$ 上的每个场恢复至 $2m$ 阶的伸缩和反演律。$\mu$ 非零由 (5) 及下面的非高斯频率保证。

由支撑包含，整数前缀经验极限的零号边缘中每个非纯接触场也有同一结论，纯接触场的分离磁核由配对全为零。再送 $m\to\infty$，取 $d_m$ 与整数前缀经验极限的共同聚点，按[前缀选择](../average.md#从有号平均选出一条真格距子列)及[严格复返频率](../../non-gaussianity/recurrence/window.md#全部前缀上的频率与每个固定长度的过去窗口)得到所述真实非高斯共形子列。平均律本身无须是任何原格的聚点。
