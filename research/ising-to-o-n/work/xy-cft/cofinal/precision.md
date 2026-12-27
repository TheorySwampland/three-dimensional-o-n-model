# 用激发态的一侧精度直接估计检测梯度

**研究推导，待复核。** 取[横截切口](../membrane/pinch.md#结论)的有界条件信息 $Q=\delta_D(A:B)$，在伸缩不动场上，采用[径向能量 $D_{\rm p}$ 的真实二次型](../selection/energy.md#同一真实二次型)与 $\Lambda=1+D_{\rm p}$。指定任一份有限检测的条件信息 $Q_*$。假设 $0<\epsilon\le1/4$，且
$$
 \begin{aligned}
      Q_*(\Omega)&\ge Q(\Omega)-\epsilon,\\
      Q_*(\xi)&\le Q(\xi)+\epsilon\|\Lambda^{1/2}\xi\|^2
                  \qquad(\xi\text{ 为任意有限能量带向量}).
 \end{aligned}                                                       \tag{1}
$$
非归一化条件信息乘回向量的范数平方。这是[条件槽统一精度 (2)](uniform.md#目标与一个直接后果)的一个用途。两场的前缀门也可实现 (1)。在[逐对选择](duet.md#两次选取即足够)时只要如[全输入的选取](uniform.md#选择条件槽)在给定槽对紧输入网达到额外精度，原场上已经取得的各份普通信息在另一场扩大后仍不减少。

## 一次幂的精度模量

记 $\ell=w^{-2}$，$w$ 为横截区相对宽度。对于[短基管](../membrane/sector.md#结论)可直接取 $\ell=1+\log(1/h)$。以 $G,G_*$ 表两者的真空中心化梯度。

对每个 $s>3/2$ 和每个有限带向量 $\xi$，
$$
 \boxed{\quad
    |\langle G_*-G,\xi\rangle|
       \le C_s\sqrt\epsilon
          \big[\|\Lambda^s\xi\|
                 +\sqrt{\ell+\log(1/\epsilon)}\|\xi\|\big].
       \quad}                                                       \tag{2}
$$
若 $\xi\in P_R\mathcal K$，则第一项可换为 $C(1+R)^{3/2}\|\xi\|$，常数不需依赖 $s$。结论一致于矩阵阶数和实际仪器。它强化[真实梯度的对数精度 (2)](../membrane/prefix.md#检测精度)，所用的条件端输入族不同。

证明。以 $R_M$ 表共同外包盘上的未归一化相对熵，记两份条件信息加有号相对熵所得的二次型为 $L,L_*$。由相对熵单调性有
$$
      |L[\xi]-Q(\xi)|+|L_*[\xi]-Q_*(\xi)|\le 8 R_M(\xi).
$$
由[两次混合的能量界 (2)、(8)](../selection/energy.md#分离代价同能量相加)，
$$
     Q(\xi)+R_M(\xi)
                \le C_s\left[\ell\|\xi\|^2+\|\Lambda^s\xi\|^2\right].
                                                                    \tag{3}
$$
在 $P_R$ 直接用 $(1+R)^3\|\xi\|^2$ 代替末项。对短基管，将该文盘外制备中的分支上盖换为[两翼之间的式 (3)](../membrane/sector.md#两段弧之间的辅助切缝)即可。

取 $\xi\perp\Omega$ 为单位向量，相位调到线性项实。令 $\eta_\pm=\Omega\pm t\xi$，$0<t\le1/2$。按[真空和一份向量的混合 (3)](wedge.md#在有限矩阵中只用一项上界)有
$$
         R_M(\eta_+)+R_M(\eta_-)
                   \le 2t^2 R_M(\xi)+C t^2\log(e/t).
$$
令 $J=L-L_*$。由 (1) 在 $\eta_\pm$ 上的上界、
$J[\Omega]\le\epsilon$ 及
$J[\xi]\le Q(\xi)+8 R_M(\xi)$，
$$
    2t|J(\Omega,\xi)|
       \le C_s\big[\epsilon+
             t^2(\ell+\|\Lambda^s\xi\|^2+\log(e/t))\big].
$$
取 $t=\sqrt\epsilon(\ell+\|\Lambda^s\xi\|^2+\log(1/\epsilon))^{-1/2}$。因 $\xi$ 垂直真空，左侧读的正是中心化差。一般向量先减去真空投影再归一化。这就给出 (2)，有限带版本沿用 (3) 的有限带界。

若只测一份指定方向 $\xi$，实际在 (1) 中只须对 $\Omega$ 和上述两条 $\eta_\pm$ 测定同样精度。相位未知时多取 $i\xi$ 的两条即可。故还可以在既有仪器上为有限多个方向指定精度，无须真把所有激发态都用作要求。
