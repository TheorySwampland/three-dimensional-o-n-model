# 任意联络方向的物质极化上界

**研究推导，待复核。** 从原格复标量的分部积分得到任意格点联络方向的极化比较。这里只要求[统一径向尾](../diagonal/density.md#零背景的常模和涨落)、[真空加法中心](center.md#结论)和[曲率的高斯上界](maxwell.md#定理二分出-coulomb-自能)，不使用中间层的角变化公式。

## 定义和结论

取[普通 GG 参数及有界物理质量平移](upper.md#结论)。联络 $b$ 的真空权中，只将**标量跳跃项**的 $b$ 换成 $b+v$，以 $W(v)$ 记配分除原真空。$v$ 是实原格键表。以
$$
      \Gamma(v)=-\left.\frac{d^2}{dt^2}\log W(tv)\right|_{t=0}
$$
记极化。由[物质闭游走表示 (2)](insertion.md#包含全部绕数的标记律)，它是 $\sum_\gamma N_\gamma\oint_\gamma v$ 的二阶矩。改变积分变量移回紧联络，实曲率 $F=db+2\pi m$，得另一个表达式
$$
     \Gamma(v)=g^{-2}\|dv\|^2
                         -g^{-4}\mathbb E\langle F,dv\rangle^2 .   \tag{1}
$$
此式保留所有调和模式。设 $K_b=\nabla_b^*\nabla_b$，$\nabla_b\phi(x,y)=e^{ib_{xy}}\phi_y-\phi_x$。取 $\mu^2=C_*g^2\log(1/g)$，$C_*$ 充分大。对充分小 $g$、各层热力学聚点和任意有限支实方向有
$$
\begin{aligned}
     0\le \Gamma(v)&\le
          \mathcal P_\mu(v)+C\mu\|v\|^2,\\
    \mathcal P_\mu(v)&=\left.\frac{d^2}{dt^2}
                   \log\det_{\mathbb C}(K_{tv}+\mu^2)\right|_{t=0}
          \le C\min\{\mu^{-1}\|dv\|^2,\,
                          \langle v,\sqrt{d^*d}\,v\rangle\}.
\end{aligned}                                                       \tag{2}
$$
无限格行列式的二阶导数按回路之和读取。第一式右侧的 $\|v\|$ 亦可改用横向投影的范数，由梯度消去和 $\ell^2$ 逼近。更靠近零频率时，(1) 自己给出 $g^{-2}\|dv\|^2$。

## 线性向量场的分部积分

在有限环面恢复复标量 $\phi$ 的相位。以下导数、内积和迹用两个实分量，同一个复线性 Hermitian 矩阵在实迹下多一倍。记 $S$ 为真空作用，
$$
  B=\partial_v K_b,\quad D=\partial_v^2K_b,\quad C=(K_b+\mu^2)^{-1},
  \qquad H=\nabla_\phi^2 S=K_b+V'' .
$$
$V$ 是全部单点势。置 $J=\tfrac12(\phi,B\phi)_{\mathbb R}$，由共轭反号有 $EJ=0$。于是
$$
       \Gamma(v)=\tfrac12 E(\phi,D\phi)- E J^2 .
$$
对给定规范背景下的标量向量场 $w$，记 $\delta w=(w,\nabla_\phi S)-\operatorname{div}_\phi w$。分部积分一次和两次分别给
$$
      E[J\delta w]=E(B\phi,w),\qquad
      E(\delta w)^2=E(w,Hw)+E\operatorname{Tr}(\nabla_\phi w)^2 .
$$
本页仅需常量和线性向量场，高斯及四次势使无穷处边界项消失。$w$ 可依赖全部联络，导数只取标量变量。

取 $w=CB\phi/2$。由 $E(J-\delta w)^2\ge0$，
$$
   E J^2\ge \tfrac34 E(B\phi,C B\phi)
           -\tfrac14 E\operatorname{Tr}(B C B C)
           - E(w,(V''-\mu^2)w).                                    \tag{3}
$$
另对任一依赖联络的实列 $u$，以 $(u,\phi)$ 代 $J$，$C u$ 代 $w$，同一平方展开给
$$
        E(u,\phi)^2\ge E(u,C u)
                           - E(C u,(V''-\mu^2)C u).               \tag{4}
$$
尤其将 (4) 用于 $B C^{1/2}$ 的每一列后相加，(3) 的第一项中 $E(B\phi,C B\phi)$ 可下界为 $E\operatorname{Tr}(B C B C)$ 减尾部。再设 $D_0$ 为按端点计 $\sum_{e\ni x}v_e^2$ 乘单位矩阵的对角算子，则
$$
          (\phi,(D_0-D)\phi)=\sum_{e=xy}v_e^2
                                       |\phi_x-e^{ib_e}\phi_y|^2 .
$$
对每个右侧实线性泛函也用 (4)。总合得到
$$
 \begin{aligned}
 \Gamma(v)\le{}&
     \tfrac12 E\operatorname{Tr}(C D-C B C B)
        +\tfrac12\sum_x (D_0)_{xx}
             \big(E|\phi_x|^2-2E C(x,x)\big)
        +\text{尾项}.
 \end{aligned}                                                       \tag{5}
$$
末式的 $C(x,x)$ 用复分量的实对角值。

## 截断和对角差

单点 Hessian 满足 $V''_x\preceq Cg^2(1+|\phi_x|^2)I$，所以
$$
            V''-\mu^2 I\preceq \operatorname{diag}(R_x),\qquad
       R_x=Cg^2(1+|\phi_x|^2)\mathbf1_{|\phi_x|^2>A\log(1/g)} .
$$
以 $C_*$ 随 $A$ 增大。由统一平方指数矩，$\|R_x\|_{L^2}\le C g^{20}$ 可同时取得。用 $G_\mu$ 表普通有质量协方差，按路径 $|C(x,y)|\le G_\mu(x,y)$，行和为 $\mu^{-2}$。记 $B_0$ 为逐键取 $|v_e|$ 的无向邻接矩阵，$\|B_0\|_{\rm HS}^2=2\|v\|^2$。则 (3) 尾项的绝对上界是
$$
       Cg^{20}\sum_x\left(\sum_y(G_\mu B_0)(x,y)\right)^2
                      \le C g^{20}\mu^{-4}\|v\|^2 .
$$
这里用了 $E(R_x|\phi_y||\phi_z|)\le Cg^{20}$，每行最多六个邻边。对 $B C^{1/2}$ 列使用 (4) 的尾部时，$C B C^{1/2}$ 的每行范数被 $C'\mu^{-1}$ 乘 $G_\mu B_0$ 的该行范数控制。故总尾部至多 $C g^{20}\mu^{-6}\|v\|^2$。对 $D_0-D$ 中每个加权边差列，类似地用 $G_\mu$ 两端点的列之和，代价至多 $C g^{20}\mu^{-4}\|v\|^2$。这些界只取正部，无须在整个环面排除大场。

真空 $E|\phi_x|^2\le2G_*+C(1+N)g^2+o(1)$，由[加法中心误差](center.md#结论)与[物理质量平移](upper.md#两种齐次质量下的模长)。另一方面
$$
                         E C(x,x)\ge G_*-C'\mu .
$$
在 $x$ 周围半径 $\lceil1/\mu\rceil$ 的盒内取[局部实势规范](upper.md#两种齐次质量下的模长)，单链二阶矩至多 $C g^2$。试用该盒普通 Dirichlet 无质量 Green 核列 $f$，外延零，$f_x\ge G_*-C\mu$，$\|f\|^2\le C/\mu$，$\|df\|^2=f_x$。变分下界 $C(x,x)\ge2 f_x-(f,(K_b+\mu^2)f)$ 取平均仅多损失 $C(g^2+\mu^2)/\mu$。这处理了 (5) 的第二项。

## 磁行列式的二阶项

(5) 第一项逐背景正是 $\log\det_{\mathbb C}(K_{b+t v}+\mu^2)$ 的二阶导数。展开为闭路时是
$$
    \sum_{l\ge1}\frac{p^l}{l}\sum_x E_x
         \left[\mathbf1_{S_l=x}\cos\left(\oint b\right)
                          \left(\oint v\right)^2\right],
                 \qquad p=\frac6{6+\mu^2}.
$$
将余弦换成一即得第一式。固定层 $p<1$，每长度的内和至多 $C l^2\|v\|^2$，故可按长度送体积。为给第二式，在无限格取根点 Fourier 变换，频率 $k$，置 $\lambda(k)=4\sum\sin^2(k_i/2)$，以 $v_T$ 表横向部分。按[桥的面积界](../gauge/coulomb.md#闭游走的充分条件)，内和在每个动量至多 $C\sqrt l\,\lambda(k)|\widehat v_T(k)|^2$。若不减平面波在根点的常向量，直接用两半的鞅等距，则另有 $Cl^{-1/2}|\widehat v_T(k)|^2$。乘 $p^l/l$ 求和，单用前者得 $C\mu^{-1}\lambda(k)$；按 $l\lambda(k)\le1$ 或 $>1$ 依次用两者得 $C\sqrt{\lambda(k)}$。证毕。
