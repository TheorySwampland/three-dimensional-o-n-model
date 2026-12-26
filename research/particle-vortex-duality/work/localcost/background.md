# 一般面积阶荷表的紧支背景

**研究推导，待复核。** 以下处理点数允许增长的表。真实格点上只将同一细胞的荷相加。宏观位置而非微观位置上的抵消通过整表极限实现。

## 输入与结论

取 $\epsilon=a_N=d5^{-N}$，$N,L\to\infty$ 任意联动。$q=\sum_i n_i\delta_{p_i}$ 为中性整数表，物理位置为 $x_i$，记
$$
      \rho_{N,L}=\sum_i(n_i/L^2)\delta_{x_i/L}\rightharpoonup\rho,
        \qquad \sum_i|n_i|\le K L^2,\qquad x_i/L\in K_0               \tag{1}
$$
其中 $K_0$ 为固定紧集，$n_i\ne0$。令 $V=V_\rho$ 为[连续 Coulomb 场](measure.md#费用)，$C=e^2/(4\pi^2)$。格上实际弧度 Coulomb 面为 $U=2\pi\ast^{-1}(-D G_{\mathbb Z^3} q)$。可在边长 $O(L)$ 的物理盒内作[逐层确定背景](../step/field.md#数据) $A,F$，$F$ 有整数弦且散度读出 $q$。它有如下性质。

* 写 $V_L,G_L$ 为按宏观格距 $\epsilon/L$、从细面起点分片延拓的 $\ast U/(2\pi\epsilon^2),\ast F/(2\pi\epsilon^2)$。在任意有界域，两者分别强 $L^p$ 收敛至 $V,G$，$1\le p<3/2$。$G$ 紧支，$\operatorname{div}G=\rho$，$H=G-V$ 光滑且在包含全部电荷的固定球内为零。$H$ 在远处为 $-V$。可用 $G$ 作为[共同无散坐标](measure.md#coulomb-场和紧支化)的紧支化。并有
    $$
          \frac{\|F\|_2^2-\|U\|_2^2}{2 g_N^2 L^3}
                        \longrightarrow \frac{\|H\|_2^2}{2C}.
                                                                    \tag{2}
    $$
* 对任意固定的有界宏观域，划成物理边长 $M_L$ 的格盒及固定倍扩大，$1\le M_L\le C_0 L^{1/5}$。在遗漏体积趋零的一组盒以外，各扩大盒都无荷。对宏观坐标 $y$ 所在盒的扩大 $Q_L(y)$，下列各量依测度趋零，
    $$
      \sup_{Q_L(y)}|G_L-G(y)|,\qquad
      \epsilon^{-3}\sup_{Q_L(y)}|\nabla_{\rm lat}F|,               \tag{3}
    $$
    $U,V_L,V$ 同样成立。第一项中的 $G(y)$ 是在所选单点的代表值。局部常场比较由 (3) 即可，不要求极限有界或连续。
* 终点真空表只读闭面 $X_h$，令 $W_L$ 是 $\ast(g_h X_h)/(2\pi a_h^2)$ 的宏观分片常值表。按 $h$ 充分大后固定，在有余量的单盒内 $|X_h|\le C_1\ell_h^6$，若 $W_L\rightharpoonup W$，则[线性作用](../step/field.md#有界面系数)及[确定磁通读数](../failure/lower.md#真实流源)满足
    $$
       \frac{\widehat L_h}{L^3}\longrightarrow
                  \frac1C\int W\cdot H_c,\qquad
       L^{-3}(\lambda_N,F/g_N)\longrightarrow\int \psi\cdot G .     \tag{4}
    $$
    $H_c$ 是固定紧支光滑场，$H_c-H$ 为平方可积梯度，$\psi$ 是紧支光滑实磁窗。用于复制胞的周期线性作用时，第一式按各胞求和，允许每胞旋转反射后取同一弱极限判据。下文还给出不要求每胞有共同极限时使用的确定一致误差。

## 弦势和外截断

取格内统一基点，按同一轴次序给每个位置连向基点，路径重数按符号取到使总整数流 $\mathfrak s$ 的净流出为 $q$。总带重数格长至多 $C_2 L^3/\epsilon$。基点可取宏观原点的最近格点。所有路径及 $K_0$ 均含于某球内部。取宏观光滑切口 $\chi$ 在该球的两倍上为一，三倍外为零，按格位置采样。用[无限格弦势](../convex/pole.md#紧支的确定场) $A_C$，
$$
         D A_C+2\pi\ast^{-1}\mathfrak s=U,\qquad
         A=\chi A_C,\qquad F=D A+2\pi\ast^{-1}\mathfrak s .
$$
由[格 Green 核及差分](../gauge/chart.md#紧支弦的极限)，在切口变化带，
$$
  |A_C|\le C_3 L\epsilon,\qquad
         |\nabla A_C|\le C_3\epsilon^2,\qquad
           |\nabla^2 A_C|\le C_3\epsilon^3/L .
$$
只把逐段界对带重数的格长求和，故不依赖点数。于是
$$
        \|D^*F\|_\infty\le C_3\epsilon^3/L,\qquad
     |F(p)|\le C_3\epsilon^2+C_3\sum_i
                     \frac{|n_i|}{(1+d_{\rm lat}(p,p_i))^2} .
                                                                    \tag{5}
$$
切口带以外是原 Coulomb 面或零。切口带及其外部也有确定的极限。在宏观坐标上，将 $\mathfrak s$ 的带重数线元乘 $\epsilon/L^3$ 看作向量测度，其对连续窗收敛到将 $\rho$ 的质量沿同一坐标路送至原点的积分。因为每条归一路径对窗的线积分随端点连续，格舍入误差由总变差界支付。在紧离路径球的区域，$A_C/(2\pi L\epsilon)$ 及其相应宏观差商正是格核一阶及更高阶差分对这份测度的积分，故连各阶一致趋于光滑极限。对 $U$ 同样在离支撑处直接按 (1) 使用。因此 $G_L-V_L$ 在固定球内恒零，在球外局部一致趋于光滑的 $H$。在无穷远由中性有 $|V_L|\le C_4(1+|y|)^{-3}$，故 $G_L-V_L\to H$ 在全空间强 $L^2$。格上 $F-U$ 闭，与 $U$ 正交。换算体积元 $(\epsilon/L)^3$ 即得 (2)。


## 小盒的常场近似

令 $\Delta_0=\epsilon/L$。在宏观有界域中，$|V_L(y)|$ 由
$$
       C_5\sum_i\frac{|n_i|/L^2}
                    {(\Delta_0+|y-x_i/L|)^2}
$$
控制，有与[连续场 (3)](measure.md#coulomb-场和紧支化)相同的弱三半次上界。将每枚源的距离 $\eta$ 内乘平滑切口去掉，在 $L^1$ 上一致只损失 $C_6\eta$。其余由核差分渐近和 (1) 一致趋向连续截断，故先得 $L^1$ 收敛。用弱三半次界插值得所有所述 $p$。星号格位移仅使上述上界中的 $\Delta_0$ 多一个固定系数。分布散度可用紧支测试的格差分取极限，或者由 $V$ 计算，并用 $F-U$ 闭，给 $\operatorname{div}G=\rho$。

点数至多 $K L^2$。舍去任一点的 $C_7M_L$ 物理邻域所触及的盒，$C_7$ 取大以容纳扩大。总宏观体积至多 $C_8 M_L^3/L=o(1)$。其余盒内对 $U$ 用格核二阶差分，
$$
     \epsilon^{-3}\sup_{Q_L(y)}|\nabla_{\rm lat}U|
      \le \frac{C_9}L\sum_i (|n_i|/L^2)
                    |y-x_i/L|^{-3}\mathbf1_{\{|y-x_i/L|\ge cM_L/L\}} .
$$
在有界域积分不超过 $C_{10}\log(2L)/L$，乘 $M_L$ 后仍趋零。后一乘积控制 $V_L$ 在每只扩大盒内的振幅，结合 $L^1$ 收敛得 (3)。切口带的光滑误差按 (5) 同样成立。所有这些界对盒的平移一致。以后需要在一份固定宏观域上由 (3) 调用有界收敛时，可在任何候选子列中再取一条几乎处处子列。

## 作用中的光滑线性项

在对偶格上取 Coulomb 势 $\phi$，按方向使 $\ast U=D\phi$。在切口带有 $|\phi|\le C L\epsilon$，$|D\phi|\le C\epsilon^2$，由相同 Green 渐近，$\phi/(2\pi L\epsilon)$ 收敛至 $\varphi$，$\nabla\varphi=V$。置
$$
       S=\ast F-D(\chi\phi).
$$
它只支在切口带及一格余地，有 $|S|\le C\epsilon^2$、$|\nabla S|\le C\epsilon^3/L$，且 $S/(2\pi\epsilon^2)$ 一致趋于 $H_c=G-\nabla(\chi\varphi)$。故 $H_c-H$ 是 $\nabla[(1-\chi)\varphi]$，与全空间 $L^2$ 无散场正交。

在整环面上，令 $a=a_h$，$g=g_h$，$s=a/\epsilon$，$B_s=s^{-1/2}\mathcal Q_2^{(s)}$。按[周期线性项 (2)](../step/period.md#线性项和一步中心)，
$$
       \widehat L_h^{\rm per}=(F/g_N,\Pi_h X_h)
                         =(\ast^{-1}S/g_N,\Pi_h X_h).
$$
因为 $D(\chi\phi)$ 是紧支梯度，第二式在多胞求和时同样成立。$B_s\Pi_h X_h=X_h$，故将右端换成 $(B_s\ast^{-1}S/g_N,X_h)$ 的误差至多每胞 $C_h L^2$。事实上 $B_s^*B_s$ 保持常数，且只读 $O(a)$ 的物理邻域，故改变 $S$ 的上确界至多 $C'a\epsilon^2/L$，而 $\|\Pi_h X_h\|_\infty\le C_h s^{-3/2}$。乘每胞至多 $C'(L/\epsilon)^3$ 个格点即得。换成 $W_L$ 后，
$$
       L^{-3}(B_s\ast^{-1}S/g_N,X_h)
                  =C^{-1}\int H_c\cdot W_L+o_{N,L;h}(1)
$$
在任意所述面窗上一致。这里 $B_s$ 对常量乘 $s^{3/2}$，$W_L$ 的格胞体积为 $(a/L)^3$。这给出复制时可先在单胞上作的统一比较。对单盒版，按[真空延拓和线性项](../step/charge.md#同一球中的小表)在盒外有余量处截断实延拓，紧支线性项可换成实势的原式，误差 $O(g^J)$。延拓面恰当，故与整环面版本相同，所用 $S$ 在原盒内支撑，得到同一结果。

最后真实磁窗所用的 $\lambda_N$ 按[格边线积分](../failure/lower.md#真实流源)取值。以 $\psi$ 为宏观测试，细边线积分为 $\epsilon$ 乘相应分量的格平均，再乘 $g_N/(2\pi)$。用 $G_L\to G$ 的紧域 $L^1$ 收敛，即得 (4) 第二式。允许 $\psi$ 在共同紧支的 $C^2$ 相对紧族内变化，误差一致。
