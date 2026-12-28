# 三次异轨道块服从同一个 Codazzi 线性式

**原格研究推导，待复核。** C194 在 [C193](coupling.md#结论) 中保留整个有限层而非只在一枚 $e$ 上读值。$D=D_*(t)$ 为实际对称三次矩阵，$Z=Z_t^0$。定义
$$
                \mathcal L_t(u)=-\mathcal T(Z)(u)
                                           +\mathcal A(Z)(D,u)
$$
取[三次矩阵的同一份 (1)–(2)](../extended/codazzi.md#结论)。按该页的构造，$\mathcal A$ 来自 (6) 交换子及 (7) 乘子去常数，取外侧两槽的对称部。本页采用与 C193 相同的 $c$、$B$、定标和投影。$V$ 为速度，$D'=\mathcal L_t(V)+O(w^2)$。

## 结论

对于对称三次层 $S$ 中任意两条互异的完整轨道 $O_1,O_2$，允许其中一份是磁块，有
$$
 \boxed{\qquad
       P_{O_2}\left(D-\mathcal L_t(e)\right)P_{O_1}
                                              =O_\epsilon(a^{2-\epsilon})
             \quad(\epsilon>0).
          \qquad}                                                    \tag{1}
$$
$e$ 为实际非磁三次坐标。这里的 $\mathcal A$ 单独在线性方向 $e$ 上读取，不需要它等于速度方向。对 $h=h(Z)$ 取 [C183](detector.md#结论) 的正底读数，可将右侧矩阵中的 $e$ 换为 $h$。并有
$$
      \frac{d}{dt}\big(D-\mathcal L_t(h)\big)
                     =\mathcal L_t(V_{\rm m})+O(a w)+\mathrm{tail}.
                                                                    \tag{2}
$$
不声称同一轨道内不同荷的混合在压至 $S$ 后消失。

## 一切固定层的整步公式

在固定层 $q>0$ 以 $T_q=T_q(t,b)$ 表整步，逐荷补块仍记 $\perp$。以 $R_q^u,J_q$ 表 [C193 (2)–(3)](coupling.md#同层投影保留此前被去掉的一列) 的同样取法，在全层定义，壳源由 $W_q$ 与 $W_3 e$ 组成。则
$$
      T_q^\perp=
       \left([T_q,R_q^u(Z)e]+T_q J_q(e)\right)^\perp
                                       +O_\epsilon(a^{2-\epsilon}). \tag{3}
$$
按 [C177 (2)](interior.md#局部接触项) 及 [C181](precision.md#实际归一确定余下矩阵)，C193 的前两步在各层给 $p(E)\lambda_q\overline C_q$ 的异荷分量，完整的同层接触投影可按[带终端的接触读数](../extended/terminal.md#带投影的全纯读数)合并。所忽略的逐荷对角分量乘 $T_q^\perp$ 至多 $O(a^{2-\epsilon})$。由 [C168](normal.md#结论)，$T_q^\perp=O(a)$，故将取样式限至异荷块即得 (3)。截断与定标皆在所需的有限层上同时作，若 $q$ 无异荷分量则为空式。

## 来自两个输入的整函数

把 (3) 限到三次的两条不同轨道，再压到 $S$。原始定标和壳的线性输入 $e$ 与真格群对称，所以所有非逐荷投影的矩阵都保持 $S$；不同轨道之间投影 $\perp$ 不再改变值。下一步只要求这类块的等式。记 $D_1,D_2,D_3$ 为矩阵元 $\langle g,T f\rangle$ 所用的两个标签 $f,g$ 和中间插入 $e$ 上的作用，顺序为 $f,e,g$。共同固定步 $b=\log B$，$\phi(z)=e^{-bz}$，$\psi(z)=(e^{bz}-1)/z$，$\psi(0)=b$。由 $D e=O(a^2)$，以算子误差 $O(a^2)$ 得
$$
 \begin{aligned}
  J_3(e)&=
       g_0(D_3)^{-1}\psi(D_3-D_1)
                     j_c(D_3-D_1)\mathcal T(Z)(e)+O(a^2),\\
       j_c(z)&=\frac13\int_0^\infty
                             (-r L_c'(r))r^{z-1}\,dr .
 \end{aligned}
$$
确实按[实际三次点对 (1)](../extended/outer.md#结论) 先有 $D_3-D_1-D_2$，舍去 $D_2$ 时它只击中 $e$。径向权满足
$$
        \frac13\int_0^\infty(L_{Bc}-L_c)(r)r^{z-1}\,dr
                                           =\psi(z)j_c(z).
$$
把半径从 $c$ 移到 $Bc$ 积分即可，$j_c(0)=1$。同时 $T_3=\phi(D)+O(w)$，$R_3^u(Z)e=-\mathcal K(Z)e+O(a^2)$。最后一项用[原交换子系数 (5)](../extended/codazzi.md#交换子的系数)，因 $C^u=-R^{\rm contact}$ 且定标加 $A_3^0$。若 $\mathcal K$ 按折回后的输入计算，原式与该式之差各多一份 $D e$ 或 $\mathfrak B_3(Z)e$，由指数权可和，仍在此精度内。

对整步取对数的逆微分有简单形式。记 $\phi^{[1]}(x,y)=(\phi(x)-\phi(y))/(x-y)$，相等时取导数。对有界的解析矩阵函数，若 $\|D^{\rm off}\|=O(a)$，此处 off 指按轨道，则
$$
    \phi(D)^{\rm off}=
        [\phi^{[1]}(D_3,D_1)D^{\rm off}]^{\rm off}+O(a^2).
$$
先把 $D$ 换成其按轨道的对角部分再作一次 Taylor，微分给所写差商，换回微分点只多二次。此引理亦适用于任一组互异轨道，(3) 需在全部互异轨道上同时使用。因为 $\phi^{[1]}(0,0)=-b$，逆有共同上盖，对右侧任一 $O(a)$ 矩阵，跨越微分和取 off 的误差亦为 $O(a^2)$。于是
$$
       D^{\rm off}=
         \big([\,\mathcal K(Z)e,D\,]
               -g_0(D_3)^{-1}j_c(D_3-D_1)\mathcal T(Z)(e)
                        \big)^{\rm off}+O_\epsilon(a^{2-\epsilon}).
$$
这里已经用 $\phi^{[1]}(D_3,D_1)=-\phi(D_3)\psi(D_3-D_1)$，故整步的有限差因子准确约掉。把 $D_2$ 放回 $j_c$ 的自变量，只多 $O(a^2)$。取对称部，得到的正是[原 Codazzi 的 (6)–(7)](../extended/codazzi.md#伸缩壳给完全对称的首项)，乘子的内层自变量 $\operatorname{sym}\mathfrak B_3(Z)$ 和 $D$ 相差 $O(w)$，故证明 (1)。最后 $\mathcal L_t'=O(w)$，由 [C183 (1)](detector.md#结论) 及原矩阵方程直接得 (2)。
