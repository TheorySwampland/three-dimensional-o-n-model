# 割上的方向与内部振幅

**研究推导，待复核。** 取[两道割](seam.md)的三维零场最近邻球面、偶周期磁化率端点、先在该温度取周期热力学极限、$3/2<\rho<2$ 的二荷纪录、$g_R,b_R$ 记号。固定有限整数 $N\ge3$。本页不用 W。将[单轴投影](../../../../phase-diagram/work/contraction/projection.md)改成只对可见分量作格边高斯分割。这样预测恰好只读**一道割和内部振幅**。把割面导数与其镜像配对后，不必再估计割面真点到远处体窗的条件二点平方。

## 结论

令 $\theta$ 为关于 $i_1=0$ 的格面反射，在零层取光滑非负概率窗 $f$，中心在原点，半径 $c_0R/2$，$c_0$ 固定充分小。用
$$
               U=\frac1{\sqrt{g_R}}\sum_i f_i s_i
$$
表示窗向量。取 $1\le m\le N-2$ 根可见轴，$V_i=(s_i^1,\ldots,s_i^m)$，$X_i=s_i^1$，$Z_i=s_i^{m+1}$。在 $-Re_1$ 周围作[沿边的割](seam.md#两处观测)，参数 $A=(r,u)$，内盒 $S_A$，出边 $E_r$，$e=xy$ 由内到外。给出
$$
    a_i=|V_i|^2\quad(i\in S_A),\qquad
    Y_e=c V_x+d V_y+\xi_e,\qquad
    c=\sqrt{\beta_*(1-u)/u},\quad d=\sqrt{\beta_*u/(1-u)} .
$$
$\xi$ 是独立标准 $m$ 维高斯。记 $\mathcal F_A$ 为此记录，置
$$
   H_A=H_A(a,Y)=\mathbb E[U^1\mid\mathcal F_A],\qquad
   h_{Ai}=\mathbb E[X_i\mid\mathcal F_A],\qquad
   T_{Ai}=\mathbb E[Z_i U^{m+1}\mid\mathcal F_A],\qquad
   B_{Ai}=\partial_{a_i}H_A .
$$
上标是分量，偏导固定 $Y$。用 $\sigma$ 表两参数的均匀概率。则
$$
 \boxed{\begin{aligned}
  0<c_1&\le M=\int\mathbb E H_A^2\,d\sigma(A)\le C_1 ,\\
  \left|M-2\int\sum_{i\in S_A}
           \mathbb E[B_{Ai}\, h_{Ai}\,T_{Ai}]\,d\sigma(A)\right|
    &\le C \big(R^3 g_R b_R\big)^{1/6}.
 \end{aligned}}                                                     \tag{1}
$$
其中 $H_A^2$ 表平方。在 $R^3g_R b_R\to0$ 的纪录上，第二行的振幅和必须有固定正底。特别地，若 $x,p$ 是磁盒和及 $R^3 b_R$ 的上指数，则 $x+p<3$ 足以使此结论沿每条上述纪录成立。这里的 $h_{Ai}$ 是单独一张有限内图的可见轴磁化，内外的符号在取这个均值时已经分开。

## 边上分解与平方变差

先在充分大偶周期图计算。固定内盒中全部 $a_i$，可见方向和未见方向的先验独立且各自均匀。在出边上
$$
  \beta_* V_x\cdot V_y-\tfrac12|Y_e-c V_x-d V_y|^2
  =-\tfrac12|Y_e|^2+cY_e\cdot V_x-\tfrac12c^2 a_x
                    +dY_e\cdot V_y-\tfrac12d^2|V_y|^2 .
$$
故给定 $\mathcal F_A$，内盒可见方向独立于其余自旋变量，包括内盒全部未见方向。算 $h_{Ai}$ 用内盒自由边，半径 $\sqrt{a_i}$，在每条出边的内端加 $cY_e$。算 $H_A,T_{Ai}$ 就去掉这整张可见内图，在其余图上用内盒未见半径 $\sqrt{1-a_i}$、外端可见场 $dY_e$ 和外端二次项。尤其再给内盒全部 $V_i$ 也不改变 $H_A$。

$H_A$ 对 $Y$ 光滑，对内盒各 $a_i$ 亦光滑直到端点。确实积分掉第 $i$ 点未见方向，所得局部因子关于 $\sqrt{1-a_i}$ 为偶整函数，未见入射场有界。其对 $a_i$ 的对数导数一致有界。实际值下条件分母为正。这也给固定 $R$ 时导数的一致界。按[固定壳传递](../../../../phase-diagram/work/contraction/projection.md#壳和体积极限)，可移除并重新接回有限组边，先在紧集上传条件积分，再取高斯尾。下文各式按此取体积极限。

由[面窗二点](gap.md#硬命中至少收回线性预测)及 $\rho<2$ 的面行和，$\mathbb E (U^1)^2\lesssim 1$。同轴 Lee–Yang 给一致四次矩。内盒中心半径 $c_0R/2$ 的非负光滑体概率窗，按 $1/\sqrt{g_R}$ 归一后，二阶有界，与 $U^1$ 的协方差有正底，见[轴点邻域](../twoplane/average.md#从近端换到一座可平均的盒)。该窗用内盒全部 $V_i$ 可读，故 $H_A$ 的二阶矩亦有正底。

只在可见坐标上插入[沿边的布朗桥](seam.md#沿每条边连续读取)，从内向外给出可见自旋及已走过的桥段。每一割上对 $U^1$ 的条件均值仍为 $H_A$，因为已过的桥段在给出当前割值和内侧可见自旋后不含额外信息。由同一鞅的平方变差，
$$
       \left\|\int\|D_Y H_A\|_2^2\,d\sigma(A)\right\|_{L^2}
                           \le C/R .                                \tag{2}
$$
这里用的是向外读取，未见轴始终不读，$a$ 在相邻两层之间保持固定。

## 只让割面项和自己的镜像配对

令 $\mathcal D$ 为全部真自旋的 $XZ$ 旋转导数，$\mathcal D X_i=Z_i$，$\mathcal D Z_i=-X_i$。上横线表示固定自旋后再对全部报告噪声和参数平均。写
$$
       \mathcal D\bar H=C+D,\qquad
       C=\overline{\sum_{e=xy\in E_r}
                    (cZ_x+d Z_y)\partial_{Y_e^1}H_A},\qquad
       D=2\overline{\sum_{i\in S_A} X_i Z_i B_{Ai}} .
$$
在反射内积 $\langle F,G\rangle_\theta=\mathbb E[F\,\theta G]$ 下有
$$
   \|C\|_\theta^2\le C_2 R(g_R b_R)^{1/3}.                         \tag{3}
$$
确实两侧参数独立取，报告噪声也独立。与[留两根空轴 (3)](../fock/turn.md#两份角矩)一样，固定全格除最后选出的两根空轴以外的坐标，所有导数已知。$Z_i Z_j$ 在两道割的端点间换成条件二点 $K_{ij}$，有 $\mathbb E K_{ij}^2\lesssim (g_R b_R)^{2/3}$。由出边重数有界，在两割上分别合并同点系数，再用 Cauchy。核的 Hilbert–Schmidt 范数在真实律和两参数的二阶均值下至多为 $C_3R^2(g_R b_R)^{1/3}$，两份梯度范数之积在同一二阶均值下由 (2) 至多为 $C_4/R$。这给出 (3)。

$U$ 就在镜面上，故
$$
   M=\mathbb E[\bar H U^1]
    =\mathbb E[(\mathcal D\bar H)U^{m+1}]
    =\langle C,U^{m+1}\rangle_\theta
       +2\int\sum_{i\in S_A}\mathbb E[B_{Ai}h_{Ai}T_{Ai}]\,d\sigma(A) .
$$
依次用了旋转不变和边上分解。第一项按反射 Cauchy 和 (3) 有所需上界，得 (1)。没有对 $D$ 的全体频率作上界。

还有一个带符号的均方版本。令 $\Pi_1$ 在上述整组 $XZ$ 旋转中只留频率 $\pm1$，即对旋转角 $\phi$ 作 $2\cos\phi$ 加权均匀平均。它在反射内积中是正交投影，$\mathcal D$ 在其像上等距。所以
$$
   \|\Pi_1 D-\mathcal D\Pi_1\bar H\|_\theta
        \le C_5(R^3 g_R b_R)^{1/6},\qquad
       c_6\le \|\Pi_1\bar H\|_\theta\le C_6 .                       \tag{4}
$$
下界仍用 $U^1$ 测试，上界用普通二阶范数。特别在 $R^3g_R b_R\to0$ 时，单靠高频的振幅导数不能解释响应。
