# 单环图的球谐展开与两键比较

## 不交错的两个点对

固定整数 $N\ge2$。取单位球面自旋的零场铁磁模型。在一条环上沿次序标记有限多个顶点。允许把每一段替换为任意有限零场铁磁两端图，要求每个两端图内部连通，不同段除规定的端点外不再共用点。以下只在标记顶点上作读数，记
$$
             C_{ij}=s_i\cdot s_j,\qquad
             g_{ij}=\langle C_{ij}\rangle .
$$
特别地，每段取单边时就是通常的单环。

**定理。** 若 $p,q$ 与 $i,j$ 各自能选一条环弧，两弧不共用任何一段，则
$$
                 \operatorname{Cov}(C_{pq},C_{ij})\ge0 .               \tag{1}
$$
允许两弧有共同端点。这包括在通常单环上测任意两条真键，以及一条真键和任意一个点对。四个互异顶点沿环交错时，以下还给出精确的四点式。交错时的正关联另由[条件均值比较](cycle-cross.md)得到，见[单环的拼接与隐藏高斯点消去](rank-two.md)。

## 次数的分布

将每段 $E$ 的角权除以其在独立两端上的均值。记其作为球面卷积在 $\ell$ 次球谐上的特征值为 $h_\ell(E)$。由[两端角核的球谐次序](../../longitudinal-zero/terminal.md)，
$$
        h_0(E)=1,\qquad h_\ell(E)>0,\qquad
       u_\ell(E):=\frac{h_{\ell+1}(E)}{h_\ell(E)}
                     \quad\text{随 }\ell\text{ 递减}.
$$
一条弧的 $h_\ell,u_\ell$ 均为所经各段的相应乘积。这是因为串接角核就是算子复合。空弧的乘积取一。


以 $d_\ell$ 为 $\ell$ 次球谐维数，记
$$
 \gamma_\ell=\frac{\ell+N-2}{2\ell+N-2},\qquad
 \mu_\ell=\frac{\ell}{2\ell+N-2},\qquad
                     \gamma_0=1,\quad\mu_0=0 .
$$
取 $P_\ell$ 为在一处取值一的带状球谐，故
$t P_\ell(t)=\gamma_\ell P_{\ell+1}(t)+\mu_\ell P_{\ell-1}(t)$，
且 $d_\ell\gamma_\ell=d_{\ell+1}\mu_{\ell+1}$。直接地，将球谐写为齐次调和式 $H$ 的限制，$x_jH$ 的降次部分为 $|x|^2\partial_j H/(2\ell+N-2)$。对坐标求和后由 Euler 公式得到总降次权 $\mu_\ell$，其余为升次权。两个相邻次数间的坐标乘法块互为转置，取迹得到维数恒等式。

用整环记号 $\mathcal C$，设
$$
 Z=\sum_{\ell\ge0}d_\ell h_\ell(\mathcal C),\qquad
 \pi_\ell=\frac{d_\ell h_\ell(\mathcal C)}Z,\quad
 p_\ell=\pi_\ell\gamma_\ell .
$$
串接后取迹说明 $Z$ 是归一化角核组成的整环配分。各角核光滑，球谐系数乘任意固定幂的次数仍绝对可和，可用球面 Laplace 算子重复分部积分得到。以下次数展开也可以先在分开的弧上截断，再由光滑性取极限。


对端点为 $i,j$ 的弧 $A$，置
$$
               b_\ell(A)=\gamma_\ell u_\ell(A)
                             +\frac{\mu_\ell}{u_{\ell-1}(A)}.
$$
$\ell=0$ 时略去第二项。把弧的角权乘以 $t$，所得算子的第 $\ell$ 个特征值即 $h_\ell(A)b_\ell(A)$。所以用 $\bar A$ 表示另一弧，
$$
 g_{ij}=\sum_\ell\pi_\ell b_\ell(A)
     =\sum_\ell p_\ell\big(u_\ell(A)+u_\ell(\bar A)\big).              \tag{2}
$$
第二步只须把降次项的下标减一。两点对可分别取不共段的弧 $A,B$ 时，可在两段独立乘入 $t$，于是
$$
         \langle C_{ij} C_{pq}\rangle
                   =\sum_\ell\pi_\ell b_\ell(A)b_\ell(B).            \tag{3}
$$

## 单调性

对每条弧，$b_\ell(A)$ 随 $\ell$ 不减。空弧的值恒为一。其余情形记弧的角权为 $K(t)$，令 $x=(1+t)/2$。由[两端的导数序列](../../longitudinal-zero/terminal.md#对数凹性只需保留两个积分)，
$$
            K(2x-1)=\sum_{k\ge0} c_k x^k,\qquad
                    c_k>0,\quad c_k^2\ge c_{k-1}c_{k+1}.
$$
用 $L_\ell(k)$ 表示单个核 $x^k$ 的第 $\ell$ 个特征值，由[单幂角核](series.md#球谐商的另一侧比较)，它在 $k<\ell$ 时为零，其余严格正，且
$$
               \frac{L_{\ell+1}(k)}{L_\ell(k)}
                       =\frac{k-\ell}{k+N-1+\ell}
                      \quad (k\ge\ell).
$$

令 $c_{-1}=0$。把 $K$ 改为 $(1+t)K$，在次数 $\ell$ 上的特征值比为
$$
        1+b_\ell(A)=
          \frac{\sum_{k\ge\ell} c_k L_\ell(k)\,2c_{k-1}/c_k}
               {\sum_{k\ge\ell} c_k L_\ell(k)} .
$$
平均的读数随 $k$ 不减，次数增一时的重权因子也随 $k$ 不减，故此平均不减。将 (2)、(3) 合用，对 $\pi$ 下两个不减函数取协方差便得 (1)。

实际上在上述连通条件下，只要两条弧都不空，(1) 就是严格不等式。因为 $c_{k-1}/c_k$ 随 $k$ 不减且不可能在某个尾部恒定，否则收敛半径有限。又所示特征值比在 $k\ge\ell$ 严格递增，故 $b_\ell(A)$ 严格递增，另一弧相同，且所有 $\pi_\ell$ 严格正。


## 四点交错时的精确公式

设沿环依次经过 $p,i,q,j$。四段弧依次为 $A,B,C,D$。在次数 $\ell$ 上，将其 $u_\ell$ 记为 $x,y,z,w$，将相同四段的 $u_{\ell+1}$ 记为 $X,Y,Z_1,W$。写
$$
           \alpha_\ell=\gamma_{\ell+1},\quad
           \beta_\ell=\mu_{\ell+1},\quad
           \Delta_\ell=\mu_{\ell+1}-\mu_\ell .
$$
则
$$
 \begin{aligned}
 \langle C_{pq} C_{ij}\rangle
 &=\sum_\ell p_\ell\left[
      \alpha_\ell\{xz(yY+wW)+yw(xX+z Z_1)\}
          +\Delta_\ell(xz+yw)\right].                                \tag{4}
 \end{aligned}
$$
特别地，
$$
 \langle C_{pi} C_{qj}\rangle+\langle C_{pj} C_{iq}\rangle
            -\langle C_{pq} C_{ij}\rangle
                         =\sum_\ell p_\ell(xz+yw).                    \tag{5}
$$
右侧为非负的两个交叉弧乘积之和，每项只使用一个球谐次数。

为证 (4)，把 $C_{pq}$ 的两个坐标乘法写成同一指标 $a$，$C_{ij}$ 用指标 $b$，最后对 $a,b$ 求和。令 $M_a$ 表示球面的第 $a$ 个坐标乘法，$\Pi_\ell$ 为正交球谐投影。展开各弧的卷积算子，取迹时只出现相邻次数相差一的四步闭路。以 $\ell$ 为最小次数，$k=\ell+1$，可能的次数列是 $(k,k+1,k,\ell)$ 的四次循环移位及 $(k,\ell,k,\ell)$ 的两次循环移位。


对 $(k,k+1,k,\ell)$，迹中依次从次数 $\ell$ 到 $k+1$ 的两次升次可交换，因为中间次数必为 $k$，去掉中间投影后就是可交换的坐标乘法，降次同理。所以交错配对与嵌套配对的迹相等。由
$$
      \sum_a\Pi_\ell M_a\Pi_k M_a\Pi_\ell=\gamma_\ell\Pi_\ell
$$
及其在相邻次数上的版本，得到迹 $d_\ell\gamma_\ell\gamma_k$。其余三次循环移位相同。对 $(k,\ell,k,\ell)$，先对第三段的次数放开求和，保持 $k,\ell,\cdot,\ell$。这样第三、四次坐标乘法之间没有投影，交换二者即得嵌套配对的迹 $d_\ell\gamma_\ell\mu_k$。放开时仅多计 $(k,\ell,\ell-1,\ell)$，其迹为 $d_\ell\mu_\ell\gamma_\ell$，在 $\ell=0$ 取零。相减得到所需的 $d_\ell\gamma_\ell\Delta_\ell$。代入各弧特征值，除以整环配分即得 (4)。

另一方面由 (3) 直接移项，
$$
    \langle C_{pi} C_{qj}\rangle
      =\sum_\ell p_\ell
          [\alpha_\ell yw(xX+z Z_1)+\beta_\ell yw+\gamma_\ell xz].
$$
交换两对弧得到 $\langle C_{pj}C_{iq}\rangle$，相加再减 (4)，用
$\beta_\ell+\gamma_\ell-\Delta_\ell=1$ 得到 (5)。允许个别弧为空时，可用趋于无穷的单边耦合使相邻两点锁在一起，再取极限。至少保留一条非空弧即可用其光滑性支配次数求和。
