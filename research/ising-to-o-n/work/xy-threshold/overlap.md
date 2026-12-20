# 从沿闭迹的能量响应到零场配分函数的重叠

考虑三维最近邻单位圆铁磁，自由立方盒穷竭，沿用[正场闭迹](closed.md)与[温区判据](criterion.md)的记号。这里把候选中间带要求的响应放大转成任意整数阶的重叠条件。比较中可在实际增压损耗达到一时停止，因此最后只需零场配分函数。重叠本身可能很大，本文没有证明排除中间带所需的上界。

## 非负幂级数的比较

先在有限图上取 $k>0$，以 $u\in[0,1]^V$ 表示半径向量，边权与场强分别改为 $u_x u_y J_{xy}$ 和 $u_x k$。对一条键 $e$ 记
$$
 d_e(u)=\langle C_e\rangle_{u,k}-\langle C_e\rangle_{u,0},\qquad
 v(u)=\frac{Z(u;k)Z(u;0)}{Z(\mathbf1;k)Z(\mathbf1;0)},
 \qquad C_{xy}=s_x\cdot s_y .
$$
给定非负有限测度 $\mu$ 和整数 $p\ge2$，写 $U=\prod_{a=1}^p u^a$ 为逐点乘积。则
$$
 \boxed{\quad
 \left(\int d_e(u)\,d\mu(u)\right)^p
 \le d_e(\mathbf1)^{p-1}
 \int d_e(U)\frac{v(U)}{\prod_a v(u^a)}\,d\mu^{\otimes p}.
 \quad}                                                              \tag{1}
$$
这是对实际带分母读数的比较。由[混合双角展开](field.md#两个不同场的-gram-矩阵)，$v(u)d_e(u)=\sum_m W_m u^m$，其中 $W_m\ge0$，多重指数 $m$ 记录各点上的总次数。这里把场边也按幂展开，或用 $I_q(k u_x)$ 的非负幂级数。每个系数来自两个角的同一差的平方。令 $L_m=\int u^m/v(u)\,d\mu$，对 $\sum_m W_m L_m$ 使用 Hölder，右侧为 $(\sum W_m)^{p-1}\sum W_m L_m^p$，展开即得 (1)。

令
$$
 \begin{aligned}
 D_k(u)&=\log\frac{Z(\mathbf1;k)}{Z(\mathbf1;0)}
             -\log\frac{Z(u;k)}{Z(u;0)},\\
 S_p^0(u^1,\ldots,u^p)&=
 \left[\frac{Z(U;0)Z(\mathbf1;0)^{p-1}}{\prod_a Z(u^a;0)}\right]^2.
 \end{aligned}
$$
Ginibre 给出 $D_k\ge0$。若 $\mu$ 支在 $D_k(u)\le1$ 上，则
$$
 \frac{v(U)}{\prod_a v(u^a)}
 =S_p^0\exp\left(\sum_a D_k(u^a)-D_k(U)\right)\le e^p S_p^0 .          \tag{2}
$$
因而所付的乘子可以完全在零场计算。

## 重叠的空间范围

$S_p^0\ge1$，且各半径下降时它不减。在三维格点的有限自由盒中，若 $\beta$ 落在固定正紧区间，$G$ 表示相同逆温度的无限自由态零场点积，则
$$
 \begin{aligned}
 c\sum_{a<b}\sum_x(1-u^a_x)(1-u^b_x)&\le\log S_p^0(u^1,\ldots,u^p)\\
 &\le C\sum_{a<b}\sum_{x,y}(1-u^a_x)(1-u^b_y)G(x-y)^2 .                \tag{3}
 \end{aligned}
$$
下界要求每点至少有一条盒内邻边，常数可依赖 $p$，上界常数可与 $p$ 无关。

写 $f(u)=\log Z(u;0)$。对 $p=2$，$\tfrac12\log S_2^0$ 等于 $f(A(s)B(t))$ 的混合偏导在单位方形上的积分，其中 $A(s)=\mathbf1-s(\mathbf1-u^1)$，$B(t)=\mathbf1-t(\mathbf1-u^2)$。偏导为
$$
 \sum_{x,y}(1-u^1_x)(1-u^2_y)
  [B_x A_y\,\partial_{xy}f(AB)+\mathbf1_{x=y}\partial_x f(AB)].
$$
$\partial_x f$ 是各邻边点积的非负加权和。$\partial_{xy} f$ 是两组邻边点积协方差的非负加权和，再加相邻时的一项边点积，均非负。每个协方差至多为两条跨边二点的乘积之和，直接将两个余弦拆成四个 Fourier 矩并用[同号配对](../switch/identity.md)。这些二点由增边和[单步下界](../infrared/scale.md)分别至多为 $C G(x-y)$。同点和相邻点的附加项也满足所需上界。下界只在 $s,t\le1/2$ 用最后的对角项，所有半径至少 $1/4$，单边模型给出一致正下界。将 $p$ 个向量逐次相乘，用 $1-\prod_{a<b}u_x^a\le\sum_{a<b}(1-u_x^a)$ 和反向的平均下界即可。单调性从 $\partial_x f\ge0$ 及 $\partial_{xy} f\ge0$ 直接得出，也可在半径的对数变量上微分。

## 在增压损耗达到一时停止

取 $k=2h$，$M=M_\beta(h)$，$g(h)=\langle C_{0,e_1}\rangle_{\beta,h}$，$\delta=g(2h)-g(0)$。在有限盒取根闭迹测度 $\nu=\nu^\Lambda_{0,h}$，余半径为 $r$，$\ell_x=1-r_x^2$。取
$$
 \begin{aligned}
 I_{p,x}^\Lambda(h)&=
 \left[\int S_p^0(r^1,\ldots,r^p)\prod_{a=1}^p\ell_x^a
                  \,d\nu^{\otimes p}\right]^{1/p},\\
 O_{p,\beta}(h)&=\frac1{B(h)}
         \liminf_{\Lambda\uparrow\mathbb Z^3}\sum_{x\in\Lambda} I_{p,x}^\Lambda(h),
 \qquad B(h)=\sum_x T_h(x)^2 .
 \end{aligned}
$$
$p$ 份闭迹独立，每份都在同一根出发并带有在同一点 $x$ 的局部时间权。$O_p$ 可以取正无穷。由[横向平方公式](closed.md)，若把 $S_p^0$ 换成一则 $O_p\le2$。

对[温区判据](criterion.md)中的半损耗 $\mathcal L_\beta(h)$，有
$$
 \boxed{\qquad
 \mathcal L_\beta(h)
 \le C h M B(h)+ C\, M^{2/p}\delta^{1-1/p} B(h) O_{p,\beta}(h).
 \qquad}                                                            \tag{4}
$$
确实，从 $h$ 到 $2h$ 的损耗至多是从零场到 $2h$ 的 $D_k(r)$，而 $\tfrac12(1-e^{-2D_k(r)})\le D_k(r)\wedge1$。沿 $u(t)=\mathbf1-t(\mathbf1-r)$，积分到 $D_k(u(t))$ 首次达到一，未达到就取整个单位区间。各半径的偏导取增压的正导数，按[局部公式](criterion.md#有限图损耗与两个局部尺度)，场项至多 $2h M_\beta(2h)\le4hM$，其和由 $\int\ell_x d\nu\le2T_h^\Lambda(0,x)^2$ 控制。

对有向邻边 $e=(x,y)$，将 $\mathbf1_{\{D_k(u(t))\le1\}}\ell_x\,dt\,d\nu$ 按 $u(t)$ 推前为 $\mu$。它包含了所需积分的权，因为 $(1-r_x)u_y(t)\le\ell_x$。在 (1) 中 $d_e(U)\le M_\beta(2h)^2\le4M^2$，此处只用[正场响应](../lee/response.md#正场与分离源)及 Ginibre。结合 (2) 及 $S_p^0$ 的单调性，得到
$$
 \int d_e(u)\,d\mu(u)
 \le e\, d_e(\mathbf1)^{1-1/p}(4M^2)^{1/p} I_{p,x}^\Lambda(h).
$$
取极限时先只保留固定有限集内的 $x$，各 $d_e(\mathbf1)$ 收敛至 $\delta$。外部用 $d_e(u)\le4M^2$，乘 $\int \ell_x d\nu$ 后由[有限盒横向核的一致小尾](criterion.md#有限图损耗与两个局部尺度)消去。沿实现 $O_p$ 下极限的子列取值，即得 (4)。

## 中间温带的必要条件

设 $[a,b]\subset(\beta_\chi,\beta_m)$。取 $h_n=2^{-n}$，$k_n=\lfloor n/6\rfloor$，$d_k=2^{-2k}X_{2^k}(b)$。记
$$
 \chi=M/h,\qquad q=1+\frac{g(2h)-g(0)}{hM},\qquad \alpha_p=\tfrac12-\tfrac1p .
$$
在 $[a,b]$ 内几乎处处，对每个固定 $p\ge2$ 和 $K>0$，
$$
 \boxed{\quad
 \liminf_{N\to\infty}\frac1N
 \#\left\{1\le n\le N: O_{p,\beta}(h_n)>
 K\sqrt{n/d_{k_n}}\,(\chi/q)^{\alpha_p}
 \right\}\ge\frac15 .
 \quad}                                                               \tag{5}
$$
式中 $\chi,q$ 均取 $h_n$。特别对 $p>2$，在这些指标上必须超过 $\chi^{\alpha_p-\epsilon}$，其中 $\epsilon>0$ 任意。这里没有要求 $q$ 一致有界。

证明时，对各 $h_n$ 把[压强温度积分](../lee/pressure.md#压强预算)用于从零至 $2h_n$ 的增压，由 $M(h)\le M(2h)\le2M(h)$ 仍有 $\int_a^b q\,d\beta\le C(n+1)$。故几乎处处 $q=O_\beta(n^3)$，且按[横向平方和及温度求和](criterion.md#横向平方和)的同一论证，
$$
 \sum_n\frac{B(h_n)}{\sqrt\chi}\frac{\sqrt q}{\sqrt{n d_{k_n}}}<\infty .
$$
由 (4) 得
$$
 \lambda_n=\log\frac{M(2h_n)}{M(h_n)}
 \le\frac{\mathcal L_\beta(h_n)}{M^2}
 \le C\frac{B(h_n)}{\sqrt\chi}\sqrt q
    \left[\frac1{\sqrt{\chi q}}+(q/\chi)^{\alpha_p}O_{p,\beta}(h_n)\right].
$$
在 (5) 未达门槛的指标上 $\lambda_n/n$ 可和。由[五次方上界](field.md)，$\sum_{n\le N}\lambda_n\ge (N/5)\log2-O_\beta(1)$，而 $0\le\lambda_n\le\log2$。由此即得 (5)，先取可数个整数 $K$ 可同时处理所有 $K$。最后用 $\chi\gtrsim2^{2n/3}$ 即得所称幂次结论。

(5) 也允许先在每份积分中剔除一部分轨道。若这些剔除集合的 $\nu$ 质量取盒上极限后为 $o(M^2)$，则因原始半损耗至多 $1/2$，只给 $\lambda_n$ 增添 $o(1)$，在前 $N$ 项的和里不影响密度。也可以只在 $I_{p,x}$ 的各份中按 $x$ 剔除，要求被剔除的 $\ell_x$ 积分对 $x$ 求和再取盒上极限为 $o(1)$，这次用 $d_e\le4M^2$。剔除规则须可测。按 (3)，两份都反复访问的点已足以给出正指数代价。即使一次访问总和较小，直接对这样的指数矩求平均也可能失效。
