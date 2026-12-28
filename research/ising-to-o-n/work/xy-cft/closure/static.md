# 倒数长窗口上的二阶静态方程

**原格推导，待复核。** C140 在 [C139 (1)](epoch.md#结论) 取任意一份窗口，$a=|e_i|$，$v_*=\lim e_i/a$。记 $S$ 为完整三次实对称层，$S_{\rm x}$ 为非磁子空间。令 $F_j=\ell^{-1}\mathcal J^{-1}f(x_j^\sharp)$，把它直接视为 $S_{\rm m}$ 的列。$D_j=D_*(t_j)$，与字母混合距离分开。下文在 $|j-i|\le C/a$ 对任何固定 $C$ 成立。给每个位点 $j$ 以 [Ga16](../gas/matrix.md#由磁输入取一份图) 的同一批磁模板，取 $J_j:S_{\rm x}\to S$ 为 [Ga20](../gas/slot.md#选与模板图正交的代表) 的真实 Gram 正交图，$P_{\rm x}J_j=1$，置 $z_j=J_j e_j$。

## 完整矩阵作用在真实列上

有
$$
 \boxed{\begin{aligned}
       F_j&=-2\pi\mathcal C_{\rm m}(e_j,e_j)+o(a^2),\\
       P_{\rm x} D_j z_j&=-2\pi\mathcal C_{\rm x}(e_j,e_j)+o(a^2),\\
       P_{\rm m} D_j z_j&=-4\pi\mathcal C_{\rm m}(e_j,e_j)+o(a^2),\\
       F_j-D_j z_j-2\pi\mathcal C(z_j,z_j)&=o(a^2).
 \end{aligned}}                                                       \tag{1}
$$
这里 $\mathcal C_{\rm m}=P_{\rm m}\mathcal C$，$\mathcal C_{\rm x}=P_{\rm x}\mathcal C$。第一行由 [C136 (7)](joint.md#按实际幅度归一)，(3) 的条件一致由 C139 给出。第二行先用 [C135 (1)](speed.md#结论)，然后改成 $z_j$。确实 $\|J_j-1\|\le C d^{\gamma-\epsilon}$，交叉块也有同一上盖，额外乘 $|e_j|$ 以后为 $o(a^2)$。

对于第三行，在图坐标 $U_j=(I_j,J_j)$ 下，$U_j^{-1} D_j U_j$ 的右上块为 $-4\pi a P_{\rm m}\mathcal C(v_*)|_{\rm x}+o(a)$，由 [Ga16 的两向比较](../gas/matrix.md#从有限倍率读回矩阵)。每个最坏位置都满足 C136 按幅度归一的条件，且 $e_j/a\to v_*$。因而图内输出为 $-4\pi\mathcal C_{\rm m}(e_j,e_j)+o(a^2)$。整份非磁输出按第二行为 $O(a^2)$，故图中另一块也是 $O(a^2)$。换回原基只多 $o(a^2)$。相加得末式。不能在 $D_j z_j$ 内把 $z_j$ 直接换成 $a v_*$，因 $D_j$ 不要求是 $O(a)$。

[C133](regroup.md#仍能读正向测量) 的整份 $z_{3,t_j}$ 也可代替本页的 $z_j$。由 [C131 的初值上盖](beta.md#用零步确定图内高度)，磁图坐标至多 $C a^2$，非磁分量按 [C134 (1)](matching.md#结论) 只变严格高于二阶的小量。所以两列相差 $O(a^2)$，乘 $D_j=o(1)$ 即够。按 (1) 第二行，[共同原函数](joint.md#一步的两种结论) 还有
$$
        \mathcal E_j=
            \ell^{-1}U(x^\sharp_j)
                 -\tfrac{\pi}{3} a^3\mathcal C(v_*,v_*,v_*)+o(a^3).
                                                                    \tag{2}
$$
确实 $\langle e_j,D_j e_j\rangle=-2\pi\mathcal C(e_j,e_j,e_j)+o(a^3)$。

## 有限速度谱

在子列上将 $D_i/a$ 的有界谱子空间投影取极限 $P_0$，其余特征值的模全部趋于无穷。记 $D_0$ 为在有界谱上的极限，按原空间延拓为零。由 (1) 得 $\|D_i z_i\|\le C a^2$，于是
$$
 \boxed{\qquad
       P_0 v_*=v_*,\qquad
          D_0 v_*=-2\pi P_0(1+P_{\rm m})\mathcal C(v_*,v_*).
       \qquad}                                                      \tag{3}
$$
只须在大特征值上除以其最小模。取 $v_*$ 配对给
$$
                 \langle v_*,D_0v_*\rangle=-2\pi\mathcal C(v_*,v_*,v_*).
$$
若 $v_*$ 的出现荷中有三枚相乘为平凡荷，允许重复，则右边严格负，由[正底严格配对](../fixed/fusion.md#结论)。特别含三阶元素时严格负。此处不由荷有限推出一定有这样的三元组。
