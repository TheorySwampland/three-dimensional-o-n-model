# 角半径的正向方程和伴随方程

考虑有限连通图上的球面铁磁，$N\ge5$，正边强 $J_{ij}$。取 $z=T+\mathrm i Z$，$Y$ 为另一固定单位轴。给指数加上非负数组的荷源 $q\cdot z+p\cdot\bar z$。两组源各至少有一个正分量。用 $Z_{\rm tot}$ 表示配分，$\langle\cdot\rangle$ 表示归一化读数，记
$$
       M_i=\langle z_i\rangle,\qquad N_i=\langle\bar z_i\rangle,
               \qquad K_{ij}=\langle Y_iY_j\rangle .
$$
下面的恒等式把单端远处的源响应化为一个局部梯度平方和一个尚待估计的反对称项。对[两裸端的压强问题](../center-plane/one-end.md#剩余量的符号)，单端情形指 $p$ 只在左原端面，$q$ 在内部。暂不需要固定图形。

## 两个正方程

写 $t_i=|z_i|^2$，余下 $m=N-2$ 维向量为 $X_i$，满足 $|X_i|^2=1-t_i$，$Y_i$ 是其中一维。给定 $t$ 时，两个方向系统独立。用 $F(t)$ 表示带源的圆周配分，圆周上的读数保留长度 $\sqrt{t_i}$。写
$$
   U_i=F u_i=F\langle z_i\mid t\rangle,\qquad
   V_i=F v_i=F\langle\bar z_i\mid t\rangle .
$$
条件角积分使用均匀概率。在 $0<t_i<1$ 对每个点都有 $F,U_i,V_i>0$，由非负的有向边和荷展开及连通性得到。

将 $t$ 的先验密度和残余方向的配分一起记为
$$
 D(t)=\prod_i\left[\frac m2(1-t_i)^{m/2-1}\right]
             \int e^{\sum_{\{i,j\}}J_{ij}X_i\cdot X_j}
                              \prod_i d\sigma_{m-1}(X_i/|X_i|) .
$$
这里每个方向是球面上的均匀概率。给实向量 $b\ge0$，写
$$
 H_i(b)=D(t)\,\mathbb E\left[Y_i\sum_k b_kY_k\ \middle|\ t\right],
               \qquad A_i=H_i(p),\quad B_i=H_i(q).
$$
这些读数在开盒内为正，由实分量的符号积分或偶矩展开即可。令 $a_{ij}=J_{ij}/2$，非邻点取零，$\partial_i=\partial_{t_i}$。有
$$
 \boxed{\quad
 \begin{aligned}
       \partial_i U_i &=p_i F+\sum_j a_{ij}U_j ,
      &\partial_i V_i &=q_i F+\sum_j a_{ij}V_j ,\\
     -\partial_i A_i &=p_i D/2+\sum_j a_{ij}A_j ,
     &-\partial_i B_i &=q_i D/2+\sum_j a_{ij}B_j .
 \end{aligned}
 \quad}                                                               \tag{1}
$$
第一行是[带荷半径微分](occupation.md#正的微分递推)加上源的版本。直接看圆周展开，在 $U_i$ 的 $t_i^l$ 项中去掉一支与插入 $z_i$ 反号的腿，共有 $l$ 种选择。去负荷得到 $p_iF$，去边上反号腿得到 $a_{ij}U_j$。另一式对称。

第二行用欧氏分部。在固定其它点后，将 $X_i$ 的 Lebesgue 测度按半径平方 $r=1-t_i$ 切片。对任意支在 $(0,1)$ 的光滑测试 $g$，对
$$
         g(|X_i|^2)(b\cdot Y)
                         \exp\left(\sum_jJ_{ij}X_i\cdot X_j\right)
$$
取 $\partial_{Y_i}$ 并积分得零。导数作用在 $g$ 上给 $2g'(r)Y_i$，移项就给出第二行。边界上 $U_i,V_i$ 在 $t_i=0$ 消失，$A_i,B_i$ 在 $t_i=1$ 消失。因而用这两行做分部时不出现端点项。

## 穿过单边的混合读数

定义双线性积分
$$
           [L,R]=Z_{\rm tot}^{-1}\int L(t)R(t)\prod_i dt_i .
$$
在全图同时对 $Y$ 和 $T,Z$ 作[复线性转动](null.md#单侧转动)，有
$$
 \begin{aligned}
    [F,D]&=1,&
    [F,A_i]&=M_i/2,& [F,B_i]&=N_i/2,\\
    [U_j,A_i]&=\tfrac12\langle z_i z_j\rangle,&
    [V_j,B_i]&=\tfrac12\langle\bar z_i\bar z_j\rangle,&
    [U_j,B_i]&=\tfrac12\langle z_j\bar z_i\rangle-K_{ij}.
 \end{aligned}                                                        \tag{2}
$$
例如取转动 $DY_i=\bar z_i,\ Dz_i=-2Y_i,\ D\bar z_i=0$。作用量的导数为 $-2q\cdot Y$。依次对 $Y_i$、$Y_i\bar z_j$ 和 $Y_i z_j$ 作分部，给出所有含 $B_i$ 的公式。特别是 $[V_j,B_i]$ 在交换两个端点时严格对称，而 $[U_j,B_i]$ 保留真实有向边的平均净流。

## 配比的梯度恒等式

记 $\rho_i=U_i/V_i$，取非负实函数 $f$，在 $p$ 的支撑上为零。给任意实值二阶可微凸函数 $\phi$，记
$$
 d_\phi(y,x)=\phi(y)-\phi(x)-(y-x)\phi'(x).
$$
则
$$
 \boxed{\quad
 \begin{aligned}
 &\sum_i q_i f_i^2
   \left\{[F(\rho_i\phi'(\rho_i)-\phi(\rho_i)),B_i]
                     +\tfrac12[V_i\phi(\rho_i),D]\right\}\\
 &\hspace{8mm} +\sum_{i,j}a_{ij}f_i^2
                           [V_j d_\phi(\rho_j,\rho_i), B_i]\\
 &=\sum_{i,j}a_{ij}(f_i^2-f_j^2)[V_j\phi(\rho_j),B_i].
 \end{aligned}
 \quad}                                                               \tag{3}
$$
双指标求和读作有向和。式 (3) 先取 $\phi,\phi'$ 有界。常用的非负幂由下述直接可积条件或截断处理。

从 (1) 对 $V_i\phi(\rho_i)$ 求导。$p_i=0$ 时得到
$$
 \partial_i(V_i\phi(\rho_i))
 =q_i F(\phi(\rho_i)-\rho_i\phi'(\rho_i))
   +\sum_j a_{ij}V_j\big(\phi(\rho_j)-d_\phi(\rho_j,\rho_i)\big).
$$
两边乘 $f_i^2 B_i$ 后积分，左边把导数移到 $B_i$ 上，用 (1) 和 $a_{ij}=a_{ji}$，即得 (3)。

当 $\phi(x)=x$ 时，(3) 只剩
$$
          \frac12\sum_i q_i f_i^2 M_i
          =\sum_{i,j}a_{ij}(f_i^2-f_j^2)[U_j,B_i] ,
$$
由 (2) 即熟知的角流恒等式。取 $\phi(x)=x^2$ 时，有
$$
 \begin{aligned}
 &\sum_i q_i f_i^2
   \left\{[F\rho_i^2,B_i]+\tfrac12[V_i\rho_i^2,D]\right\}
  +\sum_{i,j}a_{ij} f_i^2[V_j(\rho_j-\rho_i)^2,B_i]\\
 &=\sum_{i,j}a_{ij}(f_i^2-f_j^2)[V_j\rho_j^2,B_i] .                   \tag{4}
 \end{aligned}
$$
这里及下文假定 $q_i>0$ 于 $f_i>0$ 的点及其所有邻点。于是 $V_i\ge q_i t_i$，由只用同点一支正荷的项得到。$U_i/t_i$ 在闭盒上有界，因为展开的每项至少包含 $t_i$ 一次且约去后仍绝对收敛。故 (4) 中涉及的所有 $\rho$ 都有界，界可依赖固定图和源。由[异号导数的符号](../center-plane/charge.md#全图的二阶符号)，
$u_i v_i\le t_i\le1$。
因此
$$
           [V_i\rho_i^2,D]
               =[F u_i^2/v_i,D]\ \ge\ [F u_i^3,D]\ \ge\ M_i^3 .
                                                                         \tag{5}
$$
这就把欲控的单端读数的三次方与一个非负的梯度代价配到了一起。
