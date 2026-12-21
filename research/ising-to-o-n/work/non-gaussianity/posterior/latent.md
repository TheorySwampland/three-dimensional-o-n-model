# 从一份高斯场生成典型稀疏点的全部角度

取[真实稀疏钉扎](pin.md)的半径、模型和假设，包括 $X=X_R$，$N=R^3$，$X/\sqrt N\to\infty$ 和 $X_s/X\lesssim(s/R)^{3/2}$（$1\le s\le R$）。要求沿这一列归一磁场的所有子列极限为高斯。固定盒内按概率 $p_i\le T/X$ 独立抽中点集 $S$。本页给出只通过高斯场和条件独立的单点角度生成整个边缘的做法。不同点的平滑半径要按实际间距选取。

## 生成法

1. 取一份中心圆复高斯场 $\Phi$，全格协方差为原始自旋的点积核 $G$。对于 $i\in S$，令 $d_i$ 为距其余抽中点的最大范数距离的最小值，上截在 $R$，单点集取 $R$。取 $r_i=\max(1,\lfloor d_i^\alpha/10\rfloor)$，其中 $\alpha<1$ 充分接近一。令
   $$
              \xi_i=\sum_x f_{r_i}(x)\Phi_{i+x}
   $$
   为下文的固定线性平均，可有负系数。
2. 给定这些复数，各点独立按相对于 Haar 概率的密度
   $$
              \frac{\exp(2\Re(\bar z_i\xi_i))}{I_0(2|\xi_i|)}
                                                                    \tag{1}
   $$
   取圆周自旋。

记所得角度律为 $Q_S^{\rm G}$，原始临界自旋在 $S$ 上的边缘为 $P_S$。有
$$
                  \boxed{\qquad
          \mathbb E_S\|P_S-Q_S^{\rm G}\|_{\rm TV}\to0 .
                           \qquad}                                  \tag{2}
$$
这里用于生成的高斯场独立于抽签。结论比较所有抽中点的联合分布，不能用来条件模拟已经给定的某份真实格点配置。

## 高斯协方差的局部平滑

由[严格幂上界](../../large-charge/magneticpower.md)，有固定 $\epsilon>0$ 使 $G(x)\le C(1+|x|_\infty)^{-1-\epsilon}$。取
$$
                (1+\epsilon)^{-1}<\alpha<1,\qquad
                k(1-\alpha)>1/2
$$
其中 $k$ 为正整数。$f_r$ 支在 $Q_r$，总和为一，所有一至 $k-1$ 次单项矩为零，且 $\sup_x |f_r(x)|\le C_k r^{-3}$。可先在足够大的 $Q_r$ 上用 $x/r$ 的有限个单项式作 Gram 矩阵，以 $r^{-3}$ 为求和权。矩阵收敛到正定的立方体 Gram 矩阵。解出在零点评价的表示多项式，乘 $r^{-3}$ 即可。其余有限个 $r$ 用原点单位质量。

写 $F=\mathbb E[\xi\xi^*]$，$D=\operatorname{diag}F$，$V=(G_{ij}\mathbf1_{i\ne j})_{i,j\in S}$。则
$$
                 \sum_{i\in S} D_{ii}^3=o_{\mathbb P}(1),
                 \qquad \|F-D-V\|_{\rm HS}=o_{\mathbb P}(1).          \tag{3}
$$
两式的概率均对 $S$ 取。第一项由 $D_{ii}\lesssim r_i^{-1-\epsilon}$，令 $u=3\alpha(1+\epsilon)>3$，有
$$
   \mathbb E\sum_{i\in S} d_i^{-u}
       \le \sum_i p_i R^{-u}
          +\sum_{i\ne j}p_i p_j |i-j|_\infty^{-u}
       \le C(N R^{-u}/X + N/X^2)\to0 .
$$

对第二项，令 $s=|i-j|_\infty$。在最大分离方向作正转移，[联合谱锥](../../ward/flux/cone.md)给出 $G$ 在距此位移 $s/4$ 内的光滑插值，其 $k$ 阶偏导至多 $C_k s^{-1-k}$。事实上写成 $e^{-tE+\mathrm i p\cdot y}$ 的谱积分，$\|p\|_\infty\le C E$，求导的 $E^k$ 由 $s/4$ 步转移支付，剩下一段长度至少 $s/2$ 的转移用轴向红外上界。由消矩条件和 Taylor 公式，$|F_{ij}-G_{ij}|\le C_k s^{-1-k(1-\alpha)}$，有限个小 $s$ 调整常数。该包络平方可和，故非对角误差平方和的期望为 $O(N/X^2)$。

## 抽样后取逆和取逆后抽样

记 $P=\operatorname{diag}(p_i)$，$K=(I+GP)^{-1}G$，$W=(K_{ij}\mathbf1_{i\ne j})_{i,j\in S}$。有
$$
       \|(I+V)W-V\|_{\rm HS}=o_{\mathbb P}(1),\qquad
                            \|V\|_{\rm op}=O_{\mathbb P}(1).          \tag{4}
$$
第二项可直接用[随机迹证明](subgraph.md#随机矩阵的迹)，将其中 $K_1$ 换成 $G$，只需四次迹的有界性。核 $G$ 满足该证明使用的全部行和上界，$P^{1/2}G P^{1/2}$ 本身具有有界的 Schatten 三范数。

第一项在 $i\ne j$、给定两点已抽中的条件下，其对应矩阵元为
$$
       K_{ij}-G_{ij}+\sum_{u\in S\setminus\{i,j\}} G_{iu}K_{uj}.
$$
由 $K+GPK=G$，均值绝对值至多 $C/X$，其平方求和平均至多 $C N^2/X^4=o(1)$。再以 $\zeta=(X/N)\log(2R)$，按[行的二次和与四次和](likelihood.md#线性预测的四次和)，方差的求和平均至多
$$
             \sum_{i,j,u}p_i p_j p_u G_{iu}^2 K_{uj}^2
                      \le C(N/X)\zeta^2=o(1).
$$
对角项 $\sum_{u\in S\setminus i}G_{iu}K_{ui}$ 同理，均值为 $O(\zeta)$，方差的求和平均为 $O(N/X^2)$。证得 (4)。

令 $K'=F(I+F)^{-1}$，$D'=\operatorname{diag}K'$，$W'=K'-D'$。则
$$
                          \|W'-W\|_{\rm HS}=o_{\mathbb P}(1).         \tag{5}
$$
事实上[四次行和](fluctuation.md#对数似然)给 $\sum_i(\sum_j W_{ij}^2)^2=o_{\mathbb P}(1)$，且 $\|W\|$ 以趋一概率小于固定 $\rho<1$。因此由 (3) 和 Cauchy–Schwarz 得 $\|D W\|_{\rm HS}=o_{\mathbb P}(1)$。代入 (4) 得
$(I+F)W-F=-D+o_{\rm HS}(1)$，误差依概率计。左乘 $(I+F)^{-1}=I-K'$，且
$\|K'D\|_{\rm HS}^2\le \sum_i D_{ii}^3$ 因 $(K')^2\le F$，便得 $W-K'=-D+o_{\rm HS}(1)$。去掉对角证明 (5)，同时给出 $\|D-D'\|_{\rm HS}=o_{\mathbb P}(1)$。

[双边行列式比较 (2)](fluctuation.md)可用于 $W,W'$ 及其平均。由 (5)，三者的算子范数以趋一概率均不超过某个 $\rho'<1$，行二范数的四次和都趋零。因此对应的对数配分均等于负对数行列式加 $o_{\mathbb P}(1)$。沿两矩阵之间的线段，负对数行列式的二阶导数至多 $(1-\rho')^{-2}\|W-W'\|_{\rm HS}^2$。以中点配分除以两端配分的几何平均，即两角度律的 Hellinger 亲和度，得到它趋于一。因此两份 Gibbs 律的总变差依概率趋零。由[有效二体作用](subgraph.md)，只需生成矩阵 $W'$ 的角度律。

## 平移后的单点密度

设 $\Gamma_F$ 为中心圆复高斯律，协方差 $F$。在这份律上先乘
$$
     e^{-U(\xi)},\qquad
             U(\xi)=\sum_i\big(|\xi_i|^2-\log I_0(2|\xi_i|)\big)
$$
并归一化，再依 (1) 取样，就恰好生成 $W'$ 的角度律。因为单点分母抵消，按高斯积分剩下 $\det(I+F)^{-1}\exp(z^* K' z)$，而 $D'$ 的对角贡献是常数。这里允许 $F$ 有零特征值。下面证明这一步倾斜可略去。

按 $\log I_0(2r)=r^2-r^4/4+O(r^6)$，有
$$
      \mathbb E_{\Gamma_F} U
         =\tfrac12\sum_i D_{ii}^2+O\!\left(\sum_i D_{ii}^3\right).
$$
从上面的精确积分和 $W'$ 的配分得
$$
 \begin{aligned}
 \log\mathbb E_{\Gamma_F} e^{-U}
   &=\operatorname{tr}D'-\log\det(I+F)-\log\det(I-W')
                                     +o_{\mathbb P}(1)\\
   &=\operatorname{tr}D'
      -\log\det\big(I+(D')^{1/2}(I+F)(D')^{1/2}\big)
                                     +o_{\mathbb P}(1).
 \end{aligned}
$$
记 $E=(D')^{1/2} F(D')^{1/2}$，$0\le D'\le D$。则
$$
 \operatorname{tr}E=\operatorname{tr}(D'D),\qquad
 \operatorname{tr}E^2\le\sum_i D_{ii}^2(F^2)_{ii}
                          \le\|F\|\sum_i D_{ii}^3 .
$$
又 $\operatorname{tr}(D'E)\le\sum_i D_{ii}^3$，$\operatorname{tr}(D'+E)^3\le(1+\|F\|)^3\sum_i D_{ii}^3$，而 $\|F\|=O_{\mathbb P}(1)$。行列式展开到二次得
$$
       \log\mathbb E_{\Gamma_F} e^{-U}
         =-\operatorname{tr}(D'D)+\tfrac12\operatorname{tr}(D')^2
                                   +o_{\mathbb P}(1)
         =-\tfrac12\operatorname{tr}D^2+o_{\mathbb P}(1).
$$
最后用 $\|D-D'\|_{\rm HS}=o_{\mathbb P}(1)$。故从 $\Gamma_F$ 到倾斜律的相对熵为 $o_{\mathbb P}(1)$。由 Pinsker 和数据处理即可去掉倾斜，证得 (2)。证明未要求 $\sum D_{ii}^2$ 一致有界。
