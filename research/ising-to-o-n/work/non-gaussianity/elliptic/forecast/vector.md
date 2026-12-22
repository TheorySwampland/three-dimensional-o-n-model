# 一次读出一个位置的所有横色

**研究推导，待复核。** 用[逐点三角方程](triangle.md)的固定有限连通图、$f>0$、$N\ge3$。本页留 $X,Z$ 两个实轴，$Y_i$ 是其余 $k=N-2$ 轴组成的向量，均带 $\sqrt2$。取任意预定的点次序。把同一位置的 $k$ 个数作为**一批**读出，这一点的系数可用这批全部横色，在该点上为梯度。用于[预测矩阵](rank.md)时，$k\ge2$ 能同时比较沿当前磁化的方向和垂直于它的方向。

## 结论

仍记 $p$ 为整个 $Y$ 的密度，$r,Q,C,I,V$ 如[空间平方](../space.md)，条件均值现在给定全部 $Y$，剩余两轴的条件图是零场 XY。记 $q_i=1-|Y_i|^2/2$。存在 $c_i\in\mathbb R^k$，只看读到 $i$ 时的前缀，在 $Y_i$ 上有对称弱导数矩阵 $D_i c_i$。写
$$
 \begin{aligned}
     \ell_i&=f_i+\operatorname{div}_i c_i
                      +\sum_j K_{ij}(c_i-c_j)\cdot Y_j,\\
     m&=r^\top\ell-\sum_i f_i c_i\cdot Y_i,\qquad
     \mathcal E(c)=\sum_i f_i r_i|c_i|^2+
                  \sum_{i<j}K_{ij}Q_{ij}|c_i-c_j|^2 .
 \end{aligned}
$$
则 $m=V_0$ 几乎处处，并且
$$
      \boxed{\quad
        \mathbb E\left[\ell^\top C\ell+\mathcal E(c)
                           +\sum_i I_i\|D_i c_i\|_{\rm HS}^2\right]
                                  =\delta .\quad}                  \tag{1}
$$
对光滑真实横色测试 $H$ 有
$\operatorname{Cov}(M^2,H)=\mathbb E\sum_i r_i c_i\cdot\nabla_i H$。以下不需要三角场在较早位置上的导数存在。

## 光滑三角场

先令系数在所有已读变量上光滑，在本点是梯度。在[两个旋转参数的积分](../space.md#两个独立的旋转参数)中将点质量变量换成每点 $k$ 维，位移向量是 $c_i(uX_i+vZ_i)$，$A_i=f_i+\operatorname{div}_i c_i$。按 $k$ 个坐标分别作分部积分，交叉项为
$$
     \sum_{ij}Q_{ij}\operatorname{tr}(D_i c_j\,D_j c_i).
$$
在给定点质量的位置变量后，对每点将 $uX+vZ$ 方向与 $c_i$ 指向的横轴作原证明的平面旋转，角参数的正切为 $|c_i|\sqrt{u^2+v^2}$。$c_i=0$ 时取恒等变换。旧横色变为 $Y_i+c_i(uX_i+vZ_i)$ 加不含 $uv$ 的二阶项，旧 $X_i$ 变为
$X_i-u c_i\cdot Y_i-\tfrac12|c_i|^2(u^2X_i+uvZ_i)$ 加三阶余项，$Z$ 同理。故 $K_{ij}\sigma_i\cdot\sigma_j$ 的混合系数为
$-\tfrac12K_{ij}|c_i-c_j|^2(X_i Z_j+Z_i X_j)$。余下计算不变。三角性使 $i\ne j$ 的交叉项为零，本点梯度使对角项为平方。因此对任意这些场，(1) 左侧恰为 $\delta+\mathbb E(m-V_0)^2$。其一次式为
$$
                m=V+p^{-1}\sum_i\operatorname{div}_i(p r_i c_i).
                                                                    \tag{2}
$$
若将初始扰动源 $f$ 改为零但保留 $M,P$ 两个磁窗，则右侧的平方公式变为
$$
   \mathbb E(\mathscr D c)^2
         =\mathbb E\left[(\ell-f)^\top C(\ell-f)+\mathcal E(c)
                         +\sum_i I_i\|D_i c_i\|_{\rm HS}^2\right],
             \qquad \mathscr D c=m-V .
                                                                    \tag{3}
$$
这也可直接把 $c$ 换为 $t c$ 再取原式的二次系数。

## 单个球内的多项式值域

当前点为 $i$，固定过去，$y=Y_i$ 落在半径 $\sqrt2$ 的 $k$ 维球。因为只留下两个角变量，先验边缘是均匀体积。条件密度记为 $w(y)$，有
$$
                w(y)\bar r_i(y)=q(y)\,u(y),\qquad
              q(y)=1-|y|^2/2,\quad
     \bar r_i=\mathbb E[r_i\mid\text{过去},Y_i].
$$
$u,w$ 在闭球上光滑严格正，亦光滑依赖过去。由角展开各点只出现偶次幂，$r_i$ 至少带一份 $q_i$，自配 $f_i X_i^2$ 给严格下界。考虑
$$
                 \mathcal A\phi=w^{-1}\operatorname{div}
                                      (q\,u\nabla\phi).
$$
对所有多项式的像在 $L^2(w)$ 的均值零部分稠密。

确实令 $\mathcal A_0=\operatorname{div}(q\nabla)$。按次数递增的多项式空间在 $\mathcal A_0$ 下不变，球面上 $q=0$ 保证对称。每个新增正交层选一组 $-\mathcal A_0$ 的实正交本征多项式，拼成通常 $L^2$ 的完备正交系。零本征空间恰为常数，由积分 $\int q|\nabla\phi|^2$ 即得。若 $h\in L^2(w)$ 与上述 $\mathcal A$ 的像正交，则
$$
       \left|\int h u\,\mathcal A_0\phi\right|
          =\left|\int h q\nabla u\cdot\nabla\phi\right|
          \lesssim_h\left(\int q|\nabla\phi|^2\right)^{1/2}.
$$
在有限组本征多项式上取最优系数，得 $h u$ 的本征系数按本征值加权的平方和有限。故 $h u$ 可在 $L^2$ 加 $\int q|\nabla\cdot|^2$ 的范数下用多项式逼近。乘 $1/u$ 后 $h$ 也可这样逼近，因为闭球上的光滑函数可连同一阶导数用多项式一致逼近。对这些多项式按一次分部积分延拓原正交式，取 $h$ 自身，得 $\int q u |\nabla h|^2=0$。球内部连通，所以 $h$ 为常数。

## 顺序求解及取极限

若在前缀 $A$ 已选系数，记 $m_A=V+\sum_{i\in A}p^{-1}\operatorname{div}_i(p r_i c_i)$。下一个 $j$ 选 $c_j=\nabla\phi$，在给定过去和 $Y_j$ 的 $m_A$ 条件均值上增加的恰是 $\mathcal A\phi$。让它抵消新见 $Y_j$ 所引起的均值变化。可在每份固定的有限次数多项式空间去掉常数后用最小二乘解。Gram 矩阵处处正定，解光滑依赖过去。次数增加时条件误差平方趋零，且不超过取零解的误差。故可依次选择次数，使投影到各已读前缀的均值增量在二阶范数任意小。到全部读完得到光滑三角场序列，$m\to V_0$ 于二阶均方。

对序列的差用 (3)，$c_i$ 在带权 $f_i r_i$、本点导数在带权 $I_i$ 的二阶空间为 Cauchy 列。固定有限图上 $r_i\gtrsim_{\rm graph} q_i$，$I_i\gtrsim_{\rm graph}q_i^2$，用自配即可。再用闭球的初等估计
$$
       \int |h|^2\lesssim_k
                   \int(q |h|^2+q^2|\nabla h|^2).
$$
证明可对 $\operatorname{div}(yq)$ 与 $h^2$ 分部积分，得
$\int |y|^2 h^2\le k\int q h^2+2\int |h q y\cdot\nabla h|$，用 Cauchy 吸收。因固定图密度在闭域有上下界，$c_i$ 也在通常二阶空间收敛。由此可把 $m_A$ 传到任意前缀，因 $r_i\lesssim_{\rm graph}q_i$。同样 $C_{ii}\le r_i^2$，故 $\ell^\top C\ell$ 也可传到极限。弱导数和本点对称性在内区直接保留。完成 (1)、(2) 的证明。
