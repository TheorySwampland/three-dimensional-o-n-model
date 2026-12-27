# 单列判据只需无色圈上边计数的一个方差比较

**研究推导，待复核。** 取[单列平方公式](column.md)的 $d$ 分量零场图，使用[无色圈](loop.md#无色圈、标签及长度)的普通 Taylor 配对表 $\eta$，其中分量数换为 $d$。给普通边及额外自环的每一类 $e$ 取任意实权 $b_e$。每步按重数计，记
$$
 \begin{gathered}
      l_\gamma=\sum_{e\in\gamma} b_e,\qquad
      L=\sum_\gamma l_\gamma,\quad
      B=\sum_\gamma l_\gamma^2,\qquad
      D=\sum_\gamma\sum_{e\in\gamma}b_e^2 .
 \end{gathered}
$$
真实期望和无色圈期望分别记作 $\mu,\rho$。自环作用为 $J_{ii}|s_i|^2$，没有二分之一，$J_{ii}\ge0$ 任取。其每个副本在同一点放两个半边，仍计 $J_{ii}^{n_{ii}}/n_{ii}!$。只在普通角律上使用时可直接去掉自环。

## 等价形式

设 $A_{ij}=J_{ij}b_{ij}/2$ 于不同点，$A_{ii}=J_{ii}b_{ii}$。以[单列判据](column.md#一列可见时的平方公式和消除剩余信号的二次型判据)的 $C,V,W$ 读出
$$
 \boxed{\quad
     \operatorname{Var}_\mu C=\operatorname{Var}_\rho L-\rho D,\quad
       2dW=\rho(B-D),\quad
     d^2(V-2W)=\operatorname{Var}_\rho L-\rho B .
       \quad}                                                      \tag{1}
$$
特别 $\rho(B-D)\ge0$，虽然对有号 $b_e$ 不要求每圈上这项非负。因而只须检查边计数上的不等式
$$
    \boxed{\qquad
       \operatorname{Var}_\rho L
                \le \rho B+c_d\,\rho(B-D),\qquad c_d<d/2 .
                \qquad}                                            \tag{2}
$$
换算恰为 $r_d=2(c_d+1)/(d+2)$。允许取 $c_d\ge0$。若需检验不在原图上的点对，可给这些边先补正的 $\epsilon$ 再送零，$b_e$ 依 $A$ 调整。此时只要求补边后的 (2) 在该极限有统一余量，或把两边的对角同副本项相消后取极限。不能把稀疏图上仅支在实际边的测试，当作已涵盖一切实对称矩阵。

第一式的证明是给每条边乘 $1+\lambda b_e$，对数配分取二阶导数。圈上第一导是 $L$，第二对数导数多出 $-D$。第二式改动的是边耦合的分量矩阵。令 $H$ 的 $12,21$ 位置为一，其余为零，各边用 $J_e(I+\lambda b_e H)$。作用的变化是 $2\lambda T^{\mathsf T}AY$。配对后，每圈因子相对于 $d$ 变为
$$
                    d^{-1}\operatorname{tr}
                                \prod_{e\in\gamma}(I+\lambda b_e H).
$$
一阶为零，二阶导数是 $2(l_\gamma^2-\sum_{e\in\gamma} b_e^2)/d$。这也解释了为何必须在 $B$ 中减去同一个副本的两次读数。第三式由前两式和[单列的旋转恒等式](column.md)得到。

## 整圈删除后剩下什么

对固定 $b$，$\rho B$ 正是 $L$ 在[整圈死亡形式](loop.md#单调性的作用)的能量。下式说明 (2) 只需要检查与各点总到访数的耦合。记 $m_i$ 为配对数，$\alpha=d/2$。对一条可能新添的无色圈 $\gamma$ 记 $k_i(\gamma)$ 为它的来访次数。存在与原圈表无关的正活动 $z_\gamma$，使
$$
   \mathcal B_b(m)
      =\sum_\gamma z_\gamma l_\gamma
                            \prod_i\frac1{(\alpha+m_i)_{k_i(\gamma)}},
     \qquad
   \boxed{\quad
         \operatorname{Var}_\rho L-\rho B
                     =\operatorname{Cov}_\rho(L,\mathcal B_b(m)).
          \quad}                                                   \tag{3}
$$
可将每一类单独的圈按边副本重新编号的同构类编号，先固定圈内各边的两个半边端，$z_\gamma$ 取这份单圈表的未归一权剥去全部 $(\alpha)_{k_i}^{-1}$ 后的值。确定同类的多圈表时，各边编号的多项选择因子和 Taylor 阶乘相消，同类 $s$ 圈再除以 $s!$。所以多圈权正比于
$$
        \prod_\gamma z_\gamma^{s_\gamma}/s_\gamma!\,
                         \prod_i(\alpha)_{m_i}^{-1}.
$$
给定底表再加入一圈的比值即为 (3) 的因子除以 $s_\gamma+1$。因而先对选中的一圈乘 $l_\gamma$ 再删去，余表上任意测试 $F$ 的积分是 $\rho[\mathcal B_b(m) F]$。取 $F=1,L$ 两次，即得 (3)。各个和绝对可积可先用 $|b|$，有限图配分对正边强的小放大仍有限。

强形式 $c_d=0$ 会给 $\operatorname{Cov}_\mu(T^{\mathsf T}AT,Y^{\mathsf T}AY)\le0$，连普通三点树的全部有号测试也做不到，见[尖锐性](twig.md#尖锐性)。换边树的最优常数正好是 $c_d=d/(d^2-2)$，严格低于所需的 $d/2$。本页把一般图的缺口留在一条关于**线性边计数**的不等式上，无须先给整圈死亡形式在任意函数上的谱隙。
