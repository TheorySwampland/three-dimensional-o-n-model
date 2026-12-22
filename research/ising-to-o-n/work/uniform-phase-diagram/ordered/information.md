# 增长盒中的弱场信息

仍在[纵向二点 (1)](tail.md)的三维有序点，$2\le N<\infty$。用 $D_R$ 表示边长 $R\ge1$ 的格立方体，$P_{R,h}$ 为齐次场态 $\nu_h$ 在该盒的全部自旋边缘，$P_{R,0}$ 取沿同轴的纯态。记 $S=h^{-1/2}$。以下为研究推导，待复核。

写 $I_R(h)$ 为 $P_{R,h}$ 对 $h$ 的 Fisher 信息。则对小的 $h>0$，
$$
 \boxed{\qquad
     \sqrt{I_R(h)}\le C
       \begin{cases}
           R^{1/2} S^{3/2},& R\le S,\\
           R^{3/2} S^{1/2},& R\ge S .
       \end{cases}
       \qquad}                                                       \tag{1}
$$
特别当 $0\le h_1\le h_2\le R^{-2}$ 且 $h_2$ 充分小时，
$$
 \begin{aligned}
     d_{\rm TV}(P_{R,h_1},P_{R,h_2})
        &\le \left\|\sqrt{dP_{R,h_1}}-\sqrt{dP_{R,h_2}}\right\|_2\\
        &\le C\big((R^2h_2)^{1/4}-(R^2h_1)^{1/4}\big).
 \end{aligned}                                                       \tag{2}
$$
这里总变差为事件概率之差的上确界。若 $h\downarrow0$ 且 $R/S\to\infty$，
$$
         I_R(h)\sim |D_R| M'(h)
            \sim |D_R| S\,(N-1)\lambda^{3/2}/(16\pi).              \tag{3}
$$
(2) 控制同一盒中的所有测试，容许测试的复杂度随 $R$ 任意增长。[固定窗的密度展开](response.md)在固定支撑下更精确。

## 一　远端响应

给定 $R$ 和有界实测试 $F$，固定 $h>0$ 有
$$
     \partial_h\nu_h F=\sum_x\operatorname{Cov}_h(F,T_x).             \tag{4}
$$
在有限环面先作此式。任一正场内紧区间，两固定窗的互信息由它们相邻层间的横向二点之和乘常数上控。具体地，用[条件密度交比 (3)](../../continuity/noisy-path.md#两个点的条件密度)和互信息链式法则，给定的其它点及两端点按真实边缘平均后，剩余 $K^\circ$ 由[避开已给集合的路径式](../../continuity/predict-ward.md#一任意共同的观测集)上控为原横向二点。故用[正场指数界 (2)](../../ising-ii/positive.md#加权旋转)和 Pinsker 即有可和的指数尾，允许此处常数依赖 $R$。局部边缘按[居中收敛](../../ising-ii/positive.md#居中局部极限)及一次固定窗更新在总变差下收敛，对随场收敛的序列亦然。由此可先积分再传极限，且右边在正场连续。用更新核作为光滑外层测试并计入它的显式导数，同样得到相对球面乘积先验的正密度可在一致范数下微分。

设 $\sigma_F^2=\operatorname{Var}_{\nu_h} F$。对到盒的最大范数距离 $d\ge4$ 的点 $x$，在空隙中间作轴向反射 Cauchy，给
$$
   |\operatorname{Cov}_h(F,T_x)|
       \le C \sigma_F
            \min(1,\sqrt{R/d})\, d^{-1}\exp[-c\log^2(2+d/S)] .
                                                                    \tag{5}
$$
事实上中心化 $F$ 与自身镜像的交矩由[最大相关 (8)](../../continuity/maximal.md#从大盒方差到两块)上控为 $C\sigma_F^2\min(1,R/d)$，另一边的反射平方是[纵向二点 (1)](tail.md)。

## 二　合并

盒内及距盒不足 $4R$ 的项先求和。$R\le S$ 时由[纵向窗 (1)](window.md)，此部分绝对值至多 $C R^2\sigma_F$。$R\ge S$ 时用 $\sum_x|L_h(x)|\le C S$，得 $C R^{3/2}S^{1/2}\sigma_F$。其余用 (5) 求和，每个二次幂距离壳 $d$ 至多付
$$
              C\sigma_F R^{1/2}d^{3/2}\exp[-c\log^2(2+d/S)] .
$$
总和至多 $C\sigma_F R^{1/2} S^{3/2}$。于是 (4) 除以 $\sigma_F$ 取上确界得 (1)，因为该上确界是对数密度导数的二阶范数。积分平方根密度导数即得 (2)，零场端先固定盒再撤场。

对于 (3)，对数密度导数与 $\sum_{x\in D_R}(T_x-M(h))$ 的二阶距离可按同一对偶式只估计盒外的项。厚度 $\delta R$ 的外层用绝对行和得 $C(\delta R^3 S)^{1/2}$，$\delta>0$ 固定小。再远用 (5) 分壳得 $o_\delta(R^{3/2}S^{1/2})$，因为 $R/S\to\infty$。送 $\delta\downarrow0$ 得所需近似。盒内方差除以体积为
$$
     \sum_x L_h(x)\prod_{j=1}^3 (1-|x_j|/R)_+
                         = M'(h)+O(S^2/R) .
$$
等号用 (4) 及[一阶绝对矩界](tail.md)，再用[纵向系数 (1)](coefficient.md)即得 (3)。
