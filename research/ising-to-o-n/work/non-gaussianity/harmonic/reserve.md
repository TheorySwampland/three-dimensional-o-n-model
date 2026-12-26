# 树上多点势的严格余量和独立接入图

**研究推导，待复核。** 沿用[常数一的树比较](tree.md#结论)的零场单位球面模型，$N\ge3,\ \alpha=N/2$。树的每一条边强度在 $(0,N/\sqrt{15}]$。本页允许每一点同时挂接一张内部任意的外图，另有[在原树中加小边](perturb.md)的推论。

## 剂量与乘积权

普通桥的实际时间表为 $T$。给每个点的合计时间乘权
$$
  \omega_i(T_i)=e^{-t_i T_i}\prod_l(1-\theta_{il}T_i),
  \quad 0\le\theta_{il}\le1,\quad t_i\ge0,\qquad
  m_i=t_i+\sum_l\theta_{il}<\infty,\quad s_i=\sum_l\theta_{il}^2 .
$$
记此时的单桥核为 $V_\omega$，无权核为 $V$。任取根 $o$，在[树递推](../nullcone/prune.md#递推)中以独立的 Poisson 数和独立 Bernoulli 数之和
$$
                n_i^{\rm loc}\sim\operatorname{Pois}(t_i)
                                         +\sum_l\operatorname{Ber}(\theta_{il})
$$
为本地初值。写 $n_i$ 为点 $i$ 合并后向父边传递以前的输入数，置
$$
                      d_i=\mathbb E\frac{n_i}{\alpha+n_i}.
$$
对 $i\ne o$，用 $p(i)$ 表父点，$b_i$ 为该边的平均点积，$p_i=(J_{i,p(i)}/N)^2$。定义非负二次型
$$
             B_o(x)=\frac1{100}\sum_{i\ne o}
                p_i d_i\left[x_i^2+
                    \left(\frac{x_i-b_i x_{p(i)}}{1-b_i^2}\right)^2\right].
$$
则对任意实列 $x,f$ 有
$$
 \boxed{\quad
 V_\omega(f,f)\ge 2 f^\top x - V^{-1}(x,x)
            -\sum_i \left(m_i+\frac{28 s_i}{129\alpha}\right)x_i^2
                         + B_o(x).
       \quad}                                                       \tag{1}
$$
因此右边被减的总二次型正定，对 $x$ 取上确界便是逆阵比较。原始剂量 $t_i$ 可用极限送至无穷，在变分式中限制相应的 $x_i=0$。

## 输入数的方差损失

先只取有限个 Bernoulli 数。输入的概率母函数在 $1-T_i$ 处就是 $\omega_i(T_i)$，所以[传递式 (5)](../nullcone/prune.md#从实际时间消去一条边)以及[树比较 (2)–(3)](tree.md#单边与方差)不变。[计数的上界 (1)](count.md#上界)也不变，因为 Bernoulli 数本身满足常数一的同一上界。

在给定子边输入的[方差下界 (3)](count.md#下界)中，只需修改一处。仍用 $\mu=\mathbb E n,\ W=\operatorname{Var} n$ 表当前输入的条件矩，$\ell=5/(4\cdot15)$。有
$$
     W\ge\mu/(1+\ell)-s_i,\qquad
     \mathbb E n(n-\mu)^2\le(1+\ell)\mu W+\mu .
$$
第一式因为每枚 Bernoulli 数相比同均值 Poisson 数损失 $\theta_{il}^2$ 的方差。第二式对其余计数已经成立，对每枚 Bernoulli 数直接用 $\theta_{il}(1-\theta_{il})^2\le\theta_{il}$。对独立和可相加，各交叉项只需另一份的均值乘这份的方差。

取 $A=28/45,\ \tau=1/3$。在所引下界的证明中，乘 $A x^2$ 以前的下界是
$$
               \frac{W^2}{C W+\mu},\qquad
             C=\alpha(1+A/\tau)+(1+\ell)\mu .
$$
若 $\mu=0$ 按零计。此函数对 $W$ 不减，导数至多 $1/C$。故恢复原先的下界只需在右边额外减去
$$
              \frac{A s_i}{\alpha(1+A/\tau)} x_i^2
                             =\frac{28 s_i}{129\alpha}x_i^2 .
$$
根处并不需要这个损失。其余步骤照[输入支付误差](tree.md#以输入方差支付误差)使用，在其中的 [有理数界 (2)](balance.md#有理数界) 保留 $1/100$ 的两份余量，即每边得到这里的 $B_o$ 项。合计给 (1)，最后按有界收敛和计数的几乎处处收敛放开 Bernoulli 数目。

## 带有圈的外图

在树的每个点 $i$ 允许另取一张内部任意的有限零场铁磁图 $A_i$，各外图之间不连边。与树之间的全部作用为
$$
           s_i^{\rm spin}\cdot B_i,\qquad
                   B_i=\sum_{j\in A_i} c_j s_j^{\rm spin},\quad c_j\ge0 .
$$
这里用上标区分真实自旋和前面的平方和。外图及接入边没有强度限制。在扩图上只读避免进入全部外图的桥，树上还可以加任意非负剂量 $t_i$。此时仍有 (1)，其中 $V$ 就是原树的无权协方差。系数由
$$
       \psi_i(q)=\mathbb E_{A_i} e^{\sqrt q\, e\cdot B_i},\qquad
     \frac{\psi_i(1-u)}{\psi_i(1)}=\prod_l(1-\theta_{il}u)
$$
确定，$\mathbb E_{A_i}$ 用孤立外图的零场律，$e$ 为固定单位实轴。确实给定树上的自旋，每张外图的配分比是常数 $\psi_i(1)$。余下平方半径为 $1-T_i$ 时，该常数改成 $\psi_i(1-T_i)$。由[单点接入图的两份测量](../schur/branch.md#两份测量)的单球面荷源乘积得到上述权，故可同时使用。

对每张外图只用一份实观测 $\sqrt2 e\cdot B_i$。按所引计算，它对树上 $X_i=\sqrt2 e\cdot s_i^{\rm spin}$ 的回归系数为 $2p_i^\circ$，残差方差为 $4(p_i^\circ-s_i/\alpha)$，其中 $p_i^\circ=\sum_l\theta_{il}$。不同外图的残差相互正交。因此在扩图的树坐标上，给出这些观测并另给每点强度 $t_i$ 的高斯读数后的最佳线性预测残差阵是
$$
     \left(V^{-1}+\operatorname{diag}
           \left[t_i+\frac{(p_i^\circ)^2}{p_i^\circ-s_i/\alpha}\right]\right)^{-1},
$$
无观测时分式取零。分母为正时分式至少 $p_i^\circ+s_i/\alpha$，故 (1) 给出的下界不小于这份残差。特别可将树内任意点集也取成硬删除。

## 保留严格余量

设这棵固定树连通且至少有一条边。对每一份上述乘积权，置
$$
    m_*=\min(1,\max_i m_i),\qquad D=\operatorname{diag}(1+m_i),
    \qquad
        G=\left(V^{-1}+\operatorname{diag}
                        [m_i+28s_i/(129\alpha)]\right)^{-1}.
$$
有依赖这棵树和 $N$ 的 $c>0$，使
$$
            \boxed{\qquad D(V_\omega-G)D\succeq c\,m_* I .\qquad}   \tag{2}
$$
事实上若 $\mu_i=\mathbb E n_i$，由[计数上界 (1)](count.md#上界)和 Cauchy，
$$
              d_i\ge \frac{\mu_i}{\alpha+\mu_i+1/\rho},
                          \qquad \rho=14/15 .
$$
取 $m_i$ 最大的点 $i_0$，则 $d_{i_0}\ge c_0 m_*$。沿向父点的每次传递，
$$
    \mathbb E k_i
       =a_i^2\,\mathbb E\frac{n_i}{(\alpha+M_i)(\alpha+n_i+M_i)}
             \ge\frac{a_i^2}{\alpha(1+q)^2}\,d_i,
$$
其中 $a_i=J_{i,p(i)}/2,\ q=1/15$，$M_i$ 是[树比较 (3)](tree.md#单边与方差)中计算 $g_n$ 的独立变量。下界先用 Jensen 和 $\mathbb E M_i\le q\alpha$。因此沿 $i_0$ 到根的整条路有 $d_i\ge c_1 m_*$，常数可依赖树。任意选择异于 $i_0$ 的根时，$B_o$ 都控制 $c_2 m_* x_{i_0}^2$，并由最后一条边的两项同时控制 $c_2 m_* x_o^2$。在所有根上平均便控制 $c_3 m_* |x|^2$。在 (1) 取 $x=G f$ 即得 (2)，因为 $(GD)^{-1}=D^{-1}G^{-1}$ 的算子范数一致有界。
