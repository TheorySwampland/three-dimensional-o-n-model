# 次数速度的散度在远处有非负交量

在[全纯梯度](fock.md)上取显式的非负次数速度。把其散度按点分开后，每个交量都有两个非负部分和一个只通过共同邻点的负部分。两个源可以不同，也允许分别改变条件次数。全图界需要控制的负量因此比逐点二次矩少一部分。

## 单色端点

沿用该文的四分量图和 $x,y,E,\mathscr H,D_{i,a},K$。记 $p_i,q_i$ 为 $x_i,y_i$ 的次数，$\nu_i=p_i+q_i$。任一非负权 $l$ 的 $\phi_i^l(\nu)$ 取[该文递推 (4)](fock.md#只读总次数的速度)。以下先取 $l,r$ 都支在 $\mathcal B$。定义
$$
  P_l=\sum_{i\in\mathcal B}l_i x_i E,\qquad
  V_i^l(p,q)=\phi_i^l(\nu)e(p,q),\qquad
  X_i^l=D_{i,x}^* V_i^l \quad(i\in\mathcal B),
$$
第二式是全纯系数，$e(p,q)$ 是 $E$ 的相应系数。$l,r$ 不必耗尽 $h$，亦不要求它们被 $h$ 支配。由[全纯散度 (5)](fock.md#只读总次数的速度)按 $x$ 次数的两侧差分组，有
$$
    \sum_{i\in\mathcal B} X_i^l=P_l,\qquad
    D_{j,x} P_l=l_j E,\qquad
    \mathcal Z^{-1}\langle P_l,P_r\rangle=2l^\top K r .
                                                                    \tag{1}
$$
具体地，$E_x$ 的两侧次数相等，$D_{i,x}^*$ 在 $\mathcal B$ 侧使 $\mathcal B$ 的总次数减去 $\mathcal A$ 的总次数加一，另一侧减一。只保留加一部分，原来投影公式中的共轭项全部丢掉，故速度也去掉了 $1/2$。

定义
$$
        G_{ij}^{l,r}=\mathcal Z^{-1}\langle X_i^l,X_j^r\rangle ,
           \qquad i,j\in\mathcal B .
$$
这是实数。它的行和为 $2 r_i(K l)_i$，列和为 $2 l_j(Kr)_j$，由 (1) 及 $\mathbb E_{\mathbb P}\phi_i^l=2(Kl)_i$ 即得。

## 符号

对任意 $i,j\in\mathcal B$，有
$$
 \boxed{\begin{aligned}
  G_{ij}^{l,r}
   ={}&\mathcal Z^{-1}
          \langle D_{j,x} V_i^l,D_{i,x} V_j^r\rangle\\
    &+\delta_{ij}\,
       \mathbb E_{\mathbb P}[(2p_i+q_i+2)\phi_i^l\phi_i^r]\\
    &-\sum_{k\in\mathcal A}b_{ik}b_{jk}\,
       \mathbb E_{\mathbb P}\left[
          \frac{q_k+1}{(\nu_k+1)(\nu_k+2)}\phi_i^l\phi_j^r\right].
 \end{aligned}}                                                     \tag{2}
$$
前两行非负。因而 $i,j$ 没有共同邻点且 $i\ne j$ 时，$G_{ij}^{l,r}\ge0$。

确实，作一次分部得第一行和交换子。$i,j$ 同侧无直接作用，故交换子使用[两步公式 (2)](fock.md#梯度和至多两步的交换子)，同点偏导另有
$[\partial_x,\partial_x^*]=2p+q+2$。同点乘法的交换子为
$$
             [M_x,M_x^*]=\frac p{\nu+1}-\frac{p+1}{\nu+2}
                              =-\frac{q+1}{(\nu+1)(\nu+2)} .
$$
这给出所列等式。第一行每个向量的全纯系数都非正。事实上用 $D_{j,x} E=0$，
$$
 (D_{j,x} V_i^l)(p,q)
   =\sum_k b_{jk} e(p-e_k,q)
           [\phi_i^l(\nu+e_j)-\phi_i^l(\nu-e_k)]\le0 ,
$$
这里 $e_k$ 在第一参数中为 $x$ 次数的单位向量，在方括号中为总次数的单位向量，负次数项略去。每一项的符号来自 $\phi$ 对所有次数不增。因此第一行还是两组逐项同号系数的内积。

## 两个变化带

取逐层图，边只在同层或相邻层。先仍在上面的单色情形。$l,r$ 分别支在左、右端。对逐点实权 $f$ 定义
$$
 \begin{aligned}
   C_l(f)&=\tfrac12\sum_{i,j\in\mathcal B,\, k\in\mathcal A}
       (f_i-f_j)^2 b_{ik}b_{jk}\,
       \mathbb E_{\mathbb P}\left[
          \frac{q_k+1}{(\nu_k+1)(\nu_k+2)}\phi_i^l\phi_j^l\right],\\
   B_l(f)&=\frac1{2\mathcal Z}\sum_{i,j\in\mathcal B}
      (f_i-f_j)^2 \langle D_{j,x}V_i^l,D_{i,x}V_j^l\rangle .
 \end{aligned}
$$
取 $0\le f,g\le1$，在左端为 $0,1$，右端为 $1,0$。设 $1-f$ 和 $1-g$ 的支撑相距大于二，例如 $f$ 在左侧的一条带从零上升至一，$g$ 在右侧的另一条带从一降到零。则
$$
 \boxed{\qquad 2l^\top K r
   \le\sqrt{[C_l(f)-B_l(f)] [C_r(g)-B_r(g)]} .\qquad}               \tag{3}
$$
事实上，写 $X^l(f)=\sum_i f_i X_i^l$。由行列和及 (2)，
$$
   \mathcal Z^{-1}\|X^l(f)\|^2
       =-\tfrac12\sum_{ij} (f_i-f_j)^2 G_{ij}^{l,l}
       =C_l(f)-B_l(f).
$$
又由行列和，
$$
    \mathcal Z^{-1}\langle X^l(f),X^r(g)\rangle
            =2l^\top K r+\sum_{ij}(1-f_i)(1-g_j)G_{ij}^{l,r}
            \ge2l^\top K r .
$$
这里余项的符号正好允许作所需的上界，Cauchy 即得 (3)。

## 两端含两种格点

当 $l,r$ 可同时读 $\mathcal A,\mathcal B$ 时，把 $V_i^l,X_i^l$ 依旧按第一节定义，只将点标号扩到整个图。令 $\widetilde C_l(f),\widetilde B_l(f)$ 为上面的式子把两侧角色互换后再与原式相加。此时 $i,j$ 不同侧的 $G_{ij}^{l,r}$ 精确为零，因两个 $X$ 的两侧次数差不同。同侧仍满足 (2)，不涉及源支撑。全图和则变成 $2\Pi[(l\cdot U)E]$。因此当 $l,r$ 支撑相离，且 $f,g$ 在左右端的一步邻域分别取 $0,1$ 及 $1,0$，同样的计算给出
$$
 \boxed{\quad
   4 l^\top K r
       \le\sqrt{[\widetilde C_l(f)-\widetilde B_l(f)]
                 [\widetilde C_r(g)-\widetilde B_r(g)]} .
       \quad}                                                        \tag{4}
$$
这里的行列和只需知道支在相应端的一步邻域，由[投影后的梯度](fock.md#梯度和至多两步的交换子)即可。总和用[投影交量 (1)](fock.md#波函数和端点投影)。

因而在原柱的[条件四分量图](fock.md#原柱上的判据)上，取宽度与 $n$ 同阶的两个线性变化带，(4) 在实际样本平均后仍成立，只需在两个方括号内分别取平均。这给出了逐点二次矩以外的检验。即使 $\phi_i^l$ 的二次矩很大，也只能使用通过同一邻点的乘积，还要扣去全部非负的次数差分交量。

## 给定场平面次数

(2) 的每个等式和符号在固定任意一份 $q$ 后仍成立，归一化改为对应的条件模方。因为 $D_{i,x}$ 及其伴随不动 $q$，投影到固定 $q$ 与它们交换。此时 $x$ 律是在第 $i$ 个单位圆盘用先验密度正比于 $(1-|x_i|^2)^{q_i}$，再乘 $|E_x|^2$，用 $K(q)$ 表示该图 $U$ 的二点数。投影前后的两端交量仍相同，因各个圆盘的先验仍独立。因此 (3)、(4) 在固定 $q$ 时同样成立，仅将左边的 $K$ 换成 $K(q)$ 并相应条件化右边。特别这里允许按 $q$ 选择变化带。与[只固定无场次数](occupancy.md#删去一组次数)不同，此处 $\phi_i^l$ 对给定 $q$ 的均值未必有常数上界。

还可在 (2) 中把一方的 $\phi_i^l$ 改成任一有界、对 $p$ 逐项不增的非负函数，整式用相应的 $V$ 及速度后仍成立，首行仍非负。这使局部负项中的乘积能改用一个有界因子。不过 (3)、(4) 还用到了两个方向的行列和，单纯截断一个速度不保持这种支撑性质。当前没有把这种局部改进传到全部端点交量。
