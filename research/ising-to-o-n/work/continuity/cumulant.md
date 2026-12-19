# 整数电流的四阶正性与温度微分

取任意有限铁磁 XY 图，无自环，$J_e>0$，给每条边一个参考方向。下文也允许把若干点固定为角零的外部标签。按[整数流记号](winding.md)，记 $I$ 为各边的净量，守恒只施于内部顶点。定义
$$
 P(A)=\log\mathbb E e^{A\cdot I},\qquad V(A)=\nabla^2 P(A),\qquad V=V(0),
 \qquad D(A)=-\log\mathbb E e^{i A\cdot I}
$$
用于实边向量 $A$。后者存在，因为它是实角配分函数比的负对数。本文的四阶量是**整数电流**的累积量，不能将其符号直接用于磁场。

## 共同无向图

合并两个独立副本。记 $M$ 为带编号的全部无向边副本，$\alpha$ 为各副本的原方向，$\delta$ 为把第二套反向后的方向。给定 $M$，$\alpha,\delta$ 是独立同律的均匀合格定向。确实，边副本在两定向相同时分给第一套，不同时分给第二套，原始有向计数的阶乘在编号后完全消去。分别守恒恰好等同于两套原流各自守恒。以下对所有标号副本用指标 $c$，原图所在边用 $e(c)$，令
$$
 S_e=\sum_{c:e(c)=e}\alpha_c,\qquad
 U_A(M)=\mathbb E[e^{A\cdot S}\mid M],\qquad
 R_{ef}(M)=\mathbb E[S_e S_f\mid M].
$$
$S$ 是两物理流之和，$\delta$ 给两流之差。故
$$
 \boxed{\quad
 \mathbb E[U_A U_B]=\exp\{P(A+B)+P(A-B)\},\qquad
 \mathbb E U_A=\exp(2P(A)).
 \quad}
\tag{1}
$$
由于总副本数有所有指数矩，在复参数上右侧可直接用两个矩母函数的乘积替换，以下有限阶微分均合法。

## 四阶张量

$\mathbb E R=2V$。在 (1) 两个参数分别取两次导数并减去均值乘积，得
$$
 \boxed{\displaystyle
 2\kappa(I_e,I_f,I_g,I_h)=
 \operatorname{Cov}(R_{ef},R_{gh}).}
\tag{2}
$$
事实上对 $P(A+B)+P(A-B)$，原点的一阶导和混合的 $A,B$ 二阶导为零，因此没有其他交叉项。四阶核按任意两腿对另外两腿展开时均为半正定，允许任意实的二阶张量测试。特别地
$$
 \kappa_4(A\cdot I)\ge0,\qquad
 \kappa(A\cdot I,A\cdot I,B\cdot I,B\cdot I)
 =\tfrac12\operatorname{Var}(A^\mathsf T R B)\ge0 .
$$
这也给 $\operatorname{Cov}(A^\mathsf T R A,B^\mathsf T R B)=\operatorname{Var}(A^\mathsf T R B)$，左边的非负性不需要对 $M$ 假定 FKG。

在 (1) 用 Cauchy–Schwarz，令 $A=(x+y)/2,\ B=(x-y)/2$，得到
$$
 P(x+y)+P(x-y)\ge 2P(x)+2P(y).
$$
将 $y$ 沿任意方向趋零，结合[实角方向的同一比较](../walsh/finite/opposite.md)，有
$$
 V(x)\succeq V,\qquad \nabla^2D(x)\preceq V,\qquad
 0\le D(x)\le\tfrac12 x^\mathsf T V x\le P(x).
\tag{3}
$$
特别是纯虚偏移增压对任一方向的响应在零处最小。这里不主张 Hessian 沿每一条射线单调。若 $A$ 有零方差，它在每个允许流上的读数都为零，(3) 也包括此情形。

## 增边导数

对 $I$ 取实线性测试 $A$，记 $Y=A^\mathsf T V A$。有逐边的精确恒等式
$$
 \boxed{\quad
 2\partial_{\log J_e}Y=
 \mathbb E\frac{[(R A)_e]^2}{M_e},\qquad 0/0=0 .
 \quad}
\tag{4}
$$
写两份物理电流为 $I,I'$，边副本数为 $N_e,N'_e$。左侧就是
$$
 \mathbb E\left[((A\cdot I)^2-(A\cdot I')^2)(N_e-N'_e)\right].
$$
第一个括号等于和方向读数乘差方向读数，第二个括号等于 $\sum_{c:e(c)=e}\alpha_c\delta_c$。条件独立与同边标号的对称性即给 (4)。这与[带源二点的温度导数](../infrared/sharpness/flow.md)不同，此处没有改变真空流的散度。

令 $J_e=\beta b_e$，$\beta>0$、$b_e>0$，记 $D_0=\operatorname{diag}(\mathbb E N_e)$，$\mathbb E N_e=J_e\langle\cos\nabla_e\theta\rangle$。对 (4) 作 Cauchy–Schwarz，用 $\mathbb E M_e=2\mathbb E N_e$ 得
$$
 \partial_{\log\beta}V\succeq V D_0^{-1} V.
\tag{5}
$$
沿同样的两套有向流方法，还可估计增边导数的平方。令 $L=\sum_e t_e N_e$，$t_e$ 任意实数。因 $M$ 含两份总重数，
$$
 \operatorname{Cov}(A^\mathsf T R A,\sum_e t_e M_e)=
 2\operatorname{Cov}((A\cdot I)^2,L)
 =2\sum_e t_e\partial_{\log J_e}Y .
$$
此处混合乘积因单份流反向对称为零。由 (2) 与 $\operatorname{Var}(\sum t_e M_e)=2\operatorname{Var}L$ 得
$$
 \left(\sum_e t_e\partial_{\log J_e}Y\right)^2
 \le \kappa_4(A\cdot I)\operatorname{Var}L .
\tag{6}
$$
除非 $Y=0$，否则 (5) 给严格正的标量导数，所以 (6) 还给严格正的四阶累积量。

## 立方环面的局部化

在边长 $n$ 的三维周期立方体，取 $A=1/n$ 于第一方向的全部边，其他边取零，则 $A\cdot I=W_n$。记 $Y_n=\operatorname{Var}W_n$，$g_n$ 为最近邻点积。平移、反射及守恒给 $VA$ 在第一方向每边等于 $Y_n/n^2$，其他方向为零。因此
$$
 \partial_{\log\beta}Y_n\ge Y_n^2/(\beta g_n n).
\tag{7}
$$

还有一条保留绕圈稀疏性的加强。给定 $M$，在 $\alpha$ 上逐点独立均匀配对入、出箭头。对单个标号副本 $c$，写 $L(c)$ 为通过它的无向圈，$w(L)$ 为第一方向的代数绕数，令
$$
 P_c=\Pr(w(L(c))\ne0\mid M),\qquad
 B_c=\mathbb E[w(L(c))^2\mid M].
$$
给定无向配对，各圈独立公平定向，故 $J_c=\mathbb E[\alpha_c A\cdot S\mid M]$ 只有同一圈贡献，且 $|J_c|\le\sqrt{P_c B_c}$。由 (4) 有 $\mathbb E\sum_c J_c^2=2\partial_{\log\beta}Y_n$。为进一步利用环绕的代数抵消，取通过 $c$ 的边的时间坐标相距 $\lfloor n/2\rfloor$ 的第一方向截面 $\Gamma(c)$。则
$$
 \sqrt{|J_c|}
 \le\sum_{d\in\Gamma(c)}
           \Pr(L(d)=L(c)\mid M).
\tag{8}
$$
事实上 $A\cdot S$ 可在该截面读出。条件 $M,\alpha_c=+1$ 并切掉 $c$，剩余恰是带两端头的均匀定向，开迹为原来穿过 $c$ 的圈去掉该副本。由[定向平方界](../os/direction.md)，$|\mathbb E[\alpha_c\alpha_d\mid M]|$ 至多是同圈概率平方。求和后开平方即得 (8)。

令 $B=\mathbb E\sum_{c\ {\rm 第一方向}}\sum_{d\in\Gamma(c)}\Pr(L(d)=L(c)\mid M)$。用 $\mathbb E\sum_{c\ {\rm 第一方向}}J_c=2nY_n$、(8) 及 Hölder 即得
$$
 (2nY_n)^3\le 2 B^2\partial_{\log\beta}Y_n .
\tag{9}
$$
这个量涉及相距半个周期的圈截面访问数。它在 $M$ 的双份律下取样，不能以[单份圈公式](../lee/circuit.md)的圈数直接代替。要用 (9) 在临界点控制 $Y_n$，还需强于按两截面所有边对直接求和的估计。
