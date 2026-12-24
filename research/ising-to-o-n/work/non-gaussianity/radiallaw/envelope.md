# 删小半径后的方差上确界和异圈判据

**研究推导，待复核。** 取[两轴倾斜](pressure.md)的任意有限图及 $N\ge3$，非负实权 $h$。半径平方表记为 $q\ge0$，自旋已含半径。写
$$
     D=\sum_i h_i(s_i s_i^{\mathsf T}-q_i I/N),\quad L=\|D\|,\quad
     Q=D_{12},\quad B=-D_{11}-D_{22},\quad
     F(q,t)=\langle e^{tB}\rangle_q,\quad K(q)=\langle Q^2\rangle_q .
$$
在每一份给定的 $q$ 下原图均为零场。令
$$
         K_*(q)=\max_{0\le u\le q} K(u) .
$$
则对 $K(q)>0$，有
$$
       \boxed{\qquad
        \left\langle \exp(c_N L/\sqrt{K_*(q)})\right\rangle_q
                         \le C_N .\qquad}                             \tag{1}
$$
只要 $K_*(q)\le C K(q)$，便可取得原图真实标准差单位的小指数矩。本页未证明这个额外条件。下文还可用原图无色圈的一个联合矩条件替代。

## 标记一枚活跃圈

设 $\mathcal L$ 为[不计圈强度的裸圈测度](../insert/sample.md#真空圈的大小)，在圈上记实际时间表为 $T$、$\ell=h\cdot T$，非负表 $v$ 的径向配分为
$$
          Z_{\rm rad}(v)=Z(v)\prod_i v_i^{N/2-1} ,
$$
只在全部坐标严格为正时使用，别处取零。这里 $Z$ 只含方向积分。论证先取 $q>0$。若有零坐标则直接删去相应格点和边。定义正核
$$
        M(q,dT)=\frac{\ell^2}{4}
                \frac{Z_{\rm rad}(q-T)}{Z_{\rm rad}(q)}\,\mathcal L(dT) .
$$
有
$$
       \boxed{\quad
       \langle Q^2 e^{tB}\rangle_q
        =\int M(q,dT)\,e^{-(1-2/N)t\ell}F(q-T,t),
          \qquad \int M(q,dT)=K(q) .\quad}                            \tag{2}
$$

确实前两根实轴均带 $-th$ 势，按[两条路的配分比](../twoplane/tilt.md#负二次势和两条路)，在一张表上把两点各自的第一轴相连、第二轴相连，给 $1/4$ 乘两条带衰减的裸路和余图带势配分。该页只给第一轴加势时的变换，改成给两根均加势就是把对应的两个逆矩阵都改成带势的。将两路接起来，按标记位置 $i,j$ 乘 $h_i h_j$ 求和，正是 $\ell^2\mathcal L$。也可直接对时间表作 Laplace 变换，记 $A=\operatorname{diag}(S)-J/2$，$H=\operatorname{diag}(h)$，则
$$
      \int \ell^2 e^{-S\cdot T}\mathcal L(dT)
                 =\operatorname{tr}(A^{-1}HA^{-1}H) ,
$$
即 $-\log\det(A+uH)$ 对 $u$ 的二次导数在零的值。这包括零步圈和同点两标记。两根轴显式衰减为 $e^{-t\ell}$，中心化时补回 $e^{(2/N)t\ell}$，得 (2)。

## 取到最大压强的图

由[整体转动下界 (3)](pressure.md#整体转动的下界)，
$$
     F(u,t)\le e^{\sqrt2}
          +C_N t^2\int M(u,dT)\,e^{-(1-2/N)t\ell}F(u-T,t).            \tag{3}
$$
固定 $t>0$，在紧长方体 $0\le u\le q$ 中取 $F(u,t)$ 的最大点，存在性由方向积分连续性。积分内的新压强至多为最大值，显式衰减至多为一。若 $C_N t^2 K_*(q)\le1/2$，该最大值便至多为 $2e^{\sqrt2}$。再由[整体旋转恢复矩阵](pressure.md#从一个压强到整个矩阵)得到 (1)。

## 只用原图的异圈量

取[给定全表 $q$ 的无色真空圈](../insert/sample.md#真空圈的大小)，每枚圈记 $\ell_\gamma=h\cdot T^\gamma$。定义
$$
        a_j(q)=\frac{1}{(2N)^j}\,
          \mathbb E_q^\circ \sum_{\gamma_1,\ldots,\gamma_j}^{\ne}
                                  \prod_{r=1}^j \ell_{\gamma_r}^2 .
$$
按有序互异编号求和，$a_0=1$，$a_1=K(q)$。若存在与图和权无关的 $C$ 使得
$$
                        a_j(q)\le C^j K(q)^j\qquad(j\ge1),            \tag{4}
$$
则 (1) 的 $K_*(q)$ 可换为 $K(q)$，常数再依赖于 $C$。

事实上按余表递推 $M$，配分比相消，$j$ 步总质量恰为 $a_j(q)$，因为无色圈的强度为 $N/2$。将 (3) 迭代 $k$ 步，放掉所有显式衰减，得
$$
     F(q,t)\le e^{\sqrt2}\sum_{j=0}^{k-1}(C_Nt^2)^j a_j(q)
           +(C_Nt^2)^k a_k(q)\max_{0\le u\le q}F(u,t).
$$
固定有限图送 $k$ 到无穷，便有结论。$K_*(q)\le C K(q)$ 蕴含 (4)。在不使用方差上确界时，(4) 只要求任意多枚互异圈，每枚恰取两标记，无须单圈高次矩。为取得指数矩还可把 (4) 放宽为仅在某个固定 $v>0$ 时有
$$
   \sum_{j\ge0}
     \left(\frac{C_N v^2}{2N K(q)}\right)^j
       \mathbb E_q^\circ \sum_{\gamma_1,\ldots,\gamma_j}^{\ne}
          \prod_{r=1}^j \left[
             \ell_{\gamma_r}^2 e^{-(1-2/N)v\ell_{\gamma_r}/\sqrt{K(q)}}\right]
                                  \le C' ,
$$
这里 $C_N$ 沿用 (3) 的常数。只需在迭代中保留显式衰减，非负级数收敛使末项趋零。
