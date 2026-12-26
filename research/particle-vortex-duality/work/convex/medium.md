# 空间变动质量下的弱场与给定散度

**研究定理，推导待复核。** 用[任意偶周期的局部平衡](unrestricted.md)。固定 $t$，$u\in C_c^\infty(\mathbb R^3)$ 实值，记 $m(x)=t+u(x)$。实矢量窗 $F$ 光滑紧支，$f$ 为[中性面积增长散度](../current/transport.md#结论)。每个 $\alpha>0$ 取一张给出 $\alpha f$ 的点阵，允许仅用互离单位荷。按所引次序，记
$$
 K_m(\alpha)=\lim L^{-3}\log
   \frac{\Xi_{q_{\alpha,L},t}
         [\exp\{-T_N(u(\cdot/L))/(2e)+\alpha L^3Y_L(F)\}]}
        {\mathbb E_{t,0}\exp\{-T_N(u(\cdot/L))/(2e)\}} .
$$
分母与分子用同一热中心，分子包含所有点乘子，故实际是在质量表 $m$ 上取无荷、无磁源配分为基准。先保持 $\alpha$ 固定取此极限，再改变 $\alpha$。由[位置依赖压强 (3)](equilibrium.md#磁窗倾斜下的固定物理读数)及局部热场的等价替换，
$$
      K_m(\alpha)=
        \max_{\operatorname{div}v=\alpha f}
               \left\{\alpha\langle F,v\rangle-
                                  \int A(m(x),v(x))\,dx\right\}.     \tag{1}
$$
写 $v_\alpha$ 为任一最优场。归一带荷倾斜律仍有相应的好大偏差，与最优集不交的闭集具有严格正代价。

## 两个二次极限

置
$$
           \sigma(x)=c_e^2 w_{m(x)+},\qquad c_e=e/(2\pi).
$$
零系数上约定 $|v|^2/\sigma$ 在 $v=0$ 为零，否则为正无穷。则
$$
 \boxed{\begin{aligned}
   \lim_{\alpha\downarrow0}\alpha^{-2}K_m(\alpha)
       &=\sup_{\operatorname{div}v=f}
                  \left\{\langle F,v\rangle-\frac12\int |v|^2/\sigma\right\}\\
       &=\inf_{\phi\in C_c^\infty}
                  \left\{\langle f,\phi\rangle+
                              \tfrac12\int\sigma|F+\nabla\phi|^2\right\}.
 \end{aligned}}                                                      \tag{2}
$$
允许两边同时为 $-\infty$。有限时第一行有唯一最优场 $v_*$，所有 $v_\alpha/\alpha$ 在 $L^2$ 中强趋于 $v_*$。在 $\alpha\to\infty$ 的另一端，上述两式和强收敛仍成立，将 $\sigma$ 换成常数 $c_e^2$，此时结果总为有限。

这给真实磁窗在先长波、后变幅度时的确定读数。具体地，在 (2) 有限时，$Y_L/\alpha$ 在给定任一有限组光滑紧支测试上依概率趋于 $v_*$ 的读数，且所有固定次矩收敛。对任一固定容差及充分小的固定 $\alpha$，所有最优场的重标读数已在目标邻域内，大偏差给严格正的体积率。固定 $\alpha$ 的更高指数矩给尾控制，故可取内上、下极限。这里没有在 $\alpha$ 与 $L$ 相对速度任意时使用该集中结论。

## 加权梯度投影

令 $\mathcal H$ 为 $L^2$ 中所有 $\sqrt\sigma\nabla\phi$ 的闭线性包。有限性恰要求
$$
                |\langle f,\phi\rangle|
                         \le C\|\sqrt\sigma\nabla\phi\|_2
                          \qquad(\phi\in C_c^\infty).              \tag{3}
$$
若有限，则有唯一 $r_f\in\mathcal H$ 使 $\langle r_f,\sqrt\sigma\nabla\phi\rangle=-\langle f,\phi\rangle$。于是
$$
            v_*=\sqrt\sigma\big(r_f+\Pi_{\mathcal H^\perp}
                                           (\sqrt\sigma F)\big).
$$
确实写 $v=\sqrt\sigma\,r$，$r$ 在 $\sigma=0$ 上取零，散度条件正是 $\Pi_{\mathcal H}r=r_f$。逐项配方即得 (2) 的第二个等号及所写公式。若 (3) 失败，没有有限费用可行 $r$，在第二行沿梯度缩放也得到 $-\infty$。特别 $f=0$ 时恒有
$$
             \lim_{\alpha\downarrow0}\alpha^{-2}K_m(\alpha)
                       =\tfrac12\|\Pi_{\mathcal H^\perp}
                                                   (\sqrt\sigma F)\|_2^2 .
$$

## 费用和强收敛

令 $A_\alpha(x,b)=\alpha^{-2}A(m(x),\alpha b)$，$G_\alpha(x,h)=\alpha^{-2}G(m(x),\alpha h)$。由[恒源的精确二次项](../guard/equality.md#结论)，逐点有
$$
        G_\alpha(x,h)\longrightarrow\sigma(x)|h|^2/2,\qquad
        A_\alpha(x,b)\longrightarrow |b|^2/(2\sigma(x)).
$$
且 $G_\alpha(x,h)\ge\sigma(x)|h|^2/2$，$A_\alpha$ 反向受极限二次型上控。故对每一份有限极限费用的 $v$，直接试 $\alpha v$ 得 (2) 第一个等号的下界。

对上界及紧性，同时处理 $\alpha\to\infty$，这时按[大密度及大源主项](../insertion/burden.md#结论)取相应常系数。两种次序下，任意 $b_i\to b$、$\alpha_i$ 取所需极限时都有
$$
        \liminf_i A_{\alpha_i}(x,b_i)\ge |b|^2/(2\sigma(x))
$$
因为可先在共轭中固定任一 $h$。大幅度下的试值下界还需注意支撑无穷问题。先在[有界紧支场上逼近](../insertion/frost.md#有限费率目标)，此处以纯二次函数作费用，只涉及 $L^2$ 逼近。固定近似后有 $A_\alpha(x,b)\le C(|b|+|b|^2)$ 对 $\alpha\ge1$ 成立，因而可用支配收敛。由 (3)，常系数下最优值有限。

设一列的重标值有有限下界。则 $u_i=v_{\alpha_i}/\alpha_i$ 有共同的 $L^2$ 界，因 $A_\alpha\ge |b|^2/(2c_e^2)$。提取弱收敛子列 $u_i\rightharpoonup u$，仍满足实际散度条件。对任意 $0\le d<1/(2c_e^2)$，有
$$
    \liminf_i\int [A_{\alpha_i}(x,u_i)-d|u_i|^2]
                   \ge \int [|u|^2/(2\sigma)-d|u|^2].              \tag{4}
$$
为避免假设被减后的函数凸，取任意 $w\in L^2$，逐点下界为
$$
        w\cdot u_i+
           \inf_b\{A_{\alpha_i}(x,b)-d|b|^2-w\cdot b\}.
$$
下确界不小于 $-C_d|w|^2$。固定 $x$ 极小点有界，故由逐点下极限知下确界的下极限不小于用极限二次型作同一优化的结果。积分用 Fatou，最后对 $w$ 取上确界，得 (4)。最后一步可以先用有界域上有限个有理向量取最大，再扩大域及有理向量族，故 $\sigma=0$ 也适用。

$d=0$ 得费用上界所需的下半连续性。若 (2) 为 $-\infty$，不可能有上述子列。否则 $u$ 必为唯一的 $v_*$，且费用积分收敛。再取 $d>0$，由 (4) 得范数上极限至多 $\|v_*\|_2$，证明强收敛。

## 一次费用

还可取一次归一。记 $h(x)=h_*(m(x))$，见[谱底公式](../current/width.md#结论)。有
$$
       \lim_{\alpha\downarrow0}-\alpha^{-1} K_m(\alpha)
          =\inf_{\substack{v\in L^2\\ \operatorname{div}v=f}}
                                     \int h(x)|v(x)|\,dx.           \tag{5}
$$
确实对 $F=0$ 先用逐点 $A(m,v)\ge h|v|$。上界对每份紧支 $L^2$ 场用原点右导数及凸性给出的可积支配。紧支限制可去掉。取一份有界紧支可行场 $v_0$，对 $v-v_0$ 作[分环截断](../insertion/induction.md#有限代价场的逼近)，截断带在所有质量改变之外。若外部 $h_*(t)=0$，该改动不付一次费用。若外部 $h_*(t)>0$，原场在外部可积，分环修正在该环上的 $L^1$ 至多为原环的 $L^1$ 乘常数，故新增费用趋零。最后用固定紧支试值和二次下界知含 $\alpha F$ 的最优场满足 $\|v_\alpha\|_2=O(\sqrt\alpha)$，故磁窗不改一次项。
