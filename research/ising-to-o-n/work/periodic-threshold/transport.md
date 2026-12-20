# 横向核平方根的两图比较

## 端点估计

取两个有限铁磁单位球面图，边与实场的约定同[双曲路径](metric.md)，先取 $N\ge3$，两组实场都在同一个 $\dim E\le\max(1,N-3)$ 的空间内。下文另外允许 $N=2$ 且两图均为零场。$Z$ 为共同未受场轴，$K_{ai}^{(q)}=\langle Z_aZ_i\rangle_q$。以 $l$ 遍历单点及无向边，记
$$
 \begin{aligned}
 K_{al}^{(q)}&=\sum_{i\in l}K_{ai}^{(q)},\\
 d_{\{i\}}&=|H_i^{(2)}-H_i^{(1)}|,\\
 d_{\{i,j\}}&=|J_{ij}^{(2)}-J_{ij}^{(1)}|
                    +|\sqrt{J_{ij}^{(2)}}-\sqrt{J_{ij}^{(1)}}|,\\
 S_{ab}&=\sum_l d_l\sqrt{K_{al}^{(1)}K_{bl}^{(2)}} .
 \end{aligned}
$$
第一行在 $l$ 为单点时与原点核一致。则
$$
 \boxed{\qquad
 |\sqrt{K_{ij}^{(2)}}-\sqrt{K_{ij}^{(1)}}|
       \le C_N\big(\sqrt{S_{ii}S_{jj}}+\sqrt{S_{ij}S_{ji}}\big).
 \qquad}                                                             \tag{1}
$$
对 $n$ 个单位方向的线性自旋读数的乘积 $F$，标号表记为 $A$，则
$$
 |\langle F\rangle_1-\langle F\rangle_2|
 \le C_{N,n}\sum_l d_l
   \sqrt{\left(\sum_{a\in A} K_{al}^{(1)}\right)
         \left(\sum_{a\in A} K_{al}^{(2)}\right)} .                   \tag{2}
$$
此式可在 $d_{\{i,j\}}$ 中删去平方根之差。若 $N\ge3$ 且 $\dim E\le N-3$，可取 $C_{N,n}=C_N^n$。

## 少一个未受场轴时的微分

在两图插值的中间还要使用一根方向 $e\perp(E+\mathbb R Z)$ 加场。当 $N\ge3$ 且 $\dim E\le N-3$，[三窗界 (1)、(3)](triangle.md)适用于全部中间图。同时，[两窗分解](factor.md)可控制任意单项式的场及边响应。

剩下的是 $N=3,\dim E=1$ 和 $N=2,\dim E=0$。两者在途中各有一根未受场轴。暂把这根轴改记为 $Y$，给定一条物理边 $kl$，记 $\Delta_a=K_{ak}+K_{al}$。两种情形都成立
$$
 |\partial_{J_{kl}}K_{ij}|
 \le C(1+J_{kl}^{-1/2})\sqrt{K_{ij}\Delta_i\Delta_j}.                \tag{3}
$$
证明如下。用[平面场二态矩阵 (9)–(12) 及圆周推论](../dimer-hit/cubic/planar-qubit.md)。其 (9) 已给三点场响应
$$
 |\operatorname{Cov}(Y_iY_j,X_k)|\le2\sqrt{K_{ij}K_{ik}K_{jk}}
$$
对任一受场空间的单位读数 $X_k$ 成立，并允许正仿射因子。乘 $1+X_l/2$ 后，每个 $K$ 至多变为原来的三倍，这是给定除 $Y$ 外的投影后符号二点非负的结果。写 $f=1+X_l/2$，用
$$
 \operatorname{Cov}(Y_iY_j,f X_k)
 =\langle f\rangle\operatorname{Cov}_f(Y_iY_j,X_k)
    +\langle X_k\rangle_f\operatorname{Cov}(Y_iY_j,f).
$$
因此受场空间内两读数的乘积项满足没有 $J_{kl}^{-1/2}$ 的 (3)。

对 $Y_kY_l$ 项，作单个复倾斜 $1+\mathrm i Y_l$，其归一分母为一。记 $D_{ab}=K_{ab}+K_{al}K_{bl}$。这是倾斜后 $\mathrm iY_a,\mathrm iY_b$ 的负协方差。对三标号 $i,j,k$ 用同页式 (11)，得
$$
 \left|\kappa(Y_i,Y_j,Y_k,Y_l)-2 K_{il}K_{jl}K_{kl}\right|
                            \le2\sqrt{D_{ij}D_{ik}D_{jk}}.
$$
事实上左边括号是倾斜后三个 $\mathrm iY$ 的三阶累积量，直接展开均值即可。由 $D_{ij}\le K_{ij}+\Delta_i\Delta_j$，$D_{ik}\le\Delta_i$，$D_{jk}\le\Delta_j$，恢复四点中另外两种配对得
$$
 |\operatorname{Cov}(Y_iY_j,Y_kY_l)|
          \le C(\sqrt{K_{ij}\Delta_i\Delta_j}+\Delta_i\Delta_j).
$$
另一上界 $C(1+J_{kl}^{-1})K_{ij}$ 由[条件符号恢复一边](triangle.md#四边响应)直接得到，取小即给 (3)。一般坐标词在这两种维数下直接使用平面场二态矩阵的 (12)，常数允许为 $(C n)^n$。

## 高度的两个指数上界

使用[同时改场和改边的路径](metric.md#双曲路径)。每个改动各取一实数中心 $\tau_l$。为给 (1) 使用，边改为在 $|t-\tau_l|\le1$ 内对 $\sqrt{J_l}$ 作线性插值。于是
$$
                  |\dot J_l|(1+J_l^{-1/2})\le C d_l
$$
几乎处处成立，恒零的边可略去。每条变动边对两端的高度贡献均取 $B_N d_l\exp(-(|t-\tau_l|-1)_+)$，$B_N$ 充分大，仍有 $|\dot m_a|\le Y_a=e\cdot m_a$。$N=2$ 时此处用圆周的[同轴协方差界](../ising-ii/signed.md)与前节的多项式界。全局旋转恒等式为 $Y_a=\sum_i K_{ai} y_i$，$y_i$ 是总高度。沿路径均留 $\epsilon/(2\cosh t)$ 作为额外高度。

所测横向核始终取垂直于 $E$ 及 $e$ 的轴，在两端与原来定义一致。由 (3) 及三点场响应，或者[三窗界](triangle.md)，有
$$
             \left|\frac d{dt}\sqrt{K_{ij}}\right|
                    \le C_N\sqrt{Y_iY_j}.                            \tag{4}
$$
确实所有场改动的速度至多本点高度，边改动速度乘 $1+J_l^{-1/2}$ 至多常数乘该边贡献的高度，逐项求和后用 Cauchy–Schwarz。若核可能为零，可先在根号内加正小量再积分。对 (2) 同样有
$$
             \left|\frac d{dt}\langle F\rangle\right|
                    \le C_{N,n}\sum_{a\in A}Y_a .                    \tag{5}
$$
只证明 (5) 时可直接对 $J_l$ 线性插值并按 $|\Delta J_l|$ 给高度。

记 $A_a^-,A_a^+$ 分别为 $\lim_{T\to\infty}e^T Y_a(-T),\lim_{T\to\infty}e^T Y_a(T)$。因为 $|(\log Y_a)'|\le1$，
$$
 Y_a(t)\le\min\{e^t A_a^-,e^{-t} A_a^+\},\qquad
 \int Y_a(t)\,dt\le2\sqrt{A_a^- A_a^+}.
$$
当 $\epsilon\downarrow0$ 时两个极限系数分别至多
$$
       C_N\sum_l d_l e^{-\tau_l}K_{al}^{(1)},\qquad
       C_N\sum_l d_l e^{\tau_l}K_{al}^{(2)} .
$$
对 (5) 可直接把 $\sum_{a\in A}Y_a$ 作为一个高度使用，积分后逐项优化中心，即得 (2)。

将 (4) 积分，先用 Cauchy–Schwarz，得到
$$
 |\sqrt{K_{ij}^{(2)}}-\sqrt{K_{ij}^{(1)}}|
          \le C_N(A_i^- A_j^- A_i^+ A_j^+)^{1/4}.
$$
对任意 $\lambda,\mu>0$，先用算术几何平均将末项放大为
$$
 \tfrac12\sqrt{(\lambda A_i^-+\lambda^{-1}A_j^-)
                (\mu A_i^++\mu^{-1}A_j^+)}.
$$
代入上界后再对所有 $\tau_l$ 取下确界，得到
$$
 C_N\sum_l d_l
     \sqrt{(\lambda K_{il}^{(1)}+\lambda^{-1}K_{jl}^{(1)})
            (\mu K_{il}^{(2)}+\mu^{-1}K_{jl}^{(2)})}.
$$
按四项拆开根式，得
$$
 C_N\left(\sqrt{\lambda\mu} S_{ii}+S_{jj}/\sqrt{\lambda\mu}
           +\sqrt{\lambda/\mu} S_{ij}+\sqrt{\mu/\lambda} S_{ji}\right).
$$
$\lambda\mu$ 和 $\lambda/\mu$ 可独立优化，故有 (1)。

## 固定窗密度的外图误差

若 $N\ge3,\ \dim E\le N-3$，取一个两图共同的固定窗 $A$。要求其内场及接触它的全部边一致，模长与强度之和至多 $D$，改动均在窗外。记 $p_A^{(q)}$ 为各自在球面乘积先验下的边缘密度。则有
$$
 \boxed{\quad
 \left\|p_A^{(1)}-p_A^{(2)}\right\|_\infty
  \le C_{N,D}\sum_l d_l
          \sqrt{\left(\sum_{a\in A}K_{al}^{(1)}\right)
                \left(\sum_{a\in A}K_{al}^{(2)}\right)} .
 \quad}                                                             \tag{6}
$$
此处也可去掉 $d_l$ 里的平方根之差。说明这一点时，删掉 $A$ 内全部点，外图横向核加一圈标。给定窗内读数 $v$ 后，需比较的外图期望为
$$
                 \left\langle\exp\left(\sum_{a\in A,x\notin A}
                              J_{ax}v_a\cdot s_x\right)\right\rangle_\circ .
$$
直接在删窗后的插值路径上用 (5)，展开指数，按阶选出一个标号求和，因 $\sum J_{ax}\le D$，导数绝对值至多
$$
         C_N\sum_{n\ge1}\frac{C_N^n n D^{n-1}}{n!}
                   \sum_{a\in A,x\notin A} J_{ax}\,Y_x^\circ .
$$
对最后一个加权高度整体使用两指数上界，就得到 (6) 右边把 $\sum_{a\in A}K_{al}$ 换成 $\sum_{a\in A,x\notin A}J_{ax}K_{xl}^\circ$ 的形式。对于每个 $a\in A,i\notin A$，
$$
                \sum_{x\notin A}J_{ax}K_{xi}^\circ\le C_{N,D}K_{ai}.
$$
证明与[恢复两个端点](factor.md#两窗联合密度)相同，这次只开一条接触 $A$ 的新增边 $ax$，要求 $x$ 已在余图接到 $i$，再对 $x$ 求和。投影密度比、全闭概率和簇权均有固定正下界，孤立点 $a$ 的平方幅度平均为 $1/N$。最后加回共同的窗内权并归一化，所有配分比均在只依赖 $D$ 的正紧区间内。这证明了 (6)。

例如零场三维体磁化率有限时，任意铁磁外图在半径 $R$ 的公共格点内区中，根附近任意固定窗的密度与体极限相差至多 $C e^{-cR}$。先与大周期图比较，照[共同内区](metric.md#共同内区)把两套外部隔开，只在距离约 $R/2$ 的边上改动。大周期极限一侧有指数小的二点，另一侧用有界性即可。此结论没有要求任意外图上的磁化率一致有界。
