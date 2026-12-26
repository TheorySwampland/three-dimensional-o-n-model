# 沿光面能量统计量切开一份态

**形式恒等式，研究推导待复核。** 用[光向复制](pair.md)的 W 和记号，也可同时在任意有限份张量和上作。写 $H(\xi,\eta)$ 为 $H$ 的形式，内积第二槽线性。令
$$
       h(y)=(1,y,y^2,f_1(y),\ldots,f_m(y)),\qquad
       z=\int h\,d\mu,\qquad F=F(z)
$$
其中 $f_i$ 为实光滑紧支函数，右边最后的 $F$ 为实光滑紧支的多元函数。总读数 $z$ 中的 $y$ 项为 $pY$，区别于横向动量。

## 两种一次项都不产生切开误差

限在 $p$ 的任意有界谱段。设 $\xi\in\operatorname{Dom}H^{1/2}\cap\operatorname{Dom}D$，$Q$ 谱支撑有界。设 $L$ 由
$$
       H[e^{-isQ}\xi]=H[\xi]+s L[\xi]+s^2 Q[\xi]
$$
定义，$a[\xi]=\langle\xi,D\xi\rangle-L[\xi]$，两者均按 Hermitian 形式极化。则 $F\xi$ 在同一域，且
$$
 \boxed{\begin{aligned}
     H[F\xi]&=\Re H(\xi,F^2\xi)
         +\tfrac14\left\langle\xi,\int
                   \big(\nabla F(z)\cdot h'(y)\big)^2\,d\mu(y)\,\xi\right\rangle,\\
     a[F\xi]&=\Re a(\xi,F^2\xi),\\
     \|(DF-FD)\xi\|&\le
             \left\|\left(\nabla F(z)\cdot\int y h'(y)\,d\mu(y)\right)\xi\right\| .
 \end{aligned}}                                                       \tag{1}
$$
这里 $D$ 及 $G_t=e^{itD}$ 仍是保持光向动量的伸缩。对张量和，第二行也对每份单独的 $a_i=D_i-L_i$ 成立，$F$ 仍用全部读数。对任意支在本页谱段的 $\xi$，
$$
       \int\big(\nabla F(z)\cdot h'(y)\big)^2 d\mu(y)
                \ \le\ C_h(p+Q)|\nabla F(z)|^2
$$
在共同谱上逐点成立，第三行右端的乘子模至多 $C_h(p+Q)|\nabla F(z)|$。

## 形式计算

写 $U_\lambda=e^{i\lambda\cdot z}$。按[能量的精确二次项](../action/speed.md#结论)，$H[U_\lambda\xi]$ 是 $\lambda$ 的二次多项式，二次项为 $\langle\xi,\Gamma(\lambda,\lambda)\xi\rangle$，
$$
         \Gamma(\lambda,\rho)=
              \tfrac14\int(\lambda\cdot h'(y))(\rho\cdot h'(y))\,d\mu(y).
$$
对含 $y,y^2$ 的组合可按[抛物线的截断](../action/speed.md#抛物线)以 $h(y)\chi(y/l)$ 逼近，$\chi$ 光滑紧支、在原点附近为一。所有导数模在 $C_h(1+|y|)$ 内，$Q$ 有界段上同一相位的近似在 $H$ 形式图范数收敛，故完整组合成立。张量和上各份积分相加。

对固定 $\lambda,\rho$，令
$$
       J(b)= H(U_b\xi,U_{b+\rho-\lambda}\xi).
$$
两槽同时改变 $b$，由极化，$J(b)$ 为二次多项式，二次项 $\langle\xi,\Gamma(b,b)U_{\rho-\lambda}\xi\rangle$。于是
$$
    \tfrac12\{J(\lambda)+J(-\rho)-J(0)-J(\lambda-\rho)\}
             =\langle\xi,\Gamma(\lambda,\rho)U_{\rho-\lambda}\xi\rangle .
$$
以 $F(z)=\int e^{i\lambda\cdot z}\widetilde F(\lambda)\,d\lambda$ 的两份系数 $\overline{\widetilde F(\lambda)}\widetilde F(\rho)$ 积分。$J(\lambda),J(-\rho)$ 两项各给 $H[F\xi]$，因 $F$ 实，代换 $(\lambda,\rho)\mapsto(-\rho,-\lambda)$ 不变。余下两项给 $\Re H(\xi,F^2\xi)$。右侧为 (1) 的导数项。二次式及非负性给 $\sqrt{H[U_\lambda\xi]}\le\sqrt{H[\xi]}+\|\Gamma(\lambda,\lambda)^{1/2}\xi\|$，故全部积分在图范数有意义。这里相位关于 $\lambda$ 在图范数连续，可先在原范数用强连续，再用上述二次多项式给范数收敛，结合图闭性。

以 $e^{-isQ}\xi$ 代入，导数项不随 $s$ 改变。比较一次系数，得 $L[F\xi]=\Re L(\xi,F^2\xi)$。另一方面，
$$
           G_{-t}F(z)G_t=F\left(\int h(e^t y)\,d\mu(y)\right).
$$
在给定有界段上可对右侧强微分，导数为对应实乘子，得到第三行及 $\langle F\xi,DF\xi\rangle=\Re\langle\xi,D F^2\xi\rangle$。这就给出第二行。只变动其中一份的相位或伸缩时，导数及二次项只用这一份 $\mu_i$，证明不变。

## 传到张量时所需的域

[局部检验](window.md#局部检验)在总统计中加入 $pY$ 仍然成立。因在 $p\le b$ 的段内 $4pH=-\partial_Y^2+\mathsf M^2$，对 $pY$ 的余弦传递速度至多 $\sqrt b/2$。也可先对 $y$ 用有界 Lipschitz 截断，按[热传播 (2)](window.md#热传播)及谱律逼近取得该式。$G_t$ 按 $e^t$ 伸缩此坐标，余下的平滑照用。

测试向量还可只要求在 $H$ 的形式域和 $D$ 的算子域中，此时用 $a[\xi]$ 代替[检验 (1)](window.md#局部检验)中的 $a(\xi)$。在 $H$ 的算子域和 $Q$ 有界段上二者相同。在较小盒内先用 $F_\epsilon(\sqrt H)$ 及 $G_t$ 的平滑，仍然支在内盒，$a$ 在 $H$ 形式图范数和 $D$ 图范数共同收敛时连续，因为 $|L[\eta]|\le2\sqrt{H[\eta]Q[\eta]}$ 且 $Q$ 支撑有共同上界。对固定有限份，在支撑有限传播中还可直接对每份分别平滑，或用总光向复制的交织。
