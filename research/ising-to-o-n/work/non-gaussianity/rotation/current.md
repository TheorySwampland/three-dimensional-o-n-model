# 条件圆周的双角恒等式与源边计数

**研究推导，待复核。** 此页是有限图恒等式，不要求临界、标度或 W。任取非负耦合的圆周图，允许各点有不同的固定半径。加非负同向实场 $t X_f$，$t>0$。$X_i,Y_i$ 是实际半径下两根正交坐标乘 $\sqrt2$。$f_i$ 含一切磁窗格点单位。为每个格点添一条到同一外顶点的边，其耦合为 $t\sqrt2 f_i$ 乘格点半径。外顶点自旋固定为第一轴；这与它也积分后再固定整体方向相同。

给任意边实表 $b$，边的取向事先任意指定。设
$$
       F_b(s)=\int\prod_e
             \exp\!\left(J_e\cos(\nabla_e\varphi+s b_e)\right)d\varphi ,
$$
普通边的 $J_e$ 已含两端半径，源边按上述定义。取 Haar 概率测度。这里和下面不对 $F_b$ 除以原配分。$F_b(s)/F_b(0)$ 是一个实对称流读数 $I(b)$ 的特征函数。确实将每条边的指数作整数 Fourier 展开，在顶点积分只留下平衡整数流，所有系数非负。写
$$
      K(b)=\operatorname{Var}I(b),\qquad
               Q(b)=\kappa_4(I(b)) .
$$
$K(b,c)$ 表相应双线性型，$Q$ 为四次型。

## 给定同一份边计数

对非负整数边表 $n$，记
$$
      U_n(s)=\int\prod_e
                      \cos(\nabla_e\varphi+s b_e)^{n_e}\,d\varphi .
$$
有
$$
          F_b(s+u)F_b(s-u)
              =\sum_n \prod_e\frac{(2J_e)^{n_e}}{n_e!}\,
                                              U_n(s)U_n(u).         \tag{1}
$$
确实把两份角写成 $\varphi+\psi,\varphi-\psi$，这是环面上的满同态，推前 Haar 仍是乘积概率。外点的角在两份里都取零。逐边的余弦和是两个余弦的二倍乘积，展开即可。若 $U_n(0)=0$，按各余弦的两个指数项展开，任意 $s$ 都为零。否则 $U_n(s)/U_n(0)$ 也是实对称的特征函数，具体是在边 $e$ 上给 $n_e$ 份独立公平正负号，条件于各点流平衡。每份符号乘 $b_e$ 求和，记其条件方差为 $V_n(b)$。这个条件方差非负，极化可得 $V_n(b,c)$。

按 (1) 在 $s=u=0$ 的权除以 $F_b(0)^2$ 给 $n$ 概率，用 $\mathbb E_n$ 表示。此律不依赖扭转表。由 (1) 在 $u=0$ 取二次导数，及在两变量各取二次的对数导数，得
$$
       \boxed{\quad
           \mathbb E_n V_n(b)=2K(b),\qquad
           \operatorname{Var}_n V_n(b)=2Q(b).
       \quad}                                                       \tag{2}
$$
后式的左边来自同一个计数表上的两份条件独立流；右边是 $\log F_b(s+u)+\log F_b(s-u)$ 的混合四次导数。特别地 $Q(b)\ge0$。各阶导数的绝对收敛由固定有限图上的指数级数及 $V_n(b)\le(\sum_e n_e|b_e|)^2$ 保证。

## 源边上的任意有号测试

对任意有号实表 $\ell_i$，仅在源边放
$$
                 N(\ell)=\sum_i\ell_i n_{i,*}.
$$
给所有源边耦合乘 $e^{z\ell_i}$，$K_z(b)$ 表变更后的方差，$b$ 固定不动。由 (1) 的权和 (2) 有
$$
 \begin{aligned}
   \operatorname{Cov}_n(V_n(b),N(\ell))&=2\,\partial_z K_z(b)|_0,\\
   \operatorname{Var}_n N(\ell)
          &=2t\langle X_{f\ell^2}\rangle
                       +2t^2\operatorname{Var}X_{f\ell}.
 \end{aligned}                                                       \tag{3}
$$
第一式对 $K$ 的导数也可以沿 $f+z f\ell$ 取。第二式是 $2\log F_b(0)$ 对 $z$ 的二次导数。记录全平方为
$$
       \boxed{\quad
       \tfrac12\operatorname{Var}_n\!\big(V_n(b)-N(\ell)\big)
         =Q(b)-2\,\partial_z K_z(b)|_0+
                         t\langle X_{f\ell^2}\rangle
                                  +t^2\operatorname{Var}X_{f\ell}.
       \quad}                                                       \tag{4}
$$
各式关于边表可作多线性极化，$n$ 的同一底层律不变。

## 只扭源边时的物理导数

在源边取 $b_{i,*}=\theta_i$，普通边取零，简写 $K(\theta),Q(\theta)$。记 $h=f\theta$，$\langle X_r\rangle=m(r)$，$C(r,s)=\langle Y_rY_s\rangle$。则
$$
 \begin{aligned}
       K(\theta)&=t m(f\theta^2)-t^2 C(h,h),\\
       Q(\theta)
           &=t m(f\theta^4)-4t^2 C(h,f\theta^3)
                         +3t^2\operatorname{Var}X_{f\theta^2}\\
           &\quad -6t^3\operatorname{cum}(X_{f\theta^2},Y_h,Y_h)
                                      +t^4\kappa_4(Y_h).
 \end{aligned}                                                       \tag{5}
$$
事实上在物理配分中把实场旋到各自角 $s\theta_i$。指数的一至四次导数依次为 $Y,-X,-Y,X$ 的相应窗读数，各含一个 $t$。用 $\log F_b$ 的二次和四次导数即得。变更 $f$ 时，(5) 中的 $h$ 及所有 $f\theta^j$ 都要一起变更。
