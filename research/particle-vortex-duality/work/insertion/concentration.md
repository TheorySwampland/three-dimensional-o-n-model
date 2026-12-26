# 位置恢复与微观聚集的额外代价

**研究推导，待复核。** 使用[移动点阵](budget.md#结论)的 $D,\mathscr K,\partial,\Xi_q$。本页区分给定每一层点表与只给定宏观正负位置分布的两个问题。

## 位置的变分极限

在紧空间 $\mathscr K$ 上令
$$
      D_L(\gamma)=
          \begin{cases}
            -L^{-3}\log\Xi_q[1],& \gamma=\Gamma_L
                      \text{ 是本层可选的经验配对表},\\
            +\infty,& \text{其它}.
          \end{cases}
$$
未乘任何另加的表权。因为位置互异且 $\gamma$ 读到两端，此处 $q$ 由 $\Gamma_L$ 确定。对逐层热力学后的任意联合列，或逐 $L$ 的连续分离极限，有弱测度拓扑的 $\Gamma$ 收敛
$$
 \boxed{\quad
      D_L\ \longrightarrow\
       D(\gamma)=\min_{\operatorname{div}v=\partial\gamma}
                            \int_{\mathbb R^3} A(t,v).
       \quad}                                                      \tag{1}
$$
最小化在 $L^2$ 上，不可行时值为无穷。恰在 $\partial\gamma\in\dot H^{-1}(\mathbb R^3)$ 时费用有限。必要性由散度定义得出。充分性用[减均值与延拓](frost.md#两种散度解)把散度方程解在稍大固定立方内并延零，得到紧支 $L^2$ 解。由于 $A(t,u)\le C(1+|u|^2)$，该解有有限费用。强制二次下界和弱下半连续性给极小点。

任意 $\gamma_L\to\gamma$ 的下极限不等式是[点阵上界 (2)](../current/array.md#条件与结论)取全空间。恢复列可用[光滑边际逼近](budget.md#光滑正负边际的恢复)作用于 $\gamma$ 及其极小场。每个固定逼近的取整数组都有实际下界，按精度取一条对角列即可。不需要原来的 $\partial\gamma$ 有面积增长，所选数组的面积常数可随逼近阶段增长。特别 (1) 不保证任意实现列的点态费用收敛。

## 任意大于二的增长幂都容许超体积代价

取闭立方 $D$ 内部的原点。给定 $p>2$，取
$$
      \max(2/3,2/p)<\alpha<1,\qquad R=L^\alpha,\qquad
                                      n=\lfloor\lambda L^2\rfloor .
$$
在距原点 $O(R)$ 的两个互离物理立方中，各放 $n$ 枚单位荷，第一只全正，第二只全负。立方边长 $R$，间距为 $R$，在 $d$ 盒中心的子网格取点，间距至少 $c R/n^{1/3}$。这样的子网格可按步长取整，因为 $R/n^{1/3}\to\infty$。对任意配对，
$$
     \Gamma_L\to\lambda\delta_{(0,0)},\qquad
         f_L\rightharpoonup0,\qquad
      \sum_{|x_j-x|\le s}|b_j|\le C_p(1+s^p).
$$
最后一式由 $C(1+ns^3/R^3)\wedge 2n$ 得出，在 $1\le s\le R$ 用 $n\le C R^p$ 和 $n\le C R^3$，按 $p\le3$ 或 $p>3$ 选用。极限配对的费用为零。但这些表满足
$$
        \boxed{\qquad
            -\log\Xi_q[1]\ge c n^2/R-C n ,\qquad
                          D_L(\Gamma_L)\to+\infty .
         \qquad}                                                   \tag{2}
$$

取一份固定实光滑紧支 $\psi$，在以 $R$ 缩小的正立方为 $-1$，在负立方为零。选梯度测试 $u$ 为 $\nabla_x[R\psi(x/R)]$ 的真实边线平均。由 Ward 有 $J_N(u)=n R$，且 $\|u\|_\infty\le C$，$\|u\|_{2,\epsilon}^2\le C R^3$。按[每枚点的指数估计](../current/array.md#每枚荷只付固定常数)，对任意 $s>0$，
$$
                \log\Xi_q[1]+s n R
                        \le C n+C s^2(R^3+n).
$$
取 $s=c_0 n/R^2$，$c_0$ 充分小，即得 (2)。固定 $L$ 先去格距时这份估计仍成立。该例完全保留逐点定标、正物理间隔以及精确电中性。损失来自两团的宏观前尺度，不能由重新选择每点的有界常数消去。

若只取 $n=\lfloor L^{(3+\alpha)/2}\rfloor$，两团的**归一总变差也趋零**，同样有 $\liminf D_L(\Gamma_L)>0$。这份例子用可变总数的 $\mathscr K$，并且仍满足上面所给 $p$ 次增长界。因而面积增长是按原物理球的单一幂次给所有实现统一结论时的临界指数。未声称面积增长对每一列单独都是必要的。
