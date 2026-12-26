# 两格距错配报告下的局部擦除

**条件原格定理，研究推导待复核。** 沿用[两张格表](mesh.md)的条件。给定 $B=V'_{A^c}+Z_{A^c}$，用相互独立的标准高斯 $\gamma_A$ 作 $A$ 内的参考。实际数据 $y$ 相对于此参考的条件密度记为 $G_*(B,y)$。取两份模型，先验可不同，各自按 $B$ 更新为 $\pi_B^1,\pi_B^2$。每份在 $A$ 上的信号为 $V^j_A$，可有不同掩膜。每份均满足[小盒计数和余量](mesh.md#两张格表)，实际输入本身亦然。

记 $\mathbb P$ 为实际 $B,y$ 给定后再独立取这两份模型的后验样本的联合概率。记 $\mathbb P_0$ 为保留实际 $B$，完全删去 $A$ 内的测量因子，直接按 $\pi_B^1,\pi_B^2$ 独立取样。两边均可在最后用同一个条件核生成其它辅助变量。该核和下文事件可读 $B$、两份自旋及共同的附加变量，不读 $y$。

## 对事件的双向比较

任给 $0<\rho<1$，有统一的 $C_\rho$ 使
$$
       \boxed{\qquad
           \mathbb P(E)\le C_\rho\,\mathbb P_0(E)^\rho,\qquad
           \mathbb P_0(E)\le C_\rho\,\mathbb P(E)^\rho .
        \qquad}                                                     \tag{1}
$$
只需两份模型各自有固定的内部余量，诸如远处端角、固定外部实场、外端权的差异可以保留。若模型的各单站信号矩阵满足 $v_i^*v_i=\lambda_i I$，每站完全在 $A$ 或 $A^c$ 中，则删去 $A$ 因子正是把这些站的实场置零，模型内部的最近邻键不变。一般跨界或单色时 (1) 比较完整的似然因子，含信号平方项。

设 $E_*$ 是在实际 $B$ 和独立 $y\sim\gamma_A$ 下的期望，$F(B,y)$ 为用实际两份似然更新后的事件概率。写
$$
          D_*=P^1_{B,1}(y)P^2_{B,1}(y),\qquad
                 J=\langle V^1_A,V^2_A\rangle.
$$
$\mathbb P(E)=E_*G_* F$。取 $\lambda=\sqrt\rho$。$0\le F\le1$ 及[密度正负矩 (2)](mesh.md#结论)给
$$
        E_*G_* F\le C_\lambda (E_*D_* F)^\lambda,\qquad
        E_*D_* F\le C_\lambda (E_*G_* F)^\lambda.
$$
例如第一式只需 $E_* G_*^{1/(1-\lambda)}D_*^{-\lambda/(1-\lambda)}$ 有统一上界。第二项用未归一的两份似然相乘，积掉 $y$ 得
$$
       E_*D_* F=\mathbb E_0[\mathbf1_E e^J],\qquad
       \mathbb E_0 e^{tJ}
          =E_* P^1_{B,\sqrt{|t|}}(y)
                 P^2_{B,\operatorname{sgn}(t)\sqrt{|t|}}(y)
                                  \le C_t
$$
对任意实数 $t$ 成立。故 $\mathbb E_0[\mathbf1_E e^J]$ 与 $\mathbb P_0(E)$ 也可用 $\lambda$ 幂双向比较，得 (1)。同样对 $[0,1]$ 取值函数成立。

## 命中和体积的交接

例如两份抽样后有命中事件 $H$ 和质量事件 $D$，满足
$$
           \mathbb P_0(D)\ge c\,\mathbb P_0(H),\qquad
     \mathbf1_D\le v^{-1}\sum_{x\in J_0} Z_x,
                                 \qquad Z_x\ge0 .
$$
第一项只要求在擦除后成立，第二项逐样本。则任取 $\alpha<1$，$\alpha>0$，
$$
   \boxed{\quad
        \mathbb P(H)\le C_{\alpha,c}
           \left(\frac1v\sum_{x\in J_0}\mathbb E Z_x\right)^\alpha .
         \quad}                                                     \tag{2}
$$
在 (1) 两次取 $\rho=\sqrt\alpha$ 即得。辅助路径可以经过盒外，只须生成核在给出自旋及 $B$ 后不使用被删去的 $y$。若擦除后用的核和原核不同，则须另给这个核的比较。(2) 没有预设 XY 存在 Ising 两值分歧簇，也没有在这里证明所需的无场命中转质量。

多份模型时也有 (1)，份数固定即可。此时 $J$ 换为两两内积之和，正负矩先按对用 Hölder，上界只需对各对重复上述计算。还可取一个固定数目小盒之并作 $A$，只要[局部计数](mesh.md#两张格表)的每盒余量及坐标平方和估计保持，使用 (5) 时按盒求和即可。
