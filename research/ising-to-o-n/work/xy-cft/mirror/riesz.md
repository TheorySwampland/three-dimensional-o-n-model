# 单根磁矩的一次逆二点与球窗增益

**条件定理，研究推导待复核。** 取三维最近邻零场自由 XY 在 $\beta_\chi$ 的一个标度协变磁场极限 $\Phi$，二点为 $\delta_{ab}|x-y|^{-q}$，$1<q=2\Delta<2$，无接触项。下面给出只用同阶磁矩和一个显式逆二点矩阵的条件共形定理。每阶只测原点一根及其余标签在两倍窗口中的增益。阶数任意增长时所需的衰减幂不变。该增益估计尚待证明。

这里用同二点的辅助 Gaussian 空间作张量范数，**没有替换真实高阶磁矩**。与[有限矩 Gram 方程](gram.md)相比，张量的每一槽都必须与探针对应的一腿配对。$K\ge4$ 时 $K\Delta>2$ 就足以消去局部项，不需要另取空间镜奇。也无需真实报告、后验分隔、柱曲率或真场 Markov 性。

## 一个单位网格上的检验

固定坐标单位向量 $e$，记
$$
   v(x)=2(e\cdot x)x-|x|^2 e,\qquad
   L f=-\operatorname{div}(v f)+2\Delta(e\cdot x)f .
$$
取实、逐坐标偶、光滑紧支、在单位格再生仿射函数的[固定窗](../separated/laplace.md#一张有限的观测表) $\psi$，写 $\psi_j=\psi(\cdot-j)$，$j\in\mathbb Z^3$。定义
$$
  A_{ij}=A(i-j)=\delta_{ij}
     +\iint \psi_i(x)|x-y|^{-q}\psi_j(y)\,dxdy,\qquad
  a=\mathcal F_{\mathbb Z^3}^{-1}(1/\widehat A).                    \tag{1}
$$
取固定偶数 $K\ge4$ 及任意 $K$ 个实分量 $b_1,\ldots,b_K\in\{1,2\}$。记
$$
   W(f_1,\ldots,f_K)=
     \sum_{l=1}^K E\left[\Phi^{b_l}(L f_l)
                    \prod_{m\ne l}\Phi^{b_m}(f_m)\right],
       \qquad w(j_1,\ldots,j_K)=W(\psi_{j_1},\ldots,\psi_{j_K}).
$$
这是通常联合矩的一阶响应，标签允许重合。对 $\beta=(j_2,\ldots,j_K)$，只在第一槽取一次逆二点，
$$
                   U(\beta)=\sum_{j\in\mathbb Z^3} a(j)w(j,\beta).
                                                                        \tag{2}
$$
用 $B_M=\{j:|j|_\infty\le M\}$，$A_M$ 为 (1) 在 $B_M$ 的主子矩阵，$U_M$ 为 $U$ 在 $B_M^{K-1}$ 上的列。令
$$
                  E_M=U_M^{\mathsf T}(A_M^{-1})^{\otimes(K-1)} U_M .
$$
所需条件为沿全部充分大的二幂
$$
            \boxed{\quad 0\le E_{2M}-E_M=o(M^{-4+2\Delta}).\quad}   \tag{3}
$$
非负性自动成立。若 (3) 成立，则 $W=0$ 于任意紧支光滑测试。若各个 $K$ 与分量表都满足，即得全部磁矩和场律共形协变。全体分量中各色次数并非都偶的表自始为零。两点响应已由二点律给出。

## 逆二点与原格有限读法

在频率基本立方体内，
$$
       \widehat A(p)=1+c_q\sum_{m\in\mathbb Z^3}
          |p+2\pi m|^{q-3}|\widehat\psi(p+2\pi m)|^2 .
$$
这是连续二点 Fourier 密度的周期化。可由 $|x|^{-q}$ 的 Gaussian 积分表示算得密度 $c_q|p|^{q-3}$，$c_q>0$。$\widehat A$ 可积且不小于一。因 $\widehat\psi(0)=1$，在原点邻域 $1/\widehat A$ 的任意 $l$ 阶导数限于穿孔域，绝对值至多 $C_l |p|^{3-q-l}$。其它位置光滑。按 $|p|\asymp s$ 的二倍环作光滑分割，积分分部 $l$ 次，每环 Fourier 系数至多 $C_l s^{6-q}(1+s|j|)^{-l}$。求和给
$$
         |a(j)|\le C(1+|j|)^{-6+q},\qquad a*A=\delta_0 .             \tag{4}
$$
卷积等式由 $a$ 绝对可和及 $\widehat A$ 可积得到。没有把无限矩阵 $A$ 当作有界算子。

当 $\beta\in B_{2M}^{K-1}$、$|j|_\infty\ge 4M+C_\psi$ 时，
$$
                       |w(j,\beta)|\le C_K (1+|j|)^{2-q}.
$$
确实任一变分窗的大小至多付 $C(1+|j|)^2$。由[逐色磁矩配对](../../os/cluster.md)，第一根总要接到其余某一根，给 $C |j|^{-q}$，其余配对费用有界。故 (2) 绝对收敛。在 (3) 左边两个窗口**共同**用 $|j|_\infty\le M^{2K}$ 的 (2) 截断，每个元素误差至多 $C_K M^{-2K}$。下节的正交投影解释及 $A_M\ge I$ 说明，
$$
 \left|\sqrt{E_{2M}-E_M}-
  \sqrt{E^{\rm cut}_{2M}-E^{\rm cut}_M}\right|
       \le C_K M^{3(K-1)/2-2K}=o(M^{-2+\Delta}).                     \tag{5}
$$
因而可只测截断版本。每个固定 $M$ 先在原格上读同一有限套普通窗和 $L\psi_j$，沿磁场收敛列送格距至零。真实输入只有 $K$ 阶磁矩，(1) 及两个逆矩阵可直接由 $q,\psi$ 计算。最后才送 $M$ 至无穷。

## 张量中的局部预测

用实 Hilbert 空间 $\mathcal H$ 及向量 $h_j$，使 $\langle h_i,h_j\rangle=A_{ij}$，取闭线性包。它也就是辅助中心 Gaussian 变量的线性空间。记 $P_{z,M}$ 为投影至 $\{h_j:j-z\in B_M\}$ 的张成。$U_M$ 唯一确定 $\operatorname{ran}(P_{0,M}^{\otimes(K-1)})$ 中的 $Z_M$，
$$
          \langle Z_M,h_{j_2}\otimes\cdots\otimes h_{j_K}\rangle
                      =U(\beta)\qquad(\beta\in B_M^{K-1}).
$$
求解 Gram 方程给 $\|Z_M\|^2=E_M$，投影 $Z_{2M}$ 至小空间正是 $Z_M$。因此 $\|Z_{2M}-Z_M\|=\sqrt{E_{2M}-E_M}$，也得 (5)，因为共同截断保持这种投影关系，误差向量的范数至多其表的欧氏范数。

在 (3) 下 $Z_M$ 收敛于 $Z$。用 $Z_z$ 表示 $Z$ 平移 $z$ 的向量，即将其中各 $h_j$ 换成 $h_{j+z}$。平移所有窗只给 $v$ 添一个相似速度，故 $w$ 对共同平移不变。于是一切整数标签均有
$$
   \langle Z_z,h_{j_2}\otimes\cdots\otimes h_{j_K}\rangle
           =U(\beta-z)=\sum_j a(j-z) w(j,\beta).                    \tag{6}
$$

以下用 $N\to\infty$ 及 $r=1/N$。每个测试向量
$$
               H=\sum_j t(j)h_j,\qquad t(j)=r^{3-\Delta} f(rj)
$$
中 $f$ 可随 $N$ 变，支撑固定且上确界一致有界。则
$$
          \|H\|\le C,\qquad
          \|P_{z,M} H\|\le C\min(1,(M/N)^\Delta).                   \tag{7}
$$
第一式由二点直接求和。第二式只证 $M\le N$，以测试 $B=\sum_{j-z\in B_M} d_jh_j$ 的配对来估计。单位矩阵部分的绝对值至多 $C r^{3-\Delta} M^{3/2}\|d\|_2\le C(M/N)^\Delta\|B\|$。连续核部分写
$$
   V=\sum_j t(j)\psi_j,\quad V_d=\sum_j d_j\psi_j,\quad
                     P=|\cdot|^{-q}*V.
$$
$V$ 在半径 $O(N)$ 内，上确界至多 $C r^{3-\Delta}$。直接积分且用 $q+1<3$，
$$
                  \|P\|_\infty\le C r^\Delta,\qquad
                  \|\nabla P\|_\infty\le C r^{1+\Delta}.
$$
以半径 $C M$、在 $V_d$ 支撑上取一的光滑截断 $\chi$ 乘 $P$，令 $s=(3-q)/2\in(0,1)$。由零、一阶二范数的 Fourier 插值，
$$
 \|\chi P\|_{\dot H^s}
       \le C r^\Delta M^{3/2-s}
       = C r^\Delta M^\Delta .
$$
而 $\|V_d\|_{\dot H^{-s}}\le C\|B\|$ 恰由 (1) 的连续核给出，故得 (7)。

设 $H_2,\ldots,H_K$ 如上。按 $Z_1$ 及各二倍差展开 $Z$，由 (3)、(7)，一致于 $z$，
$$
 \begin{aligned}
 |\langle Z_z,\otimes_{l=2}^K H_l\rangle|
  &\le C N^{-(K-1)\Delta}
      + C\sum_{M=1,2,4,\ldots}
         \sqrt{E_{2M}-E_M}\,\min(1,(2M/N)^{(K-1)\Delta})\\
  &=o(N^{-2+\Delta}).                                              \tag{8}
 \end{aligned}
$$
这里 $(K-1)\Delta>2-\Delta$。具体地，$M<N$ 的和乘 $N^{2-\Delta}$ 后，几何权为 $(M/N)^{K\Delta-2}$，在 $K=4$ 仍有 $4\Delta-2>0$；$M\ge N$ 的权为 $(N/M)^{2-\Delta}$。两者均由 (3) 的小量消去。**$M$ 与 $N$ 可比的档正处于目标量级。** 只有大 $O$，或只检验 $M=o(N)$ 而无其后控制，均不能由此论证消去它。

## 在第一槽复原真实响应

先对 $f_1=\partial_e^6 g$，$g\in C_c^\infty$，取
$$
 t_1(j)=r^{3-\Delta} r^{-6}\Delta_{r e}^6 g(rj),
$$
$\Delta_{r e}$ 为步长 $r$ 的前向差分。对 $l\ge2$ 用 $t_l(j)=r^{3-\Delta}f_l(rj)$。第一列精确消去至五阶的格点矩。写 $b_N=A*t_1$，则
$$
    \sum_z |b_N(z)|\le C N^{3-\Delta},\qquad
    \sum_z |b_N(z)|(1+|z|)^{2-q}<\infty .                            \tag{9}
$$
半径 $C N$ 内逐个 $|b_N(z)|\le C r^\Delta$。在其外，(1) 的连续核关于第一标签的六阶导数为 $O(|z|^{-q-6})$，故差分移到核后得 $|b_N(z)|\le C N^{6+\Delta}|z|^{-q-6}$。这给 (9)。

由 (4)、(6)、(9)，任意固定 $\beta$ 满足
$$
 \sum_j t_1(j) w(j,\beta)
      =\sum_z b_N(z)\langle Z_z,h_{j_2}\otimes\cdots\otimes h_{j_K}\rangle .
$$
绝对换序只用 $|w(j,\beta)|\le C_{\beta,K}(1+|j|)^{2-q}$ 及 (4) 的同次绝对矩。再对 $\beta$ 作有限求和。将单位格缩回格宽 $r$，响应还要整体乘一次 $r$，因为 $v$ 为二次速度，拉回后的速度为 $r v$。故采样和对应的真实响应绝对值至多
$$
          r\sum_z |b_N(z)|\, |\langle Z_z,\otimes_{l=2}^K H_l\rangle|
                   =N^{2-\Delta}o(N^{-2+\Delta})=o(1).
$$
由仿射再生，采样测试在 $C^1$ 中收敛，第一槽的有限差商也在 $C^1$ 中趋于 $\partial_e^6 g$。所以 $W(\partial_e^6 g,f_2,\ldots,f_K)=0$。

最后固定任意第一槽测试 $f$，写 $f_t(x)=f(x-te)$，$S(t)=E[\Phi^{b_1}(f_t)\prod_{l\ge2}\Phi^{b_l}(f_l)]$。六阶导数恒零说明 $W(f_t,f_2,\ldots,f_K)$ 是 $t$ 的多项式。由逐色配对，$S(t)=O(t^{-q})$ 于 $t\to+\infty$。在第一槽中展开 $v(te+y)=t^2 e+O(t)$，余项在固定紧集的导数也为 $O(t)$，得
$$
       W(f_t,f_2,\ldots,f_K)=t^2 S'(t)+O(t^{1-q}) .
$$
在 $[R,2R]$ 上平均，第一项用一次分部积分后也是 $O(R^{1-q})$。故此多项式必为零。取 $t=0$ 即得所有 $W$ 消失。空间旋转、沿流积分及[从一阶响应到共形](../separated/ward.md#合计)给结论。
