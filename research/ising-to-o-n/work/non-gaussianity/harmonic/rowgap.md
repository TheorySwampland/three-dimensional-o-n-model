# 带同号臂的逐位置余量与两侧同过割

**研究推导，待复核。** 沿用[镜面上的三个数](screen.md#半图的三个非负数)的任意分量有限图、半图记录 $\xi$、非负窗 $u$、整数 $m\ge0$、$\nu,\psi,dM$，记 $B=\{i:u_i>0\}$。以下给出带重数的协方差式及实际触面量的二次矩。写
$$
   K_j=\left\langle z_u^j\bar z_{\theta u}^j\right\rangle,\quad K_0=1.
$$

## 确定性和自选探针

固定一份记录。取 $A(u,i)=\nu(z_u\bar z_i)$。以 $L_{ij}$ 表在该份记录中新增的 $z_i,\bar z_j$ 两腿只在开半图彼此直接相接的质量，按 $\psi$ 归一；$L$ 非负对称，前文的数值 $L$ 等于这里的 $u^\top L u$。置
$$
       a_i=\frac{A(u,i)}{m+1},\qquad
       M_{ij}=\mathbf1_{\{i=j\}}a_i/u_i,\qquad
       C_{ij}=2\operatorname{Cov}_\nu(Y_i,Y_j) \quad (i,j\in B).
$$
有
$$
 \boxed{\begin{gathered}
            D=M-C\succeq0,\qquad P=M-L\succeq0,\qquad Pu\ge0 ,\\
            u^\top D u=D_0,\qquad u^\top P u=R .
 \end{gathered}}                                                     \tag{1}
$$
为证首式，给任意实列 $v$，取 $r_i=v_i^2/u_i$ 于 $B$，其余位置均补零。按[约去多重零点](screen.md#半图的三个非负数)使用源
$$
                  -\mathrm i t(z_u+\bar z_r)+2tY_v .
$$
每点都是闭锥方向。最低阶仍给 $(-\mathrm i t)^m\psi/m!$，二阶中的 $A$ 改成 $A(u,r)$，得到
$2\operatorname{Var}_\nu Y_v\le A(u,r)/(m+1)$。若用任意实向量列 $v_i$ 和 $V_i$ 的点积，同时令 $r_i=|v_i|^2/u_i$，同样得到整个可见块的估计。另一方面 $a_i\ge(Lu)_i$ 仍由负 $i$ 腿有 $m+1$ 个可选 $u$ 伙伴得到。故
$$
  v^\top P v=
       \sum_i u_i(a_i-(Lu)_i)(v_i/u_i)^2+
       \tfrac12\sum_{ij}u_i L_{ij}u_j(v_i/u_i-v_j/u_j)^2\ge0.
$$

特别，虽可在每份记录上挑一组有号系数，仍有
$$
 \boxed{\quad
    \int\sup_{\sum_i a_i v_i^2/u_i\le1}
        \left|\sum_i v_i\left(
         a_i-2\operatorname{Cov}_\nu(Y_i,Y_u)\right)\right|^2\,dM
           \le \frac{K_{m+1}}{m+1}.
   \quad}                                                          \tag{2}
$$
确实逐份在 $D$ 上应用 Cauchy，且 $D\preceq M$，再用[余量的积分](screen.md#两份积分的精确单位)。这里的 $M$ 是矩阵，$dM$ 仍是记录测度。将协方差行换成直接路行的版本右边为 $m! T_m(u)$，用 $P\preceq M$ 的**非负列**版本即可：$Pu\ge0$，上确界处可将 $v$ 取为非负，而 $v^\top L v\ge0$ 在此时成立。没有使用 $L$ 在全空间的半正定性。

## 额外两腿的精确平方

给 $T_m(u)$ 中的 $u\to u$ 路另加一条 $\theta u\to\theta u$ 路，二者都须经过割边，余下仍是 $m$ 条 $u\to\theta u$ 有编号路。全部路共用实际时间，记这份联合质量为 $T_m^{(2)}(u)$。令
$$
                     Q=2\nu(Y_u^2)-u^\top Lu .
$$
在半图上 $Q$ 可以有号。则
$$
 \boxed{\begin{aligned}
       \int R^2\,dM &= m! T_m^{(2)}(u)+
                     \frac{K_{m+2}}{(m+1)^2(m+2)},\\
       \int RQ\,dM &=m! T_m^{(2)}(u),\\
       \int Q^2\,dM &=m! T_m^{(2)}(u)+
                     \frac{2K_{m+2}}{(m+1)(m+2)} .
 \end{aligned}}                                                     \tag{3}
$$
特别
$$
       \int (D_0-2M_Y^2)^2\,dM
         = \frac{2m+3}{(m+1)^2(m+2)}K_{m+2}.
$$

证明按[两侧接合 (5)](../onset/charge.md#穿边表)作配对。在左半图 $R\psi$ 的额外负腿和 $m+1$ 枚正腿中去掉负腿直接接到开半图某一正腿的全部项，再除 $m+1$。$Q\psi$ 的额外两枚可见腿取 $\sqrt2 Y$，同样去掉它们在开半图内直接接通的项。这里的直接相接均不允许接边界场或惩罚。撤掉直接项后，拼回两半时按容斥留下相应的路过割。确实对于两枚可见腿，先恢复完整配对再减去未过割的路径，给定跨边高斯变量后未过割的路只在内部走，不碰任何跨边因子。在直接项中恢复整张图仍要把跨边的场和二次项同时放在余半径上。

三种乘积中，两对额外腿各自在本侧配成一条过割路时，均得 $m! T_m^{(2)}$。对 $R$ 侧，从其 $m+1$ 个同侧伙伴中任选，正好抵掉分母。若按 $RQ$，可见两腿只能彼此相接，没有其它项。若按 $R^2$，还可让左侧唯一负腿接右侧唯一正腿，余下 $m+1$ 枚左正腿和右负腿任意排列。每份全跨配法的质量为 $K_{m+2}/(m+2)!$，再除两次 $m+1$，得首行。若按 $Q^2$，全跨项有两种可见配法和 $m!$ 种角配法，每一份仍有相同质量。这给出第三行。最后用 $R-Q=D_0-2M_Y^2$ 即可。

因而一项只用真实路径的充分条件为
$$
        m! T_m^{(2)}(u)\lesssim_m K_{m+2},\qquad
        m!T_m(u)\lesssim_m\sqrt{K_m K_{m+2}}
                              \lesssim_m K_{m+1},                   \tag{4}
$$
其中第一式是待证输入，第二式由第一式、(3) 和 Cauchy 给出，末步为[同根次数对数凹性](../slow/quartic.md#在剩余背景上移动次数)。这把[迟返判据](screen.md#一项充分条件)转到同一真实图上两条路各自过割的事件，未假定它们独立。
