# 径向四点亏损的开路径删标恒等式

## 一条路径和两项响应

用[积和式余子式](cubic/minor.md)的记号。$A$ 是实对称正定逆 $M$ 矩阵，指标集 $I$ 有限，$\alpha>0$。记 $p_K=\operatorname{per}_\alpha A_{KK}$，$M_K=\nabla\log p_K$，先对有向矩阵元求导，再取对称值。需要时用零将 $M_K$ 扩展回 $I$。对任意两个实向量 $U,V$ 定义
$$
 a_K=U^{\mathsf T}M_K U,\qquad b_K=U^{\mathsf T} M_K V,
 \qquad
 Q_K(U)=\frac{(M_KU)(M_KU)^{\mathsf T}}\alpha-D_{UU^{\mathsf T}}M_K .
$$
方向导数也只作用在 $K$ 的主子矩阵上。对 $K$ 中的有向简单路径 $\gamma:i\to j$，包括 $i=j$ 时的单点路径，记
$$
       \mu_K(\gamma)=\alpha\frac{p_{K\setminus\gamma}}{p_K}
                                      \prod_{xy\in\gamma}A_{xy}.
$$
乘积只取路径上相继的有向边，删去的是沿途全部顶点，$p_\varnothing=1$。置 $\Delta_\gamma f=f_K-f_{K\setminus\gamma}$。则
$$
 \boxed{\quad
 \alpha V^{\mathsf T}Q_K(U)V
   =\sum_{\gamma:i\to j}\mu_K(\gamma)V_i
          \left(U_j\,\Delta_\gamma b+\alpha V_j\,\Delta_\gamma a\right).
 \quad}                                                              \tag{1}
$$
式中对 $i,j\in K$ 也求和。各次降阶保留同一 $U,V$ 的限制，无须重新求解方向。若 $A^{-1}U,A^{-1}V\ge0$，则对每个主子矩阵，限制后的向量仍满足相应的超调和条件，因为精度矩阵的 Schur 消元有非负回归系数。

**证明。** 从置换中删去一条 $j\to i$ 的标记弧，其余部分分为有向路径和余下的独立置换，故 $M_K(i,j)=\sum_{\gamma:i\to j}\mu_K(\gamma)$。求 $V^{\mathsf T}D_{UU^{\mathsf T}}M_K V$ 时，余置换配分比的导数贡献 $-\sum_\gamma\mu_K(\gamma)V_i V_j\Delta_\gamma a$。若导数作用在路径上的 $x\to y$，在该处将路径剪成 $\rho:i\to x$ 和 $\sigma:y\to j$，得到
$$
 \alpha^{-1}\mu_K(\rho)\mu_{K\setminus\rho}(\sigma)V_i U_x U_y V_j .
$$
所有不交的两条有向路径各出现一次，包括原来 $A_{xy}=0$ 的情形，应直接对路径乘积求导。对后一路求和给 $b_{K\setminus\rho}$。再由 $b_K=\sum_\rho\mu_K(\rho)V_i U_x$ 得 (1)。

## 变为逐步消元

设 $\rho:i\to x$ 为任意简单路径，$S=K\setminus(\rho\setminus\{x\})$，$\nabla_x f(S)=f_S-f_{S\setminus\{x\}}$。若 $f$ 定义在所有子集上，沿 $\gamma$ 依次删去顶点即可写出 $\Delta_\gamma f$ 的望远镜和。对首段固定为 $\rho$ 的路径求和，续段从 $x$ 出发，可为空步。由两个配分比的乘积，
$$
   \mu_K(\gamma)=\mu_K(\rho)\mu_S(\text{续段})/M_S(x,x).
$$
于是
$$
 \alpha V^{\mathsf T}Q_K(U)V
 =\sum_{\rho:i\to x}\frac{\mu_K(\rho)V_i}{M_S(x,x)}
    \left[(M_SU)_x\nabla_x b(S)+\alpha(M_SV)_x\nabla_x a(S)\right].
                                                                        \tag{2}
$$
这给出一个充分条件。对所有相应的 $S,x$ 只需中括号非负，不必分别要求两个差非负。

## 同一分量数的正关联蕴含锐上界

现在取整数 $N=2\alpha\ge2$，假定该分量数的一切有限零场球面铁磁图上点积两两非负相关。只假定正强度测量键即可，零强度由补边后取极限得到。则对一切 $A,K$ 和满足 $A^{-1}U,A^{-1}V\ge0$ 的向量，
$$
                   V^{\mathsf T}Q_K(U)V\ge0 .                         \tag{3}
$$
特别在所有这样的球面图上，无须另一个分量数的正关联，就有
$$
 0\le\operatorname{Cov}(|S|^2,|T|^2)
                       \le\frac{2}{N}\langle S\cdot T\rangle^2 ,
       \qquad S=\sum u_i s_i,\ T=\sum v_i s_i,\quad u,v\ge0.            \tag{4}
$$

确实，取协方差 $A$ 的 $N$ 列独立中心高斯，行向量记 $X_i$，令 $\mathbb E_K$ 表示以 $\prod_{i\in K}|X_i|^2$ 重权后的期望。置 $u=A^{-1}U,v=A^{-1}V$，$X_u=\sum u_i X_i$。由[余子式微分](cubic/minor.md#抵消自由高斯项)，
$$
 \tfrac12\mathbb E_K(X_u\cdot X_v)=\alpha u^{\mathsf T}Av+b_K .
$$
当 $x\in S$ 时有
$$
 \nabla_x b(S)
    =\frac{\operatorname{Cov}_{S\setminus\{x\}}(X_u\cdot X_v,|X_x|^2)}
                   {2\mathbb E_{S\setminus\{x\}}|X_x|^2}\ge0 .        \tag{5}
$$
非负性由[半径的格条件](../continuity/permanent.md#从键到半径再到矩)给出。给定各行长度，方向为同一 $N$ 的球面铁磁图。$X_u\cdot X_v$ 的条件均值是点积均值乘非负长度单项式的和，各项随每个长度不减，因为对边强的导数是所假定非负的两键协方差。长度的格条件在单点重权下保留。对 $a$ 取 $v=u$，故 (2) 每项非负，得 (3)。最后用[固定半径极限](cubic/minor.md#固定半径极限)即得 (4)。

只取普通的 $M_K\mathbf1$ 逐坐标检验不能代替 (5)。例如 $\alpha=1$，取
$$
      A=\begin{pmatrix}3&2&1\\2&2&1\\1&1&1\end{pmatrix}.
$$
精度矩阵的二次型是 $(x_1-x_2)^2+(x_2-x_3)^2+x_3^2$。删去第一个标记后，第二分量的 $(M_K\mathbf1)_2$ 从 $12/19$ 变为 $2/3$，反而增加。这里 $e_2$ 不满足超调和条件。

## 只需负部的单侧检验

固定 $N\ge2$，记 $g_{ij}=\langle C_{ij}\rangle$ 和
$Q_{ab;cd}=g_{ac}g_{bd}+g_{ad}g_{bc}$。在[定宽长条放大](amplification.md)的三个等价条件上，可以再加两项。

* 所有有限零场球面铁磁图的两条不交正强度真键均有
  $$
             [-\operatorname{Cov}(C_{ab},C_{cd})]_+\le C_N Q_{ab;cd}
  $$
  其中 $C_N$ 可以是任意仅依赖 $N$ 的有限常数。
* 在该文的每一张固定宽度、固定周期单元的三维最近邻长条上，仅要求负部比值满足
  $$
    \limsup_{k\to\infty}\left(
       \frac{[-\operatorname{Cov}(C_{ab},C_{cd})]_+}{Q_{ab;cd}}
                         \right)^{1/k}\le1 ,
  $$
  零分母时仍取比值零，$k$ 是重复单元数。两端测量真键的强度均可预先指定为同一任意正常数。

只须证明若径向锐绝对值界有严格违例，则在某一张这样的长条上负部比值指数增长。令该违例的两个窗口为 $S,T$，其模平方协方差为 $c$。当 $c<0$ 时，[转移式 (7)–(9)](amplification.md#端点确实读到第二个标量模)中次标量根与混合系数均负，取奇数 $k$ 即可。

设 $c>0$。此时锐上界有严格违例，故由 (4) 的逆否命题，存在某一张同一分量数的有限图，有两条点积负相关。由连续性可使两条测量键都为正强度。令 $U_-,V_-$ 各等于相应一条边的两端自旋之和，则
$$
                  \operatorname{Cov}(|U_-|^2,|V_-|^2)<0 .
$$
两条边可以共享端点。将这张图接到原放大构造中的左端块。该端块仍用原来两点的自旋和 $U$ 及它们的点积 $H_L$，新接线用 $\delta U\cdot U_-$。在这个扩大的端块内部，
$$
 \operatorname{Cov}_\delta(H_L,|V_-|^2)
   =\frac{\delta^2}{N}\operatorname{Var}_0(H_L)
                \operatorname{Cov}_0(|U_-|^2,|V_-|^2)+O(\delta^4)<0
$$
于充分小的固定 $\delta>0$ 成立。确实第一非零项从两块独立时的角平均得到，$|U|^2=2+2H_L$。

接着将扩大端块用 $\epsilon V_-\cdot S_1$ 接到第一份违例单元。于是原放大证明左端的 $l_1$ 仍以 $\epsilon^2 |S|^2$ 开始，系数变为 $\operatorname{Cov}_\delta(H_L,|V_-|^2)/(2N)<0$。右端的相应系数仍正，故原式 (8) 中的混合系数严格负。转移单元完全不变，次标量根为正，且原式 (7) 的严格谱隙仍成立。先固定 $\delta$，再固定充分小的 $\epsilon$，最后用[有限强度克隆实现](amplification.md#在三维定宽长条上实现)保留这些严格关系。式 (9) 即给出最终严格负的指数违例。

这证明负部检验的等价性。它没有无条件排除负号，也没有把固定宽度但任意边强的长条换成临界强度的实心立方盒。
