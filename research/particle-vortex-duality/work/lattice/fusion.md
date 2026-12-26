# 中性荷表的有限部分与合并

**研究推导，待复核。** 固定普通 GG 的一条热力学后去格距子列。将[两点短距指数](index.md)接到多点，辨认逐点常数、位置依赖及不同短距尺度的合并。在各个表达式中先扣除包含全部交叉项的精确 Maxwell 因子。仅用逐点自能做不到这一步。

## 布朗回路的有限部分

令 $\boldsymbol d=(d_1,\ldots,d_k)$ 为非零整荷列表，$Q=\sum_j d_j$，这里暂不要求 $Q=0$。给互异点表 $a=(a_1,\ldots,a_k)$，沿用[单荷相位](holonomy.md#结论)，写
$$
 \begin{aligned}
    J_{\boldsymbol d}(a)
       &=(2\pi)^{-3/2}\int_{\mathbb R^3}
              \mathbb E_x^{\rm br}
               [1-\cos(\textstyle\sum_j\Phi_{d_j,a_j})]dx,\\
    F_{\boldsymbol d}(a)
       &=\int_0^\infty \left[J_{\boldsymbol d}(a/\sqrt t)
              -\mathbf1_{t\le1}\sum_j C_{d_j}
              -\mathbf1_{t>1} C_Q\right]\frac{dt}{t},\qquad
                         C_0=\Delta_0=0.
 \end{aligned}                                                       \tag{1}
$$
零荷可删去，空表和单荷表的 $F$ 都为零。一个点的几份重合相位相加，就是总荷的相位。由[根点尾部及偶极估计](holonomy.md#两个连续函数的估计)，固定有限列表下有
$$
 \begin{aligned}
    |J_{\boldsymbol d}(a)-\textstyle\sum_j C_{d_j}|&\le
                 C(\min_{i\ne j}|a_i-a_j|)^{-1/2},\\
    |J_{\boldsymbol d}(a)-J_{\boldsymbol d}(a')|&\le
                 C\sum_j |a_j-a_j'|^{1/2}.
 \end{aligned}                                                       \tag{2}
$$
第二式允许重合。第一式把乘积单位相位逐个加入，交叉项由各对 $|1-e^{i\Phi_i}|\,|1-e^{i\Phi_j}|$ 控制。第二式用 $L^2$ 三角不等式和每一对移位单极的 (5)。特别在积分上端可把所有点移到同一点，误差为 $O_a(t^{-1/4})$。两端的控制在互异点紧集上一致，故 $F$ 有限且连续。它具有平移和正交变换不变性，反射时全体相位同时变号。换元得
$$
    F_{\boldsymbol d}(\lambda a)
          =F_{\boldsymbol d}(a)
              +\left(\sum_j\Delta_{d_j}-\Delta_Q\right)\log\lambda ,
                     \qquad \Delta_d=2C_d.                          \tag{3}
$$

## 逐点常数和全表公式

在无限格中只放一个荷 $d$ 时，记 $A_l[d]$ 为 $l$ 步闭游走的根点和，按任一整数填面给相位 $2\pi$ 乘单荷实 Coulomb 流的穿面量。此处只读回路，未要求非中性环面配分。置
$$
     b[d]=C_d(\gamma_{\rm E}+\log(3/2))
                   +\sum_{l\ {\rm 偶}}\frac{A_l[d]-2C_d}{l},
                                                                    \tag{4}
$$
$\gamma_{\rm E}$ 是 Euler 常数。该级数绝对收敛，由[桥比较 (6)](holonomy.md#定量的桥比较)的单荷版本。以下回到 $Q=0$，在格点 $x_j$ 放这些荷，
$$
        q=\sum_j d_j\delta_{x_j},\qquad
        r=\min_{i\ne j}|x_i-x_j|,\quad R=\max_{i,j}|x_i-x_j| .
$$
在 $r\to\infty$、$R=o(g^{-1/3})$ 时，
$$
   \boxed{\qquad
          -\log\big(e^{E_q/(2c)}z_q\big)
                =\sum_j b[d_j]+F_{\boldsymbol d}(x_1,\ldots,x_k)+o(1).
         \qquad}                                                    \tag{5}
$$
特别若 $x_j/R\to a_j$ 且 $a_j$ 互异，右侧等于
$\sum_j(\Delta_{d_j}\log R+b[d_j])+F_{\boldsymbol d}(a)+o(1)$。式 (5) 本身允许多个同时拉开的分离尺度。

**证明。** [联合律估计 (1)](charged.md#量词和估计)将左侧化成无限格无质量行列式加 $o(1)$。每长度根点和 $A_l(q)$ 满足
$$
      A_l(q)=2J_{\boldsymbol d}(x\sqrt{3/l})+O(l^{-\sigma})
                         \qquad(l\ {\rm 偶}).
$$
[格面替换及桥证明](holonomy.md#格面通量替换)逐字适用，常数最多多用固定个数的差势、停止球及根点近区。固定 $l$ 后，$r\to\infty$ 使交叉项趋零，这可用 (2) 第一式相同的远端分割，格点远端用[游走桥估计 (7)](string.md#每一回路长度的相位损失)。所以把这份可和误差除以 $l$ 再求和，极限就是 (4) 中各级数之和。

剩下的和为 $\sum_{k\ge1}J_{\boldsymbol d}(x/\sqrt{2k/3})/k$。为将它和 (1) 比较而不限制 $R/r$，补充一个对数尺度的一致连续界，
$$
         |J_{\boldsymbol d}(a)-J_{\boldsymbol d}((1+\delta)a)|
                    \le C |\delta|^{1/4}\qquad (|\delta|\le1/2).
                                                                    \tag{6}
$$
确实，将距离至多 $|\delta|^{-1/2}$ 的点相连，取连通分量。各分量直径至多 $k|\delta|^{-1/2}$，不同分量在缩放前后均离开至少 $|\delta|^{-1/2}/2$。分量间的交叉损失总量至多 $C|\delta|^{1/4}$，由 (2) 第一式的逐对证明。在每个分量中先平移一个点到原点，再缩放，余下每点只移动 $k|\delta|^{1/2}$ 以内，用 (2) 第二式即得 (6)。

写 $j_x(v)=J_{\boldsymbol d}(x/\sqrt{2v/3})$，$S=\sum C_{d_j}$。按 (6)，
$$
  \sum_{k\ge1}\left(\frac{j_x(k)}{k}
                         -\int_k^{k+1} j_x(v)\frac{dv}{v}\right)
                     \longrightarrow S\gamma_{\rm E}.
$$
因为第 $k$ 项一致被 $C k^{-5/4}$ 控制，逐项极限为 $S(1/k-\log(1+1/k))$。而
$$
     \int_1^\infty j_x(v)\frac{dv}{v}-F_{\boldsymbol d}(x)
        =S\log(3/2)-\int_0^{2/3}
                   [J_{\boldsymbol d}(x/\sqrt t)-S]\frac{dt}{t}.
$$
末项为 $O(r^{-1/2})$，得 (5)。两点常数 $b_d$ 因而为 $2b[d]+F_{(d,-d)}(0,e_1)$。由于 [带荷读数 (3)](charged.md#与真实热场的联合读数)，在 (5) 的指数形式中联插任意固定阶的光滑热场和真实单位磁通，所得主因子乘同列真空读数，误差在除去该主因子后趋零。

## 分组的合并律

把荷表分成若干组 $I$，组内表为 $\boldsymbol d_I$，组荷为 $Q_I$。把每组点写成 $a_I+b_{I,j}$，设 $|b_{I,j}|\le B$，$|a_I-a_{I'}|\ge D$，$0<B\le D/10$。各组内部的位置可以彼此接近，只需互异。则
$$
 F_{\boldsymbol d}((a_I+b_{I,j})_{I,j})
    =F_{(Q_I)}((a_I)_I)+\sum_I F_{\boldsymbol d_I}((b_{I,j})_j)
                              +O((B/D)^{1/4}).                      \tag{7}
$$
将 (1) 左右相减，两个截断常数都化为 $\sum_I C_{Q_I}$，故差的被积函数为全表 $J$ 减组荷表 $J$、减各组内部的 $J$，再加 $\sum_I C_{Q_I}$。在 $t\le BD$ 处，组间交叉项和组荷表的交叉项均至多 $C t^{1/4}/\sqrt D$。在 $t\ge BD$ 处，把组内点全移向组心，误差至多 $C\sqrt B/t^{1/4}$，由 (2) 第二式。用 $dt/t$ 分别积分即得 (7)。

例如同一组的位置为 $a_I+\delta c_j$，其它组是固定的单点，$\delta\downarrow0$。该组在 $e^{-F}$ 中产生
$$
      \delta^{\Delta_{Q_I}-\sum_{j\in I}\Delta_{d_j}},
                      e^{-F_{\boldsymbol d_I}(c)}
$$
乘合并后荷表的 $e^{-F}$，相对误差趋零。按 (5) 同时应用到格点时，组内格步距离仍须趋于无穷。这里说明的是数值关联的短距合并，未声称局域场或反射正空间中的算符展开。

## 该有限部分对应的格点读数

[Poisson 公式 (4)](maxwell.md#定理二分出-coulomb-自能)说明完整扣除 Maxwell 后 $H_q$ 有一个非局部角表示。在该式的真空 $[k]$ 律下，取独立均匀角 $\alpha$，定义
$$
              U_x=\exp(i\alpha+2\pi i(G_n D^*k)_x).
$$
换代表元 $k\mapsto k+Dz$ 仅改变共同相位，可吸入 $\alpha$。于是 $\mathbb E\prod_j U_{x_j}^{d_j}=H_q$，非中性矩为零。由 (5)，对互异位置 $a_j$ 的分离矩，逐点取 $R^{\Delta_{d_j}}e^{b[d_j]}U_{x_j}^{d_j}$，$x_j/R\to a_j$，$1\ll R\ll g^{-1/3}$，恰得 $e^{-F_{\boldsymbol d}(a)}$。该表示用了全格逆 Laplace。它既不提供原局部磁荷的逐点乘法定标，又没有自动继承原局部代数的反射正性。
