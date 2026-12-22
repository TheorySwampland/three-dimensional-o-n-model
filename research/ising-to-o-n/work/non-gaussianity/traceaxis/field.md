# 二次实场与单臂时间的比较

**研究推导，待复核。** 在[普通链的两种染色](color.md)中取一块 $A$ 为平面，先给定它的平方半径 $a>0$。格点上的实际两坐标记为 $X,Y$，写
$$
      z_i=X_i+\mathrm iY_i,\qquad D_i=X_i^2-Y_i^2=\Re z_i^2 ,
         \qquad Z_a(t)=\left\langle e^{tD(u)}\right\rangle_a,
         \qquad D(u)=\sum_i u_i D_i,\qquad u_i\ge0.
$$
$\langle\ \rangle_a$ 为该块的零场角度平均，耦合已乘所在点的半径，$\langle\ \rangle_{a,t}$ 再加权 $e^{tD(u)}$ 并归一。以下 $t\ge0$。端 $w,b$ 可用非负窗，取 $\langle X_wX_b\rangle_a>0$，活动的普通平面桥按全质量归一为 $\mathbb P_a$。$T_i$ 是其全部实际时间，$L=\sum u_i T_i$。定义
$$
 \begin{aligned}
     C_X(t)&=\frac{\langle X_w X_b\rangle_{a,t}}
                          {\langle X_w X_b\rangle_a},&
     C_Y(t)&=\frac{\langle Y_w Y_b\rangle_{a,t}}
                          {\langle Y_w Y_b\rangle_a},&
     R(t)&=\frac{Z_{a-T}(t)}{Z_a(t)} .
 \end{aligned}
$$

## 两个符号

精确有
$$
 \boxed{\qquad
        C_X(t)=\mathbb E_a e^{tL}R(t),\qquad
        C_Y(t)=\mathbb E_a e^{-tL}R(t).
      \qquad}                                                       \tag{1}
$$
这是[矩阵切口](../tensor/cut.md#原格点恒等式)的指数形式。将实张量取为 $\operatorname{diag}(1,-1)$，在 $X$ 路上每过一枚给 $+1$，在 $Y$ 路上给 $-1$。同点不同插入也保留编号。在同一次停留上若有 $j$ 个编号标记，给定次序的时间体积是 $T_{\rm visit}^j/j!$，合并全部次序正是相应时间幂。未上路的标签全在余图取真空平均。实端用单实色质量，归一后就是 (1)。对有限图先逐阶验证再求和，$\sum u_i a_i$ 同时上控 $L$ 和 $|D(u)|$。也可将 $tD(u)$ 写成 $t\sum u_i a_i-2t\sum u_iY_i^2$，用[单轴带势链](../twoplane/tilt.md#负二次势和两条路)再把标量因子带回。

$0<R(t)\le1$，因平面 Ginibre 给 $Z$ 随半径不减。对任意一张固定角图，
$$
     C_Y(t)\ \text{不增},\qquad C_X(t)\ \text{不减},\qquad
                 \tfrac12(C_X(t)+C_Y(t))\ge1 .                      \tag{2}
$$
前两项可把角图按 $X_i^2$ 分成两个条件 Ising。原振幅满足 [FKG 格条件](../../os/vector/cluster.md#振幅单调差与正链权)，场只给单点递增倾斜。$X$ 的条件二点递增、$Y$ 的递减。末项也由圆周 Ginibre 得到，因为分子中的两端和为实际点积，加入的势是非负系数的余弦字符之和。对这一使用，两个角度副本换成和、差角，余弦差分解为两个正弦之积乘 $-2$；两份差乘积正好消去负号。两份作用之和展开成同一组余弦的两个副本，逐项积分是实数平方。这同时容许一阶边和二阶单点场。以上不要求一般球面上的键能正关联。

## 无纯真空费用的误差界

由 (1)、(2)，
$$
 \boxed{\begin{aligned}
    0&\le \mathbb E_a e^{-tL}-C_Y(t)
       \le \mathbb E_a[1-R(t)]
       \le \mathbb E_a[(\cosh(tL)-1)R(t)]\\
      &\le \mathbb E_a[\cosh(tL)-1].
 \end{aligned}}                                                      \tag{3}
$$
第三个不等式正是 $\mathbb E_a[\cosh(tL)R(t)]\ge1$。特别是若在某 $t_0>0$ 有时间指数矩上界，则对 $0\le t\le t_0$，最后一项至多
$(t/t_0)^2\mathbb E_a[\cosh(t_0L)-1]$。误差没有另付 $Z_a(t)$ 本身。零点的二次系数给出
$$
 0\le\left\langle D(u)^2\right\rangle_a
          -\mathbb E_a\left\langle D(u)^2\right\rangle_{a-T}
               \le\mathbb E_a L^2 .                                \tag{4}
$$
这里右端还可逐项比较。对 $i,j$，零场真空对为
$\langle D_iD_j\rangle_a=\frac12\langle z_i^2\bar z_j^2\rangle_a$。用无归一场 $e^{\sum t_iD_i}$，在零点取点积与 $D_iD_j$ 的协方差，由圆周 Ginibre 非负，因为 $D_iD_j$ 仍是余弦字符的非负组合。由 (1) 展开点积即得同一差的上界 $\mathbb E_a T_iT_j$。左端逐项非负是减半径比较。此论证也允许 $i=j$。

另给一个只用低阶时间矩和**带场**输入的形式。若 $0<s<\infty$，则
$$
 \begin{aligned}
   0\le\mathbb E_a e^{-tL}-C_Y(t)
    &\le (\cosh s-1)\,\frac{t^2}{s^2}\mathbb E_a L^2
       +\frac12\mathbb E_a[e^{tL}R(t)\mathbf1_{\{tL>s\}}] .
 \end{aligned}                                                       \tag{5}
$$
确实在 (3) 的带 $R$ 项分区，利用 $(\cosh x-1)/x^2$ 不减。在末项，$e^{tL}R(t)d\mathbb P_a/C_X(t)$ 恰为带场的 $X$ 臂概率。对 $t>0$，尾项因此还能用
$$
      \frac{t^2}{2s^2} C_X(t)\,\mathbb E_{a,t}^{X}L^2
$$
上控。只需两个非负二次时间矩，但第二个包含纵向实场和质量比。

## 两条任意弱的臂与历史权

取 $N=2+e$，$e\ge1$，$A$ 是上述平面，$B$ 是另一块。给定 $a$，第二臂从 $w'$ 到 $b$，在 $B$ 中读，含半径的质量记为 $F_B(w',b)$，用两倍实分量规范。第一臂质量同样记为 $F_A(w,b)$。用[切口两块公式 (5)](../twoplane/cut.md#一段的精确余图实验)。对已经放在第一臂的势 $v\ge0$，可先作[带势删圈](../twoplane/tilt.md#历史的正核)，同时作用于平面两轴。具体以 $\exp(-\sum v_i |z_i|^2)$ 乘球面配分，记 $B_v(q)$ 为该配分乘 $\prod q_i^{N/2-1}$。同一删圈公式的行列式幂从 $1/2$ 换为 $1$，即旧势从零增至 $v$ 时的卷积核为单轴卷积核的两次卷积。这个结论由该文高斯变换中两轴都改用 $A_v^{-1}$ 立即得到。先抽剩余平方半径 $q'$，再在 $q'$ 上按
$$
               \rho_{q';v}(da)\ \propto\
                     e^{-\sum v_i a_i} H_2(a)H_e(q'-a)\prod da_i
$$
取原振幅。给定 $a$ 后两角图仍为零场，因整个旧势只读振幅。令 $d\lambda$ 表上述两次抽样再乘 $F_A(w,b)F_B(w',b)$ 的联合质量，$b$ 也可按任意非负权混合。则在[切口](../twoplane/cut.md#一段的精确余图实验)的记号下，
$$
             \int d\lambda=A_b^q(v,0),\qquad
       \int\mathbb E_a e^{-tL} d\lambda=A_b^q(v+tu,0).               \tag{6}
$$
给定 $a$ 后第一臂独立于第二臂，$u$ 可随已知的切口位置变。若统一取一个 $b$，则结合 (3) 得
$$
 \boxed{\quad
 0\le \frac{A_b^q(v+tu,0)}{A_b^q(v,0)}
                      -\frac{\int C_Y(t)d\lambda}{\int d\lambda}
     \le \frac{\int\mathbb E_a[(\cosh(tL)-1)R(t)]d\lambda}
                   {\int d\lambda}.
 \quad}                                                            \tag{7}
$$
分母只需为正，可以任意小。对 (4)、(5) 也可逐样本作相同平均。这里若直接在最初的未删图按两块分开，在第一臂上保留 $e^{-vT}$ 再套用零场 (2)，一般会丢掉角图的要求。(6) 把历史放在实际余图和振幅律上，所以 (2) 只用于零场角图。对 $e>2$ 同样没有使用 $B$ 角图的单调性。

本式要求比较的是每份条件角图的**归一**横向响应，不能将分子分母的角配分各自积分后再取比。它也没有证明任意旧势下该响应有统一损失。若要用 (3) 消去误差，需有时间指数矩输入，或用 (5) 的带场尾界；只由零场的一、二次时间矩还没有该结论。
