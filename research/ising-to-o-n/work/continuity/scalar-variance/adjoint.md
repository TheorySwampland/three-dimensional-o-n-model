# 标记终点的两个互伴随输运算子

采用[逐坐标角度输运](transport.md)的有限图和记号，$\ell_i,r_i>0$，固定其余分量 $U$，$\rho_i>0$。在角的开区间内置
$$
 \begin{aligned}
 v_i&=M_iN_i,\qquad
 A_{ij}=J_{ij} b_i N_i a_j M_j,\qquad
 q_i=\ell_i b_iN_i,\qquad q'_i=r_i a_i M_i,\\
 u_i(f)&=M_i[\ell f]/M_i,\qquad z_i(f)=N_i[r f]/N_i .
 \end{aligned}
$$
$u(f)$ 和 $z(f)$ 分别是两色标记终点的条件平均。特别地 $0\le f\le1$ 时它们都在 $[0,1]$。以下公式也可视为[两个角导数与移根](../../embedding/association/adjoint.md)在非负外场下加入端点的版本。

在带点标号的函数上定义
$$
 \begin{aligned}
       (B P)_i&=-v_i\partial_iP_i+\sum_j A_{ij}(P_i-P_j)+q_iP_i,\\
       (B'P)_i&= v_i\partial_iP_i+\sum_j A_{ji}(P_i-P_j)+q'_iP_i .
 \end{aligned}
$$

**公式。** 对光滑有界测试，以 $\sum_i\mathbb E_t P_i Q_i$ 为内积，$B'$ 与 $B$ 互伴随。并有
$$
           B u(f)=q f,\qquad B'z(f)=q'f .                            \tag{1}
$$
对 $p=u(f)$ 有能量式
$$
 \boxed{\quad
 \mathbb E_t\sum_{i,j}A_{ij}(p_i-p_j)^2
      +\mathbb E_t\sum_i(q_i+q'_i)p_i^2
               =2\mathbb E_t\sum_i q_i f_i p_i .                    \tag{2}
       \quad}
$$
对 $z$ 交换两套系数。若 $\ell_i=h_i\cos\alpha,r_i=h_i\sin\alpha$，$0<\alpha<\pi/2$，则用完整自旋期望有
$$
  \boxed{\qquad
    \mathbb E\sum_i q'_i g_i u_i(f)
       =\mathbb E\sum_i q_i f_i z_i(g)
       =\sin\alpha\cos\alpha\sum_{i,j}h_i g_i K^\circ_{ij} h_j f_j .
     \qquad}                                                        \tag{3}
$$

**证明。** 若角密度为 $p(t)$，则对[乘积分部积分](transport.md#二乘积的散度)中的 $d=\ell,e=r$ 在单点保留边项，得到
$$
          p^{-1}\partial_i(p v_i)
                        =q'_i-q_i+\sum_j(A_{ji}-A_{ij}).
$$
边界处 $v_i=0$，分部积分即得伴随式。对 $u_i$ 用[标记展开 (6)](transport.md#一带终点标签的-ising-符号)取商，
$$
 \partial_{a_i} u_i(f)
    =\frac{\ell_i(f_i-u_i(f))
               +\sum_j J_{ij} a_j M_j(u_j(f)-u_i(f))}{M_i}.
$$
乘 $b_i v_i$ 给第一式，第二式同理。由于 $\ell_i,r_i>0$，分子 $M_i[\ell f]$ 与分母 $M_i$ 在 $a_i=0$ 处都可除以 $a_i$，分母除完后严格正，因 $M_i\ge\tanh(\ell_i a_i)$。第二色相同。故可将条件平均本身作为测试。对 (1) 以 $p=u(f)$ 求内积，用 $B+B'$ 算对称部得 (2)。(3) 直接由 $K^1,K^2$ 的对称性及[平均核](transport.md#三平均后的标记路)得到。

## 一种不需要逆磁化矩的能量比较

对 $0\le f\le1$，$q_i f_i u_i(f)$ 中的 $q_i$ 一般不等于 (3) 的 $q'_i$。但两套算子还满足
$$
 \boxed{\quad
     \mathbb E_t\sum_{i,j} A_{ij}
          \big[(u_i-u_j)^2 z_i+(z_i-z_j)^2 u_j\big]
        +\mathbb E_t\sum_i (q_i u_i+q'_i z_i)u_i z_i
             \ \le\ 4\,\mathbb E_t\sum_i q_i f_i z_i .
 \quad}                                                             \tag{4}
$$
此处 $u=u(f)$、$z=z(f)$。

事实上
$$
       (Bu^2)_i=2q_i f_i u_i-q_i u_i^2-\sum_j A_{ij}(u_i-u_j)^2.
$$
与 $z$ 求内积得
$$
 \mathbb E_t\sum_{ij} A_{ij} z_i(u_i-u_j)^2
  +\mathbb E_t\sum_i(q_i z_i u_i^2+q'_i f_i u_i^2)
               =2\mathbb E_t\sum_i q_i f_i u_i z_i .
$$
对 $B'z^2$ 与 $u$ 同样计算，相加并使用 $0\le u,z\le1$ 及
$\mathbb E_t\sum_i q_i f_i z_i=\mathbb E_t\sum_i q'_i f_i u_i$，
即得 (4)。特别地，$w_i=u_i z_i$ 满足
$$
             \mathbb E_t\sum_{ij} A_{ij}(w_i-w_j)^2
                   \le 8\,\mathbb E_t\sum_i q_i f_i z_i ,
$$
因为 $w_i-w_j=z_i(u_i-u_j)+u_j(z_i-z_j)$。右侧在同向场下可直接用 (3)。
