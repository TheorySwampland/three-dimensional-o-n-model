# 以对端相对响应截断旋转流

**研究推导，待复核。** 在[可见旋转流](current.md)的有限图上用[磁化比的分部](../../../../phase-diagram/work/percolation/picone.md)处理一次空间散度。截断的自变量为一端相对于另一端振幅的对数导数。这样截断产生的空间误差逐项有利，没有截断函数的空间 Lipschitz 损失。另给出一项可与[大角响应点](../../../../phase-diagram/work/fieldpower/cut.md)同用的接收端检验。以下读数和截断都在给定平面振幅的角图上定义。

## 一条柱与对端微分

取任意有限零场铁磁单位球面图，固定 $N\ge3$。沿用上引旋转流的 $V_i,X_i,q_i,\mathcal Z(q),w$，写
$$
 L_i=\tfrac12\widehat{z_i\bar z_w},\quad
 K_{ij}=\mathbb E[X_i X_j\mid q],\quad
 \partial_i=\partial_{q_i},\quad C_{ij}=\partial_i\partial_j\log\mathcal Z .
$$
在正边图连通、$w\ge0$ 非零时作证明，可逐分支使用。固定点 $j$，定义
$$
       f_i=\partial_j L_i,\qquad v_i=f_i/L_i,\qquad
       \mathcal A_{ij}=K_{ij}
               (L_iL_j C_{ij}-f_i\partial_i L_j)\quad(i\ne j).
$$
$\mathcal A$ 尚未对振幅取平均。$q$ 在开立方体内，$L_i>0$，$f_i\ge0$。给光滑实函数表 $g$，置
$$
   (\mathcal Lg)_i=2\partial_i g_i+2(\partial_i\log\mathcal Z)g_i
                                         -\sum_k J_{ik}g_k.
$$
由[截断后的分部 (4)](../../../../phase-diagram/work/fieldpower/cut.md#对截断的一端再分部)的逐列算子，$\mathcal L L=w$。直接将 $D_i^* L_i$ 展开也得同式，$D_i=\partial_{X_i}$ 是可见坐标上的普通偏导。对 $q_j$ 微分得
$$
                         (\mathcal L f)_i=-2C_{ij}L_i .
$$
这是对整列作微分。在 $i=j$ 时 $C_{jj}$ 未必非负，下文不在该处用方程。

给 $t\ge0$，设 $h_i\ge0$ 光滑且在所用的 $i$ 有 $(\mathcal Lh)_i\ge0$，例如 $h=L$；用
$$
     u_i=f_i-t h_i,\quad g_i=(u_i)_+,\quad e_i=\mathbf1_{\{u_i>0\}},
     \quad B_{ik}=(u_k)_+-e_i u_k\ge0 .
$$
对每个确定非负实表 $\eta$，$\eta_j=0$，有
$$
 \boxed{\begin{aligned}
    &2\sum_{i\ne j}\eta_i\,\mathbb E[e_i\mathcal A_{ij}]\\
    &+\sum_{i\ne j}\eta_i\,\mathbb E K_{ij}\Big[
          t e_i\big(2h_i\partial_i L_j+L_j(\mathcal Lh)_i\big)
                      +L_j\sum_k J_{ik}B_{ik}\Big]\\
    &=\sum_{i,k}(\eta_i-\eta_k)J_{ik}\,
                              \mathbb E[K_{ij}L_j g_k].
 \end{aligned}}                                                     \tag{1}
$$
第二行非负。若 $h=L$，$e_i$ 就是 $v_i>t$，在此阈值以上可以对整个带符号的热项取一次空间散度。$t=0$ 时也可在零处取斜率一，便是[未截断的散度](divergence.md)。$B_{ik}$ 只在不同侧可能非零。若 $e_i=0,e_k=1$，它恰等于 $g_k$。

为证 (1)，先有逐项恒等式
$$
    (\mathcal L g)_i
       =-2e_i C_{ij}L_i -t e_i(\mathcal Lh)_i
                                       -\sum_k J_{ik}B_{ik}.
$$
另一方面 $D_i^*g_i=X_i(\mathcal L g)_i+\sum_k J_{ik}(X_i g_k-X_k g_i)$。因 $f_i$ 在 $q_i=0$ 时为零于 $i\ne j$，故 $g_i$ 在此也为零。用 $X_j L_j$ 测试，仅在 $i\ne j$ 分部，得到
$$
  \mathbb E[K_{ij}L_j(\mathcal L g)_i]
     +\sum_k J_{ik}\mathbb E[L_j(K_{ij}g_k-K_{kj}g_i)]
             =-2\mathbb E[K_{ij}g_i\partial_i L_j].
$$
采用正部函数的弱导数即可，或者从零处导数为零的光滑凸近似传递。代入第一式，乘 $\eta_i$ 求和即得 (1)。

## 只在发出微分的一端切幅

若还乘一个非负的 $b(q)$，则 (1) 左边每个被积式都乘 $b$，右边除同样乘 $b$ 外再加
$$
            2\sum_{i\ne j}\eta_i
                           \mathbb E[K_{ij} L_j g_i\partial_i b].
                                                                    \tag{2}
$$
确实对 $X_j L_j b$ 测试，右端多出 $-2K_{ij}g_i L_j\partial_i b$，移项时要按上式的方向计算。
因而若 $b$ 随各 $q_i$ 不增，该项也可直接舍去。若要保留 $L_j$ 的高值，使用 $b=\chi(L_j)$，其中 $0\le\chi\le1$ 不减，则 (2) 非负。用 $g_i\le f_i$，(2) 至多
$$
           2\sum_{i\ne j}\eta_i
                      \mathbb E[K_{ij} L_j\chi'(L_j) f_i\partial_i L_j].
$$
不能只靠截断斜率的符号把这个代价消去。

但可以用余下热项的负部分支付。取 $\tau>0$，$\chi(s)=(1-\tau/s)_+$，在零处取零。因 $\chi+s\chi'\le1$，将 (1) 中未计入的 $1-e_i\chi(L_j)$ 一并加回，有
$$
 \boxed{\begin{aligned}
 2\sum_{i\ne j}\eta_i\mathbb E\mathcal A_{ij}
 \ \le\ &
       2\sum_{i\ne j}\eta_i\mathbb E[(1-e_i\chi(L_j))
                                    K_{ij}L_iL_j C_{ij}]\\
  &+\sum_{i,k}(\eta_i-\eta_k)J_{ik}
                          \mathbb E[K_{ij}(L_j-\tau)_+g_k] .
 \end{aligned}}                                                     \tag{3}
$$
若需要，(1) 的第二行乘 $\chi(L_j)$ 后仍可留在左侧。这里 $t$、$h$ 仍任取，发出微分的 $j$ 也可以另取自己的参数。特别取 $t=0,e_i=1$，则未计入的正部分只剩 $\min(\tau,L_j)$ 代替 $L_j$。若还要对接收点 $k$ 切幅，须保留 $t>0$ 所致的 $f_i\le th_i$ 部分。

## 接收点的一阶测试

在[大角响应点的三维假设 (1)](../../../../phase-diagram/work/fieldpower/cut.md#大角响应点对可见旋转流的贡献)下，$\sigma=R^{-a}$，$0<a<35/144$。仍用本页的单轴 $L$，故应用该文时只差固定倍。取 $0\le\psi\le1$。取 $Q_{CR}$ 内任一组有向近邻对 $ki$。记 $F_\psi$ 为[原流](current.md#有限图恒等式)，$P_\psi=F_\psi+X_{w\psi}$。则
$$
 \begin{aligned}
 &\frac1R\sum_{ki}\sum_{j\ne i}\psi_j
             \mathbb E[K_{kj} L_j \partial_j L_i\,
                              \mathbf1_{\{L_i>\sigma\}}]\\
 &\qquad\le\frac1{2R}\sum_{ki}\psi_k
                    \mathbb E[L_k(L_i-\sigma)_+]
            +C_* R^{-7/16+(9/5)a}\|P_\psi\|_2 .                    \tag{4}
 \end{aligned}
$$
$C_*$ 允许乘任给小幂。特别可以让 $\psi$ 在所有所取的 $k$ 上为零、在所需 $j$ 群上为一。若 $\|P_\psi\|_2\lesssim_*1$，则这一部分绝对和趋零。

证明对 $U=R^{-1}\sum_{ki} X_k(L_i-\sigma)_+$ 用一次[可见分部 (2)](current.md#有限图恒等式)。$\mathbb E P_\psi U$ 恰为上式右边第一个和的两倍，减去左边两倍但包括 $j=i$。因 $L_i$ 随 $q_i$ 也不减，舍去该项只会增加右侧上界。由[截断方差 (2)](../../../../phase-diagram/work/fieldpower/cut.md#高水平截断)，$\|U\|_2\lesssim_*R^{-7/16+(9/5)a}$，得到 (4)。

(3) 和 (4) 分别处理微分的两端。例如两端相距正比于 $R$、$\eta$ 的邻差至多 $C/R$、$g_k\le f_k$ 且只保留 $L_k>\sigma$ 时，右侧通量的绝对和由 (4) 控制。只须拿一对相隔的格盒，用不触及接收盒的 $\psi$，并支付该试验的二阶范数。要使 (3) 的未保留项也小，仍需使 $f_i\le t h_i$ 不承担主要热项，同时让 $f_k>t h_k$ 的低 $L_k$ 部分只有小通量。两处水平不应直接等同。
