# 从既有的非高斯列到单位荷单流

**研究推导，待复核。** 以下 $0,1,2$ 对应三个正方向，取第 $2$ 轴为时间。内部颜色另记 $1,2$。零场、最近邻、单位自旋的余弦 XY 自由态，先取全格。记 $J(v_1,v_2)=(-v_2,v_1)$，$b=(x,x+e_i)$，$p_b=a(x+e_i/2)$，
$$
 z_x=e^{\mathrm i\theta_x},\quad G(x)=\langle s_0\cdot s_x\rangle,\quad
 j_b=\beta\sin(\theta_{x+e_i}-\theta_x),\qquad
 c_b=\beta\cos(\theta_{x+e_i}-\theta_x).
$$
两个测试采用不同的单位，
$$
 \Phi_a(f)=q_a\sum_x f(ax)\cdot s_x,\qquad
 j_a(h)=\sum_b A_b(h)j_b,\qquad
 A_b(h)=\int_0^a h_i(ax+te_i)\,dt .
$$
这里 $q_a=a^3z(a)>0$ 已含体积，$A_b$ 是无量纲转角，$A(d\xi)_b=\xi(a(x+e_i))-\xi(ax)$ 精确成立。单流用中点 $a h_i(p_b)$ 有相同极限。

## 一条可直接使用的临界列

在 $\beta=\beta_\chi$ 采用 [XY 非高斯定理](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/7da6bd95514d8f4206adebd4193debe6481a6946/ONModel3D/QuantumFieldTheory/SpinField/NonGaussian/Result.lean#L13-L25) 的 $\nu,F,a_n,\mu$。按[定义](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/7da6bd95514d8f4206adebd4193debe6481a6946/ONModel3D/QuantumFieldTheory/SpinField/NonGaussian/Definition.lean#L21-L84)，
$$
 N=\lfloor a^{-1}\rfloor,\quad X_N=\sum_{|x|_\infty\le N}G(x),\qquad
 q_a=(N^3X_N)^{-1/2}.
$$
自由态的唯一选取指自由耗尽所得的矩，见[自由边界与反射](../../../ising-to-o-n/work/infrared/scale.md#自由态与两个方向的反射)。不需要任意 Gibbs 态唯一，也不等同两个临界阈值。紧盒二阶矩界来自 $X_{CN}\lesssim_C X_N$，按[逐颜色配对](../../../ising-to-o-n/work/os/cluster.md)有所有固定阶的一致可积性。因而在这条弱收敛列上可直接取各磁矩极限。

**分离见证。** 任取两枚非负、非零、紧支光滑实窗 $f,g$，有
$$
 C(f,g)=\mathbb E[\Phi^1(f)\Phi^1(g)]>0 .
$$
确实在严格四窗亏损中取 $(f,g,g,g)$。按坐标展开铁磁指数，四阶矩在格点非负，极限仍非负。负四阶累积量给
$0\le\mathbb E[\Phi^1(f)\Phi^1(g)^3]<3C(f,g)C(g,g)$。这一步也适用于支撑任意远离的两窗，不必从重构场倒推欧氏接触项。

**结论。** 再取一条共同子列，在其上每个 $h$ 和任意个可重叠磁窗的单流配对收敛为 $\mathcal I(h;f_1,\ldots,f_n)$。它在流位置光滑，在磁位置局部为有符号测度，并且
$$
 \boxed{\displaystyle
 \mathcal I(d\xi;f_1,\ldots,f_n)=
 \sum_k \mathbb E\!\left[\Phi(-\xi J f_k)
                     \prod_{l\ne k}\Phi(f_l)\right] .}                 \tag{1}
$$
这是[单键面积因子与 Ward (2)–(3)](../../../ising-to-o-n/work/ising-iii/current.md#单键的面积因子)在上述列上的应用。把 $n=2$ 的磁窗取为 $f e^1,g e^2$ 且支撑互离，令 $\xi$ 在其邻域依次为一和零，右端为 $-C(f,g)<0$。左端只用与磁支撑有正距离的流。因而存在非零的分离三点读数。用 $z_x$ 时有 $\delta z_x=\mathrm i\xi(ax)z_x$，固定了电荷单位。

证明同样适用于随列变化的 $0<\beta_a\le\beta_\chi$ 和任意 $q_a$，只须有紧盒磁二阶矩界及所取磁矩极限。折叠及面积估计中的 $\beta_a$ 已在 $j_b$ 内，没有逆温差分母。此时只要有一对非零分离协方差，无须四窗严格亏损。

## 扭转响应与角流的区别

用终点减起点的 $d$，其计数伴随记 $d^*$。在有限自由盒作 Fourier 展开，正权 $\prod_b I_{n_b}(\beta)$ 中 $I_k$ 为修正 Bessel 函数。令 $P_q$ 是 $d^* n=q$ 的归一整数流律，$C_q=\langle e^{-\mathrm i q\theta}\rangle$。对中性整数荷表 $q$，
$$
 \begin{aligned}
 U_A&=\exp\!\left\{\sum_b\beta[\cos(d\theta_b+A_b)-\cos d\theta_b]\right\},\\
 F_q(A)&=\langle e^{-\mathrm i q\theta} U_A\rangle
       =C_q\,\mathbb E_q e^{\mathrm i(n,A)},\qquad
 F_q(A+d\xi)=e^{\mathrm i(q,\xi)} F_q(A).
 \end{aligned}                                                       \tag{2}
$$
这里 $d\theta_b=(d\theta)_b$，$q\theta=\sum_xq_x\theta_x$。对固定有限支撑 $A,q$ 取自由极限即可，有限个相位的联合特征函数在零连续。对有限槽也可直接对有界自旋密度比微分。记 $\chi(A)=F_0(A)$。则
$$
 \begin{aligned}
 \mathbb E_0[n_b n_d]&=\delta_{bd}\langle c_b\rangle-\langle j_b j_d\rangle,\\
 0\le\mathbb E_0(n,A)^2&\le\beta\sum_b A_b^2 .                         \tag{3}
 \end{aligned}
$$
$j$ 的平方接触项与 $n$ 的平方接触项不可混用。例如 $A=A(d\xi)$ 时 $(n,A)=0$ 恒成立，$\langle j_a(d\xi)^2\rangle=\sum_b A_b^2\langle c_b\rangle$，对非恒定 $\xi$ 在固定正温度为 $a^{-1}$ 阶。

任意阶都可按集合分拆精确换算。对每个块 $B$ 取
$$
 L_B=\sum_b\beta\cos\!\left(d\theta_b+|B|\pi/2\right)
                      \prod_{k\in B} A_{k,b} .
$$
则
$$
 \mathrm i^m C_q\,\mathbb E_q\prod_{k=1}^m(n,A_k)
  =\sum_{\pi\in\mathcal P([m])}
      \left\langle e^{-\mathrm i q\theta}\prod_{B\in\pi}L_B\right\rangle . \tag{4}
$$
这是在 $A=0$ 对 (2) 逐次求导。$L_{\{k\}}=-\sum_b j_b A_{k,b}$，二元块给 $-c_b$，三元块给 $j_b$，四元块给 $c_b$。支撑两两分离时只剩单元块，故实 Fourier 流读数等于实欧氏角流读数乘 $\mathrm i^m$，特别二阶负、四阶正。其余读数由 (2) 固定接触处方。对梯度槽使用 (2) 的最后一式，可精确降一阶，所得因子为 $(q,\xi)$。连续极限的该递推需要相应读数同时收敛。

## 何时可称为局域算符

* (1) 给磁矩上的分布插入。若只要互离的原格多流，已有[壳预测上界及宽间隙比](../../../ising-to-o-n/work/ising-iii/current-shell.md#多点与局部性)这一充分条件。它与磁场上可读的局部代表是两项问题。
* 若在同一列有[局部磁代表 K2](../../../ising-to-o-n/work/ising-iii/current-shell.md#多点与局部性)与[磁共形及径向输入 M、R](../../../ising-to-o-n/work/ising-iii/pair.md#结论与适用范围)，磁场单分量归一到 $|x|^{-2\Delta}$，$1/2<\Delta<1$，则[四磁腿检验](../../../ising-to-o-n/work/ising-iii/internal.md)给 $B_J>0$。由双磁模板得局域维二守恒初级，分离二点系数 $C_J=1/(16\pi^2 B_J)$。最低磁层单纯时，规范化模板有含重叠磁窗的全磁阶单流 Ward。原键流与模板在两磁腿以外仍可能有不耦合到两磁腿的初级分量。
* [非零全格距弱极限](../../../ising-to-o-n/work/xy-cft/normalization.md#全列给出的严格改进)给严格范围 $1/2<\Delta<3/4$，可接[最低磁层](../../../ising-to-o-n/work/ising-iii/flow.md)。仅有上述非高斯子列时不引用全格距结论。条件共形的其它入口见[临界场索引](../../../ising-to-o-n/work/xy-cft/README.md)。
