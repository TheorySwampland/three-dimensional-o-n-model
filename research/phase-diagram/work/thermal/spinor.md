# 三分量定向自旋量图的占用与热源

本页只取 $N=3$。采用原单元[自旋量半边的转接 (1)、(2)](../../../ising-to-o-n/work/infrared/spinor.md#定向配对律)。不同于[普通三分量闭环](../../../ising-to-o-n/work/phase-diagram/partition.md)，这里每个边副本含**方向相反的两支箭**。下面证明单箭颜色和正比于一次自旋，进而精确联系每条定向圈的真实长度和它在各点的归一化访问数。下一页给出[定向圈的宏观分拆](directed.md)。均为研究推导，待复核。

## 两种颜色和一枚箭的记号

取有限图，边强 $J_{ij}\ge0$，场 $h_i\ge0$ 沿 $T$。写 $v_i=(v_{i,+},v_{i,-})$ 为单位复二维向量，均匀球面先验。置
$$
    P_i=v_i v_i^*=\tfrac12(I+s_i\cdot\sigma),\qquad
    s_i=(T_i,Y_i,Z_i),\qquad Y_i+\mathrm i Z_i=2\bar v_{i,+}v_{i,-},
$$
$\sigma$ 按对应顺序取三枚 Pauli 矩阵。于是 $T_i=|v_{i,+}|^2-|v_{i,-}|^2$，$s_i$ 均匀于 $S^2$，且 $2\operatorname{Tr}(P_iP_j)=1+s_i\cdot s_j$。用固定 $v_g=(1,0)$ 的额外点 $g$ 代表场，$J_{ig}=h_i$。记
$$
       \mathcal Z=\int\exp\sum_{ij}2J_{ij}\operatorname{Tr}(P_i P_j) .
$$
边和包括场边。它比通常配分多因子 $\exp\sum_{ij}J_{ij}$。

每条边有 $k_{ij}$ 份标号副本，每份带两支相反箭。在内点 $i$ 将到达箭和离开箭作双射，$n_i=\sum_{j}k_{ij}$ 为入度。形成不碰 $g$ 的定向圈以及从 $g$ 回到 $g$ 的定向开迹。每条圈独立取公平符号，开迹取正号。一份带双射但未给圈染色的图的权为
$$
     \frac1{\mathcal Z}
        \prod_{ij}\frac{(2J_{ij})^{k_{ij}}}{k_{ij}!}
              \prod_{i\ne g}\frac1{(n_i+1)!}\,2^{\#\text{圈}}.
$$
令 $n_{i,+},n_{i,-}$ 为入箭颜色数，给定图和颜色后各点独立抽取
$$
       t_i\sim\operatorname{Beta}(n_{i,+}+1,n_{i,-}+1),\qquad
                            T_i=2t_i-1.
$$
这就是实际的 $T$ 的边缘律。上述公式均由每点 $r$ 个复坐标和 $r$ 个共轭坐标的均匀球面矩为各双射的同色指标和除以 $(r+1)!$ 得到。只给定第一坐标模方时，两种相位的积分要求同色入出各自相等，留下所写 Beta 密度。

## 只读一份副本的一根随机箭

对每个**普通边**副本独立公平选一支箭，读其符号 $\varepsilon_{e,a}$。取每条普通边的任意实参数 $z_e$。在给定全体 $T$ 的条件下，
$$
      \boxed{\quad
       \mathbb E\left[\prod_e\prod_{a=1}^{k_e}
                      (1+z_e\varepsilon_{e,a})\ \middle|\ T\right]
               =\exp\left(\sum_{e=ij}J_e z_e(T_i+T_j)\right).
           \quad}                                                   \tag{1}
$$
事实上把一支箭的颜色乘 $1+z_e\sigma_T$，平均两种选择，原来该边的指数中就多出
$$
     J_e z_e\operatorname{Tr}\big(\sigma_T(P_iP_j+P_jP_i)\big)
                          = J_e z_e(T_i+T_j).
$$
这是 Pauli 矩阵的反对易关系。已加任意有界 $T$ 测试时，该配对仍成立，给出 (1)。对数指数参数有限时所有级数绝对收敛。特别在三维齐次 $J_e=\beta$ 的周期图，若 $K=\sum_e k_e$ 只计普通边，$S=\sum_{e,a}\varepsilon_{e,a}$，则
$$
       \mathbb E e^{t S}
        =\frac{\mathcal Z(\beta\cosh t,h+6\beta\sinh t)}
                       {\mathcal Z(\beta,h)}.
                                                                  \tag{2}
$$
允许用自旋积分定义右侧的负轴场。这里温度与轴场同时改变，未把这一式当作在固定场下的温度单调性。

还有条件计数的直接解释。给定 $T$ 表，令 $r_i=\sqrt{1-T_i^2}$。被选取的正负箭数在各边上可由以下三部分相加得到。

* 每条边独立取两份 Poisson 数，均值分别为 $J_e(1+T_i)(1+T_j)/2$ 和 $J_e(1-T_i)(1-T_j)/2$，分别加入正、负计数。
* 与它们独立地取边强为 $J_e r_i r_j$ 的条件圆周图，将每边指数 $\exp(J_e r_i r_j\cos\nabla\theta)$ 作幂展开并积分，按联合幂次的非负权抽取重数。每份重数再独立公平加入正、负计数。

这是因为若给正、负箭分别用乘子 $u_e,v_e$，该边的新指数为
$$
    \tfrac{J_e}2\big[u_e(1+T_i)(1+T_j)+v_e(1-T_i)(1-T_j)\big]
          +\tfrac{J_e}2(u_e+v_e)r_i r_j\cos\nabla\theta .
$$
条件于 $T$，最后一项只须按角度积分。取 $u_e=1+z_e,v_e=1-z_e$ 即回到 (1)。

## 一条圈的长度与局部时间

以下用零场，$\gamma$ 表示定向圈，$n_i(\gamma)$ 为其在 $i$ 的入箭数，$\ell_\gamma=\sum_i n_i(\gamma)$。对普通边实权 $f_e$ 记
$$
     l_\gamma(f)=\tfrac12\sum_{\text{箭 }a\in\gamma}f_{e(a)},\qquad
                 B_i=\sum_{e\ni i}J_e f_e .
$$
则
$$
       \boxed{\quad
           \mathbb E\sum_\gamma\left(
            l_\gamma(f)-\sum_i B_i\frac{n_i(\gamma)}{n_i+2}
                                      \right)^2
                       \le \sum_e f_e^2\mathbb E k_e .
             \quad}                                                 \tag{3}
$$
确实在 (1) 取 $z_e=t f_e$，读前两阶系数。于是
$$
     \mathbb E\left(\sum_{e,a}f_e\varepsilon_{e,a}
                                   -\sum_i B_i T_i\right)^2
                               =\sum_e f_e^2\mathbb E k_e .
$$
条件于图和圈色，左侧括号的条件均值是 $\sum_\gamma \varepsilon_\gamma$ 加权的 (3) 中括号，因每支箭有一半机会入选。用条件 Jensen 再平均独立圈色即得。

三维齐次周期图，体积 $V$，记
$$
                      p_\gamma=\frac1V\sum_i\frac{n_i(\gamma)}{n_i+2}.
$$
$\sum p_\gamma\le1$。在任一紧温区，
$$
      \mathbb E\sum_\gamma(\ell_\gamma/V-12\beta p_\gamma)^2
                              \le C/V ,                              \tag{4}
$$
因为 $\mathbb E k_{ij}=\beta(1+\mu(s_i\cdot s_j))\le2\beta$。此式同时控制所有圈，未要求有序。

## 正场开迹与不同标号的终止

回到非负轴场，记 $M_i=\mu T_i$，$G(i,x)=\mu(Y_iY_x)$。对从 $g$ 到 $i$ 的每一标号场箭作一次起始标记。令 $D_{i,x}$ 为其中在 $x$ 处返回 $g$ 且返回时使用的**场副本与出发时不同**的标记数，$A_{i,e}$ 为全部这类起始标记的开迹上对无向边 $e$ 的总通过次数。$A$ 计所有起始标记，不限制终止副本。则
$$
 \boxed{\begin{aligned}
           \mathbb E D_{i,x}&=2 h_i h_x G(i,x),\\
           \mathbb E A_{i,e}&=2 h_i J_e\,[G(i,x)+G(i,y)]
                                                      \qquad(e=xy).
 \end{aligned}}                                                     \tag{5}
$$
将起始箭的初始正色改成负色，按双射传下去，至被标记的离开箭才从负色切回正色，其余配对不改。双射使含起始标记的那段路径唯一。第一式末步在另一枚场副本上切回，允许 $x=i$，因副本不同，两个编号选择抵消两个阶乘。用 $\zeta=Y+\mathrm i Z$，对应插入分别为 $\zeta_i/2,\bar\zeta_x/2$，再乘 $4 h_i h_x$ 得第一式。第二式在 $x\to y$ 或 $y\to x$ 的一支箭上切回，另一支箭照原样积分。两项相加的插入为 $(\bar\zeta_x+\bar\zeta_y)/2$，这是 (1) 的同一反对易关系用非对角矩阵单位。即使开迹还使用另一方向的同一副本，反向恢复仍唯一。乘 $4h_i J_e$ 给出第二式。

标记起始总数均值为 $h_i(1+M_i)$。由 Ward 式 $\sum_x h_x G(i,x)=M_i$，同一场副本终止的均值恰为 $h_i(1-M_i)$。在齐次场 $h>0$ 和三维齐次周期图中，按起始箭计权、归一后的开迹，
$$
          \Pr(\text{终止副本不同})=\frac{2M}{1+M},\qquad
          \mathbb E\ell=\frac{12\beta M}{h(1+M)} .                 \tag{6}
$$
而若 $e=xy$，按 $A_{i,e}$ 与 $D_{i,x}+D_{i,y}$ 各自乘权归一后，整图普通副本数 $K$ 的均值差为
$$
      \mathbb E_{A_{i,e}}K-\mathbb E_{D_{i,x}+D_{i,y}}K=1 .
$$
这是在同一有限图上对 (5) 两项之比 $\beta/h$ 取对数温度导数。它与[普通球面开链的远点比较](point.md)用的是不同的图。这里仍可能由起始标记中走到另一枚场副本的比例趋零而失序，此比例不能从远处的比值中恢复。
