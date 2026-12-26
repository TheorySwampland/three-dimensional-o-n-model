# 用测地平方成本消去球面输运的奇异项

**研究推导，待复核。** 在真实长短柱中改用乘积球面上的测地距离平方成本。用适当的点权作散度分部，恰好恢复[对数成本的所有系数](../centerstep/sphere.md#结论)。这样[连续插值的四次余项 (1)](../centerstep/arc.md#真自旋连续插值后的四次余项)仍成立，其中所有奇异项 $S_i$ 都为零。以下结论针对新取的最优配对，不要求原对数成本的最优势光滑。

## 正则性与逐点微分

在两种共同段自旋律间，以
$$
                  \mathfrak c(x,y)=\frac12\sum_i r_i^2,\qquad
                 r_i=\arccos(x_i\cdot y_i)
$$
取最优配对。这里 $r_i$ 表夹角，以下把空间插值参数另记为 $\rho_i$。固定每张有限图，空间是有限多个单位圆球面的 Riemann 乘积。两边缘相对于体积元的密度光滑，且分别有严格正下界和有限上界，因为每份外接段只对有限多个紧空间上的光滑正权积分。由 Figalli、Kim 与 McCann 的[定理 5.1 及推论 5.2、5.3](https://ems.press/content/serial-article-files/31899#page=16)，此成本的最优映射避开各点的对径割迹，并且光滑。反向同样成立，所以两映射由几乎处处互逆及连续性全局互逆。这里不需要原文的正则性常数随体积一致。特别本段没有将这些结论用于对数成本。

用 $\phi(x)+\psi(y)\le\mathfrak c(x,y)$ 的对偶势。给定一对最优点，按[短弧平行标架](../centerstep/sphere.md#最优势和接触点)识别两端切空间。令 $e_i$ 是在 $x_i$ 处朝 $y_i$ 的单位切向，$\widehat e_i$ 是平移到 $y_i$ 后的切向。势的梯度为
$$
      \nabla_i\phi=-r_i e_i,\qquad
      \nabla_i\psi=r_i\widehat e_i.
$$
这两份右侧沿映射均光滑，故可作普通分部。成本两份纯 Hessian 都记为 $M$，混合 Hessian 记为 $-D$。两矩阵均逐点分块，沿短弧及垂直短弧的特征值分别为
$$
     M_{i,\parallel}=1,\quad M_{i,\perp}=r_i\cot r_i,\qquad
     D_{i,\parallel}=1,\quad D_{i,\perp}=r_i/\sin r_i .
$$
这由对 $r_i^2/2$ 求导，或直接在球面的测地极坐标中得到。角为零处取极限。置
$$
 U=D^{-1/2}(M-\nabla^2\phi)D^{-1/2},\qquad
 V=D^{-1/2}(M-\nabla^2\psi)D^{-1/2}.
$$
二阶接触式给 $\left(\begin{smallmatrix}U&-I\\-I&V\end{smallmatrix}\right)\succeq0$，故 $U,V\succ0$。对接触的一阶式求导得 $DT=D^{-1/2}UD^{1/2}$，再对反向求导得 $V=U^{-1}$。

## 分部权的抵消

仍用
$$
     t_i=\tan(r_i/2),\qquad m_i=(x_i+y_i)/2,\qquad
                  d_i=(y_i-x_i)/2 .
$$
对任意非负非降光滑权 $w(t)$，可先令其在零附近常值。两端分别取向量场
$$
           w(t_i)\frac{t_i}{r_i}\nabla_i\phi,\qquad
           w(t_i)\frac{t_i}{r_i}\nabla_i\psi .
$$
每个向量场只读自己端的势梯度，因为 $r_i$ 是该梯度的模长。散度与纯 Hessian 缩并时，矩阵 $W_i$ 的两种特征值为
$$
    W_{i,\parallel}=(w(t_i)+t_i w'(t_i))\frac{1+t_i^2}{2},
                   \qquad W_{i,\perp}=w(t_i)t_i/r_i .
$$
因此有两个精确恒等式，
$$
 \boxed{\quad
       W_iD_i=\frac{1+t_i^2}{2}
                    [w(t_i)I+t_i w'(t_i)e_i e_i^{\mathsf T}],\qquad
       \operatorname{Tr}[W_i(D_i-M_i)]=(N-2)w(t_i)t_i^2 .
           \quad}                                                   \tag{1}
$$
分别用 $t_i/\sin r_i=(1+t_i^2)/2$ 和 $(1-\cos r_i)/\sin r_i=t_i$。故在两份真实密度下相加分部，若单点对数密度的切向梯度为 $b_i^0,b_i^1$，就得到
$$
 \begin{split}
  &(N-2)\mathbb E\,w(t_i)t_i^2
   +\tfrac12\mathbb E\operatorname{Tr}
          [W_iD_i(U+U^{-1}-2I)_{ii}]\\
  &\qquad=\tfrac12\mathbb E\,w(t_i)t_i
                       (\widehat e_i\cdot b_i^1-e_i\cdot b_i^0).
 \end{split}                                                        \tag{2}
$$
这一式是等号。由 $|b_i^a|\le6\beta$，在 $t_i>6\beta/(N-2)$ 上取逐步截取的权，即得每点 $t_i\le6\beta/(N-2)$。所以在 $N\ge3$ 时，$D,D^{-1}$ 的界还只依赖 $\beta,N$。

置 $C=(U-I)(U+I)^{-1}$，$B=C^2(I-C^2)^{-1}$。由 (2) 用 $w=1$ 及 $w(t)=t^2$，在内部得到
$$
 \begin{aligned}
     \beta\sum_{j\sim i}\mathbb E(d_i\cdot d_j-t_i^2 m_i\cdot m_j)
       &=(N-2)\mathbb E t_i^2+
                        \mathbb E(1+t_i^2)\operatorname{Tr} B_{ii},\\
     \mathbb E[t_i^2(1+t_i^2)\operatorname{Tr} B_{ii}]
       &\le C_{\beta,N}\sum_{j\sim i}\mathbb E(t_i^4+t_j^4).
 \end{aligned}                                                       \tag{3}
$$
右侧用 $t_i e_i=d_i+t_i^2 m_i$ 及 $t_i\widehat e_i=d_i-t_i^2m_i$。实际端层也有 $\mathbb E\operatorname{Tr}B_{ii}\le C_{\beta,N}$。

## 交比

令 $\rho_i\in[-1,1]$，左端为一，右端为负一，$w_i=1-\rho_i^2$，
$\alpha_i=\sqrt{1+w_i t_i^2}$，
$$
       F_i=\alpha_i m_i-\rho_i d_i,\qquad
       G_i=\alpha_i m_i+\rho_i d_i .
$$
[两份插值的单射证明](../centerstep/arc.md#两份插值和行列式)只用各段弧长关于原夹角非降及成本关于夹角递增凸，故仍成立。其逐点微分的径横系数也不变。现在 $D$ 的每块虽不再是标量，却仍与这两种径横系数的矩阵交换，因此对 $DT$ 的相似变换仍可同时用在两份 Jacobian 内。[该文 (2)](../centerstep/arc.md#两份插值和行列式)逐字相同。交叉两图端权恰好互换，能量差仍是[该文 (5)](../centerstep/arc.md#权和真实能量)。

记 $P$ 为限制到 $w_i>0$ 各点全部切方向的投影。用 (3) 后，照[消去二阶贡献](../centerstep/arc.md#消去二阶贡献)得
$$
 \boxed{\quad
 q\le C_{\beta,N}\left[
      \sum_{ij\in E}(\rho_i-\rho_j)^2+
      \sum_{i:\,w_i>0\ \text{或相邻于该集}}\mathbb E t_i^4+
      \mathbb E\operatorname{Tr}\big(P\min(B^2,B)\big)
                     \right] .
       \quad}                                                       \tag{4}
$$
该结论适用于全部 $N\ge3$。仍缺对四次位移及谱余项的进一步估计。
