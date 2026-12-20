# 正交场的共同比例不能保实根

## 一个只用首根的充分条件

取整数 $N\ge2$ 和有限零场铁磁单位球面图。$X,Y$ 为两个正交的自旋分量。给定非负窗口 $f,g$，写
$$
        \Phi(a,b)=\mathbb E\exp(\mathrm i a X_f+\mathrm i b Y_g),
 \qquad X_f=\sum_i f_i X_i,\quad Y_g=\sum_i g_i Y_i .
$$
假定 $\Phi(t,0)$ 的首个正根 $\rho$ 为单根。记 $\rho(b)$ 为 $t\mapsto\Phi(t,t b)$ 的相应首根，在零附近它由隐函数定理给出，实、偶且解析。两次求导得
$$
       \rho''(0)=\frac{\rho^2}{\partial_1\Phi(\rho,0)}
                         \mathbb E[Y_g^2\cos(\rho X_f)] .
$$
分母严格负。因此 $1/\rho(b)$ 在零处的二阶导数非负，恰与右侧期望非负等价。

对[固定宽度长条](../first-root.md#隔开的两条真键)的指定试验 $f=\mathbf1_a+\delta\mathbf1_b$，只要在 $g=\mathbf1_c+\mathbf1_d$ 时有这个二阶导数非负，就足以推出任意有限图的两键锐绝对值界。为证这一点，展开 $Y_g^2$。由[横向读数 (6)](../first-root.md#首根处只读横向两点)的同一证明，取两个重合的点有
$$
                N|\mathbb E[Y_c^2\cos(\rho X_f)]|\le C h_c^2,
$$
因为 $X_c^2+(N-1)Y_c^2$ 在该期望下等价于 $|s_c|^2=1$，首根处其期望消失。$d$ 同理，而 $c,d$ 间有固定强度真键，故由[两点传递](../pin.md)及首根速度比较，$h_c,h_d$ 彼此可比。于是 $\mathbb E[Y_c Y_d\cos(\rho X_f)]\ge-C' h_c h_d$，应用该横向读数的充分性即可。

## 为什么会考虑所有根

若 $\Phi(a,b)$ 是实多项式 $P_m(a,b)$ 在复紧集上的一致极限，$P_m(0,0)>0$，且每个 $P_m$ 沿任意过原点的实直线均只有实根，则 $1/\rho(b)$ 在零附近凸。事实上记 $d=\deg P_m$，则 $H_m(R,a,b)=R^d P_m(a/R,b/R)$ 关于 $R$ 方向双曲。最大 $R$ 根作为 $(a,b)$ 的函数是凸的。为直接说明这一点，根上方的严格上图是包含 $(1,0,0)$ 的非零分支。沿该分支每个方向仍双曲，见[实根事实](../../continuity/cone-heat.md#三个实根事实)。给定分支内两点 $u,v$，关于 $u$ 的根沿分支不能穿零，故 $H_m(v+t u)$ 的根全负，说明线段仍在分支内，得到凸性。取 $a=1$，首单根附近由紧收敛及实根性，该最大根趋于 $1/\rho(b)$。这就得到上一节的充分条件。

以下给出所有 $N\ge2$ 的反例，排除这个较强的实根前提。它不排除局部的二阶导数条件。

## 球面三点星图

只取两条边 $13,23$，强度均为 $J>0$，窗口为 $f=\mathbf1_1+\mathbf1_2,\ g=\mathbf1_3$。记单自旋的特征函数为 $B(t)$，首个正根为 $\lambda$，它由 Bessel 函数的单根给出。考虑 $\Phi(t,t)$ 在 $J=0$ 的展开。零次项是 $B(t)^3$，一次项因两轴正交而消失。二次项中的同边平方项都带因子 $B(t)$，归一化修正也在 $t=\lambda$ 消失。剩下的交叉项在该点等于独立自旋下的
$$
 \begin{aligned}
 &\mathbb E_0[(s_1\cdot s_3)(s_2\cdot s_3)
                     e^{\mathrm i\lambda(X_1+X_2+Y_3)}]\\
 &\qquad=(-\mathrm i B'(\lambda))^2
                \left(-\frac{B'(\lambda)}{\lambda}\right)
          =\frac{B'(\lambda)^3}{\lambda}.
 \end{aligned}
$$
这里 $\mathbb E_0[X_3^2 e^{\mathrm i t Y_3}]=-B'(t)/t$ 来自球面对称性。故复紧集上一致有
$$
      J^{-2}\Phi(\lambda+J^{2/3}z,\lambda+J^{2/3}z)
                \longrightarrow B'(\lambda)^3(z^3+1/\lambda).
$$
极限有一对非实单根。用 Rouché 定理可知对充分小的正 $J$，正交试验已有非实根。

## 高斯标记的同一现象

取[首根删点](first-delete.md)中的高斯模型，$\alpha=N/2$，三个点各有一个标记，令
$$
 A=\begin{pmatrix}
 1&\epsilon^2&\epsilon\\
 \epsilon^2&1&\epsilon\\
 \epsilon&\epsilon&1
 \end{pmatrix},
 \qquad U=A(1,1,0)^\mathsf T,\quad V=A(0,0,1)^\mathsf T .
$$
$0<\epsilon<1$ 时这是逆 $M$ 矩阵，前两点给定第三点后独立。令
$$
 F(x,y)=\mathbb E\prod_{i=1}^3
   \frac{(X_i+\mathrm i\sqrt{2x}\,U_i e+\mathrm i\sqrt{2y}\,V_i e')^2}2
$$
其中 $e,e'$ 是两个正交单位向量。在[路径展开](first-delete.md#插入标记的公式)中，圈的权重不变，端点为 $i,k$ 的开路径乘子变为 $-x U_i U_k-y V_i V_k$。令 $x=y=\alpha-\epsilon^{2/3}w$，则复紧集上一致有
$$
                  \epsilon^{-2}F(x,x)\longrightarrow w^3-2\alpha .
$$
确实三个单点各自给 $\epsilon^{2/3}w+O(\epsilon^2)$。二点成分总是 $O(\epsilon^2)$，还需乘一个单点。三点成分中，只有路径 $1,3,2$ 和反向路径各给 $-\alpha\epsilon^2+o(\epsilon^2)$。所以这里的正交试验同样具有一对非实根。
