# 从有限盘高度得到整个未来锥的伸缩群

**研究推导，待复核。** 取同一份[物理网](boost.md)，用[热探针](heat.md)的 $D(T,a),D_\rho,H,\eta_u,K_M$。本页是盘上二次式的**条件推论**，形式参考 Ising 的[盘上恒等式](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/Cone/Diamond.lean)、[去掉热平移](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/Diamond/CompletedLocal.lean)和[整锥平移](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/Domain/FutureWhole.lean)。无需 W。

## 输入

固定 $\rho>0$。对每个 $u>0$ 及每个复 $A\in\mathcal F(D_\rho)$，在 $\eta=\eta_u=e^{-uH}A\Omega$ 上假定存在实二次多项式 $q(T)=pT^2+bT+c$，使
$$
     \boxed{\qquad
         K_{D(T,a)}[\eta]=-\frac{2q(T)}a-q'(T)
                  \qquad(T\in\mathbb R,\ a>2\rho).
               \qquad}                                              \tag{1}
$$
系数可以依赖探针。不要求先给出共同算子，也不要求所有短盘。对有[双向角平均](../fixed/diameter.md)的物理网，[有限反演 (1)](../fixed/inverse.md#结论)给出这里的 (1)，$p=H[\eta]/2$。以下证明在一只 $\rho$ 上有 (1) 即得整锥标准。若在所用的每只 $\rho$ 上有 (1)，则得到相应各窗的生成元公式。热参量也可限于任意一列正数趋零。

## 真正的向量差

令 $R>\rho$，取
$$
       K_+=K_{D(-R/2,2R)},\qquad
       K_-=K_{D(-3R/2,2R)},\qquad
       D_0=K_+-K_-.
$$
这里 $D_0$ 仅表示两个生成元在共同域上的差，不作自伴性假设。由 (1)
$$
       K_{D(S-R,2R)}[\eta]=pR-q(S)/R,\qquad D_0[\eta]=-b.
$$
固定 $u$ 的全部 $\eta$ 成复线性稠密集，因 $D_\rho$ 内的循环性和 $e^{-uH}$ 的单射性。由[两张实开片 (1)](heat.md#两张实开片)，每个 $\eta$ 都在所涉任意有限组的共同算子域。因此将消去 $b,c$ 后的恒等式极化，得任意 $a,a_0>2\rho$ 的向量等式
$$
        K_{D(0,a)}\eta
          =D_0\eta+\frac{a_0}a\big(K_{D(0,a_0)}\eta-D_0\eta\big).
                                                                    \tag{2}
$$
特别，左边随 $a\to\infty$ **强**收敛，不必有控制一切 $a$ 的共同指数尾。

## 整锥标准

令 $V_+=\{(t,x):t>|x|\}$，$M=\mathcal F(V_+)$。取任意 $a_j\uparrow\infty$，
$$
       M_j=\mathcal F(D(0,a_j)),\quad
       P_j=\text{到 } \overline{\{(A\Omega,\overline{A^*\Omega}):A\in M_j\}}
                        \text{ 的正交投影}.
$$
图置于 $\mathcal K\oplus\overline{\mathcal K}$ 中。$P_j$ 单调强收敛至 $P$，其像为 $M$ 的同一图闭包，因为 $M=\bigvee_j M_j$ 且可作有界强星逼近。这时尚不预先假定 $M$ 的图单值。左上方块满足
$$
         B_j=(1+\Delta_{M_j})^{-1}
             =(1+e^{-2\pi K_{M_j}})^{-1}
               \ \longrightarrow\ B=P_{11}
                      \quad\text{强收敛}.
$$
对任意上述 $\eta$，由 (2) 有 $\sup_{j\ge j_0}\|K_{M_j}\eta\|<\infty$。在 $[0,1]$ 上取连续截断
$$
          f_N(r)=\min\{N,|\log(r/(1-r))|^2\},\qquad f_N(0)=f_N(1)=N .
$$
连续演算给 $\langle\eta,f_N(B)\eta\rangle$ 一致有界，故 $B$ 在 $0,1$ 的谱投影消去 $\eta$，由稠密性均为零。若 $A\in M$ 且 $A\Omega=0$，则 $(A^*\Omega,0)$ 在极限图内，故 $BA^*\Omega=A^*\Omega$，于是 $A^*\Omega=0$。再对任意 $X\in M$ 用到 $XA$，得 $A^*X^*\Omega=0$，由循环性 $A=0$。故
$$
             \boxed{\quad \Omega\ \text{在 }\mathcal F(V_+)
                         \text{ 上循环且分离}.\quad}                  \tag{3}
$$
于是 $B=(1+\Delta_M)^{-1}$。将 $r\mapsto\frac1{2\pi}\log(r/(1-r))$ 与预解函数复合，可连续补到两端，故 $K_{M_j}$ 强预解收敛到 $D=K_M$。相应模群强收敛，亦可将两端作小尾截断直接得到。把 (2) 代入 $(K_{M_j}-i)^{-1}(K_{M_j}-i)\eta=\eta$，得 $\eta\in\operatorname{Dom}D$ 和 $D\eta=D_0\eta$。

## 真实局部速度

若 $(\xi,\xi^\sharp)$ 在 $D_\rho$ 的物理 Tomita 图内，则取 $A_n\Omega\to\xi,\ A_n^*\Omega\to\xi^\sharp$。在固定 $u>0$，[热尾 (1)](heat.md#两张实开片)用于两份逼近之差，给出 $K_\pm e^{-uH}A_n\Omega\to K_\pm e^{-uH}\xi$。故由 $D$ 闭性得 $D e^{-uH}\xi=D_0 e^{-uH}\xi$。若 $\xi$ 对 $H$ 光滑，用[实轴尾 (3)](heat.md#直到实轴)和同一闭性撤去 $u$，遂有
$$
             \boxed{\quad
                \xi\in\operatorname{Dom}D,\qquad
                D\xi=(K_+-K_-)\xi\quad(R>\rho).
                \quad}                                              \tag{4}
$$
这里也可将 (1) 同时传到上述 $\xi$，因为三项系数由固定三只盘的读数线性恢复。若 $\mathscr T$ 是真实平面复共轭，$\mathscr T K_\pm\mathscr T=K_\mp$，因两盘经时间反演互换且真空不变。因此 $\mathscr T\xi=\xi$ 时有 $\mathscr T(iD\xi)=iD\xi$。用此结论不必先把 $D_0$ 的定义域证明为 $D$ 的核心。

## 伸缩与限制

对每个闭未来方向 $w$，$U(sw)$ 的生成元非负，且在 $s\ge0$ 时保持 $M$ 向内。由与[楔上的平移作用](../modular/axisboost.md#楔代数)相同的 Borchers 关系及任意向量可表为两个未来向量之差，
$$
       V(r)=e^{irD},\qquad
       V(r)U(x)V(-r)=U(e^r x),\qquad
       V(r)e^{-uH}V(-r)=e^{-e^r uH}.                                \tag{5}
$$
$V(r)$ 固定真空，与保时向 Lorentz 群、内部自旋对称和[物理紧群](boost.md#群与楔)对易，因为这些酉保持 $M,\Omega$。由模群保持 $M$ 及 (5)，它把每个平移未来锥的代数送到相应伸缩后的代数。特别，
$$
        V(r)\mathcal F(V_++x)V(-r)=\mathcal F(V_++e^rx).
$$
$V(r)$ 约化到磁空间，为[磁外网](../fixed/lift.md#连通开区的单次压缩) $\mathcal N(V_+)$ 的模群。事实上紧群平均将 $M$ 的真空图投影到其不动部分在磁空间的图，由 (3) 及该文 (4) 即得。不由上述整锥作用单独断言原磁场具有伸缩律。

同一证明在指向过去的盘 $D(-a,a)$ 上给 $K_{V_-}\xi=-D\xi$，因为 (1) 在此读成 $b-2c/a$。平移未来锥后还可比较 $-q'(T)$ 和 $U(T)D U(-T)=D-TH$ 在上述探针上的读数，得到 $2p=H[\eta]$。后一向量式在共同域上直接对 (5) 的时间平移求导。
