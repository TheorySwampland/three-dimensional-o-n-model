# 给定双流总表后的穿面净数

研究推导，待复核。由[面内净数的周长估计](perimeter.md)，即使已给出两份流相加的**全部无向重数**，大周长时一列定向的穿面净数仍有局部正态近似，只须保留总表强制的奇偶。给定总表后的反号不对称更小。用于假设的中间温带时，在任一 $R^\alpha$ 孔径、$0<\alpha<1$ 上，全部格子的条件总变差平方和趋于零。若仅对各格的条件均值平方求和，[轮廓处停止](tiling.md#在轮廓处停止)的温度算法直接只给 $\alpha<1/2$。

## 固定一个点集

仍用[周长估计](perimeter.md#结论)的全格 $B,P,V,A,D,R(t)$，$0<\beta\le\beta_c$，容许任意有限中性表 $p$。独立抽带 $p$ 的有向 Taylor 图和真空有向 Taylor 图，按各无向底边记录二者的合计箭头数 $M$。记 $I,I'$ 为两份在 $B$ 的净数，给定 $M$ 后 $S=I+I'$ 的概率质量记为 $q_M(k)$，$k\in\mathbb Z$。记 $\pi(M)$ 为 $B$ 上总重数的奇偶。以下 $L^2$ 在 $M$ 上取。以 $\nu,\gamma$ 为上页的指数，$D_*=D+e^{-P^\gamma}$，则
$$
 \boxed{\begin{aligned}
 \left\|\sup_k\left|q_M(k)
       -\frac{1+(-1)^{k+\pi(M)}}{\sqrt{4\pi V}}e^{-k^2/(4V)}
                                           \right|\right\|_2
       &\le C P^{-1/2}\left(P^{-\nu/4}+\sqrt{D_*/P}\right),\\
 \left\|\sup_k |q_M(k)-q_M(-k)|\right\|_2
       &\le C P^{-1}\sqrt{D_*}.
 \end{aligned}}                                                     \tag{1}
$$
因此在 $D=o(P)$ 时，除给出的奇偶外，中心尺度上只有趋零的相对误差。

为证，先取有限自由盒。给定 $M$，$I+I'$ 和 $I-I'$ 条件独立同律，见[两列定向](../erosion/phase.md#两列定向和共同记录)。记 $\Phi_M(t)$ 为前者在此条件下的特征函数，另记 $B_p(t)=\mathbb E_p e^{\mathrm i t I}$。于是
$$
 \mathbb E\Phi_M(t)=A(t)B_p(t),\qquad
 \mathbb E|\Phi_M(t)|^2=A(2t),\qquad
 \mathbb E(\Im \Phi_M(t))^2= R(2t)/2 .
$$
这里前两式分别取和与两列之差，末式用正弦乘积。故
$$
 \begin{aligned}
    \mathbb E|\Phi_M(t)-A(t)^2|^2
      &=A(2t)-A(t)^4+2 A(t)^3 R(t).
 \end{aligned}                                                       \tag{2}
$$
在无限体积，两项二次范数的等号皆可换成上界。事实上先给定任意有限部分的 $M$，Jensen 只降低二次范数。固定测试的条件分布由合计重数与两份净数的离散联合律得到，故可在这一不等式先取自由极限。再用鞅收敛取全部 $M$。此处没有假定全格两列的条件独立。

对 $|t|\le\pi/2$ 代入上页 (1)，
$$
 \begin{aligned}
   \|\Phi_M(t)-e^{-Vt^2}\|_2
      &\le C\left(\sqrt P |t|^{1+\nu/2}+\sqrt{D_*}|t|\right)e^{-cPt^2},\\
   \|\Im\Phi_M(t)\|_2
      &\le C\sqrt{D_*}\,|t| e^{-cPt^2}.
 \end{aligned}
$$
第一行用 $A(2t)-A(t)^4\le CP|t|^{2+\nu}e^{-cPt^2}$，以及 $|A(t)^2-e^{-Vt^2}|\le CP|t|^{2+\nu}e^{-cPt^2}$，后者多出的幂由高斯尾吸收。因为 $S\equiv\pi(M)\pmod 2$，在允许的奇偶上作 Fourier 反演只需积分 $[-\pi/2,\pi/2]$ 并将系数加倍。上确界可先放进积分，再用 Minkowski。正态核的积分尾仍为指数小量。对反号差只需虚部，即证 (1)。

## 以周长支付高斯尾

给出一个不需 $D$ 很小的截断。令 $G_p$ 是全格该荷表的 Fourier 矩。对任意 $h\ge1$，
$$
       \Pr(|S|\ge h\sqrt P)
                   \le \frac{C}{G_p}(2+P)^C e^{-h+\|p\|_1/\sqrt P}.                \tag{3}
$$
取实边表 $w$ 在 $B$ 的入面边为一，在其它位置为零。存在取值在 $[0,1]$ 的有限支撑实势 $\psi$，使 $w+\nabla\psi$ 在全部入面边为零，且
$$
      \|w+\nabla\psi\|_\infty\le1,\qquad
      \|w+\nabla\psi\|_2^2\le CP\log(2+P).
$$
约定梯度为起点值减终点值。势在左半为零，在右半第一层为 $b=\mathbf1_B$。对 $l=1,2,4,\ldots,2^j$，其中 $P\le2^j<2P$，在右半第 $l$ 层用 $b_l=b*\mathbf1_{[0,l)^2}/l^2$，之间逐层线性插值。再在 $2^j$ 层宽度内降至零。每个横向一阶差分的 $\ell^1$ 范数不大于 $P$，上确界不大于 $1/l$。用[跨过边界的计数](perimeter.md#真空二阶矩的局部近似)，$\|b_l-b\|_2^2\le CPl$。故相邻两二进层之间，横向、法向平方费用各至多 $CP$。末段用 $\|b_{2^j}\|_2^2\le |B|\le P^2$ 即可，后者由有点的每行和每列各有两道边界得到。

对单份净数，给任一实边表 $a$ 满足 $\|a\|_\infty\le1$。用纯虚相位逐角取模，得
$$
             \mathbb E_p e^{a\cdot n}
                       \le G_p^{-1} e^{C\|a\|_2^2}.
$$
以 $a=\pm (w+\nabla\psi)/\sqrt P$ 分别用于两份图，即得 (3)，其中梯度给出 $p\cdot\psi$ 的确定代价。对下文只用的单偶极可将这部分直接吸入常数。有限盒中只需放下 $\psi$ 的支撑，再传极限。

## 中间温带内任意次线性幂的孔径

假定 $\beta_\chi<\beta_c$，在该开区间取几乎处处的 $\beta$。设 $R$ 为充分大的二进半径，$p=0-4R e_1$ 表示单偶极。选择层号 $s$ 在 $R,\ldots,2R$ 上均匀。在层 $s-1$ 到 $s$ 的入面边上取互不交的确定点集 $B$，均在 $Q_{R^a}$ 内，其中 $a>1$ 固定。可随 $s$ 改变点集，或在抽图前独立随机化。假定
$$
       |B|\le C L^2,\qquad cL\le P_B\le CL,\qquad
       L=\lfloor R^\alpha\rfloor,\qquad 0<\alpha<1.
$$
特别可取[扰动方格](tiling.md#独立铺格与局部点数)中完整落入窗内的所有格子。以 $q_{M,B}$ 表示每格用同一个 $M$ 所得的条件律，写 $\check q(k)=q(-k)$。则
$$
 \boxed{\qquad
     \mathbb E_{s,M}\sum_B
            \|q_{M,B}-\check q_{M,B}\|_{\rm TV}^2
        \le C_\beta \frac{L}{R}\log^C(2R)=o(1).
            \qquad}                                                 \tag{4}
$$
由[二点倒数和](../../../ising-to-o-n/work/infrared/inverse.md)有 $G_p^{-1}\le C_\beta R^{3/2}$。故依 (3) 截在 $C_a\sqrt{P_B}\log R$，总变差尾项的平方期望小于 $R^{-4a-10}$。在截断内用 (1) 第二行，
$$
     \mathbb E_M\|q_{M,B}-\check q_{M,B}\|_{\rm TV}^2
       \le C\log^2 R\,D_B/P_B+O(R^{-4a-8}).
$$
这里 $D_B$ 是该格带荷净数二阶矩增量。不同格、不同层边表支撑不交，每个边表平方范数至多 $CL^2$。由[净流二阶矩增量的正性](../erosion/matrix.md#任意多份荷移动)及[逐对温度预算](direction.md#结论)在 $Q_{2R^a}$ 内的估计，所有 $D_B$ 相加再对层号取平均至多 $C_\beta L^2\log^C R/R$。具体地，单边净数平方增量按[两列支数截断](../fidelity/cut.md#与温度导数的关系)至多是 $K$ 倍的对数温度响应加 $Ce^{-K}$，取 $K\asymp_a\log R$ 即可。代入即得 (4)。

(4) 中每格的总变差允许对给定 $M$ 选该格净数的任意有界测试，未给出整组净数的联合分布与其反号的接近。在完整有限截面上，若两源分居两边，所有格子的净数之和恒为一，联合律与整体反号必然互奇。
