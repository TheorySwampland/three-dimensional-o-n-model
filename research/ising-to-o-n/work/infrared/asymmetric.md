# 不同信噪比下的角分数

沿用[四元数副本](sharpness/quaternion.md)的有限图。两个副本乘高斯变量的系数可反向变化，保持配分和原球面模型不变。以下把高斯梯度的量级单独控制到角容量，余项是与物理角流的一项协方差。

## 高斯插值

记 $B(g)$ 为各 $\sqrt{J_e}\bar g_i g_j$ 和 $\sqrt{H_i}g_i$ 的直和，$\Lambda=|B(g)|^2$ 为常数。边按 $e=ij$ 定向一次。写
$$
 F_t(G)=\int \exp\!\left(e^{-t}G\cdot B(g)
                         -e^{-2t}\Lambda/2\right)\,dg,\qquad t\in\mathbb R ,
 \quad d\mu_t=\frac{F_tF_{-t}}{\mathcal Z}\,d\rho.
$$
$\mathcal Z=\int F_0^2d\rho$。用 $\mathbb E_t$ 对这个概率及其下给定 $G$ 后两个条件独立的副本 $g,h$ 求平均，$g$ 用 $F_t$，$h$ 用 $F_{-t}$。积分去掉 $G$ 后得到
$\exp(B(g)\cdot B(h))\,dg\,dh/\mathcal Z$，与 $t$ 无关。给定 $g,h$ 后 $G$ 是均值 $e^{-t}B(g)+e^tB(h)$、协方差为单位的高斯。

令 $D$ 是右端标签的角导数，$s_t=D\log F_t$，
$A(t)=\mathbb E_t s_t^2$。记 $\mathscr L=\Delta_G-G\cdot\nabla_G$。则
$$
 \boxed{\quad
  \mathbb E_t(s_ts_{-t})=\Gamma,\qquad
  A(0)=\Gamma,\qquad
  -A'(t)=2\mathbb E_t|\nabla_G s_t|^2 .
 \quad}                                                              \tag{1}
$$
每边、每场两份指数的交叉项不变，第一式由[端角二次项](sharpness/quaternion.md#端角与高斯散度)直接得到。也可用 $\partial_t F_t=\mathscr L F_t$，$D$ 与 $\mathscr L$ 对易，故 $\int (DF_t)(DF_{-t})d\rho$ 不变。求导 $A(t)$ 时使用
$$
  \partial_t(F_t s_t^2)=\mathscr L(F_t s_t^2)-2 F_t|\nabla_G s_t|^2 ,
$$
再由 $\mathscr L$ 的对称性消掉 $\partial_t F_{-t}$ 项。所有有限 $t$ 区间上被积函数及所需导数都至多按 $e^{C(1+|G|)}$ 增长，可直接逐次分部积分。对任一固定的有界 $g$ 函数 $M(g)$ 的条件均值 $M_t(G)$，同样有
$$
     -\frac d{dt}\mathbb E_t |M_t(G)|^2
             = 2\mathbb E_t |\nabla_G M_t(G)|^2.                       \tag{2}
$$

## 角流与未消去的项

取 $H=L+R$，两端支撑不交，$f$ 在左端为零右端为一。记 $d_e=f_i-f_j$，$a$ 为所用纯虚单位，
$$
 C_e(g)=\sqrt{J_e}d_e\bar g_i a g_j,\qquad
 W_t=e^{-t}\mathbb E_t[C(g)\mid G],\qquad
 {\cal D}=\sum_e J_e d_e^2,\qquad
 Q_f=\sum_{e=ij} J_e d_e^2\langle T_iT_j-Y_iY_j\rangle .
$$
$C$ 和 $W_t$ 在场坐标上为零。由[高斯散度公式](sharpness/quaternion.md#端角与高斯散度)及 (2)，
$$
 s_t=G\cdot W_t,\qquad
  \nabla_\rho^*(F_t W_t)=F_t s_t,\qquad
  \mathbb E_t|W_t|^2\le e^{-2t}Q_f \quad(t\ge0).                       \tag{3}
$$
定义真实的左乘角流
$$
        J_f=C(g)\cdot B(h)
           =\sum_{e=ij}J_e d_e\operatorname{Re}(\bar s_j\bar a s_i),
             \qquad s_i=g_i\bar h_i.
$$
本页带顶点下标的 $s_i$ 是单位四元数，带实参数的 $s_t$ 是高斯角分数。两份副本条件独立，故
$$
 W_t\cdot\nabla_G\log F_{-t}=\mathbb E_t[J_f\mid G].
$$
特别地，对于 $\varepsilon=\pm1$，
$$
    \mathbb E_t(s_t s_{\varepsilon t})
      =\mathbb E_t(J_f s_{\varepsilon t})
         +\mathbb E_t(W_t\cdot\nabla_G s_{\varepsilon t}).             \tag{4}
$$
这是把 (3) 的散度对 $s_{\varepsilon t} F_{-t}$ 积分。不能直接去掉第一项。

## 积分预算

逐样本有
$$
 A(t)\le e^{-2t}{\cal D}+\mathbb E_t J_f^2
       = e^{-2t}{\cal D}
          +\sum_{e=ij}J_e d_e^2\langle s_i\cdot s_j\rangle-\Gamma
       \le (1+e^{-2t}){\cal D}.                                      \tag{5}
$$
先对 $e^{-t}G\cdot C(g)$ 给定 $G$ 作 Jensen，随后给定两副本。与 $B(g)$ 的内积为零，均值恰为 $J_f$，噪声方差为 $e^{-2t}{\cal D}$。物理角流方差的等式由右端场转角的二阶导数得到。将这个转角以 $f$ 为速度剖面改入边中，左乘 $e^{\pm t d_e a}$。对数配分二阶导数为 $-\Gamma$，一阶插入是正负号下的 $J_f$，二阶插入为负的加权点积。故有 (5)。

现在 (1)、(3)、(4) 及 Cauchy 给出
$$
 \begin{aligned}
 \int_0^\infty e^{2t}
     |A(t)-\mathbb E_t(J_f s_t)|^2\,dt
     &\le \tfrac12 Q_f\Gamma,\\
 \int_0^T e^{2t}
     |\Gamma-\mathbb E_t(J_f s_{-t})|^2\,dt
     &\le \tfrac12 Q_f[A(-T)-\Gamma]\\
     &\le \tfrac12 Q_f(1+e^{2T}){\cal D}.                             \tag{6}
 \end{aligned}
$$
尤其在任一 $[u,u+1]$，$u\ge0$，第二行去掉指数权重后的积分至多为 $C Q_f{\cal D}$，常数不随 $u$ 变。取不同边或场的变化速度 $\tau_e\ge0$ 也成立，即在对应坐标将 $t$ 换成 $\tau_e t$，并以 $\tau_e$ 加权 (1)、(2) 的梯度平方。特别地，若 $d_e\ne0$ 的边都取 $\tau_e=1$，其它边和场任取零或一，上述各上界原样适用。这里的第二份副本在同一坐标取相反参数。

这也允许同时在另一条不相交的带中保留固定的预算。若另有剖面 $f'$ 的所有非零差分处都取 $\tau_e=0$，则 (5) 改用 $f'$ 可得 $A(-T)\le2{\cal D}'$，从而
$$
 \int_0^\infty e^{2t}
     |\Gamma-\mathbb E_t(J_f s_{-t})|^2\,dt
                       \le Q_f{\cal D}'.                             \tag{7}
$$
式 (7) 没有给 $\Gamma$ 本身的一致上界。它强制剩余角流在大信噪比时恢复全部配对。

## 原模型的平均

取[四维子空间](sharpness/quaternion.md#四维子空间)中的场。固定其余分量后使用 (6) 并将 $Q_f$ 保留到最后取平均，仍有
$$
 \int_u^{u+1}
   \left|b^2 L^{\mathsf T} K R
              -\mathbb E_{\rm ext}\mathbb E_t(J_f s_{-t})\right|^2dt
 \le C b^2\left(\sum J_e d_e^2\right)
             \left(\sum_{e=ij}J_e d_e^2 z_i z_j\right).
$$
这里右边、$K$ 及 $z=K(L+R)$ 用原模型的量，左边混合期望中的 $J_f$ 则是条件四维模型的角流。使用了条件半径至多一和[全模型上的伴随矩 (7)](sharpness/quaternion.md#四维子空间)。两项都在宏观厚层里线性插值时，第一项的和为 $O(A/n)$。这保留了第二项中两端响应的乘积，但尚需控制角流与高斯角分数的配对。
