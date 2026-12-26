# 细化末层时一致的二次修正

**研究推导，待复核。** 在[同一反项的固定高度重排](restriction.md)中，改用 $b=d5^{-i}$ 表示末层格距，$g=e\sqrt b$ 为该层电荷，$l=5^{N-i}$ 为从细格到该层的比例，$\epsilon=b/l$。$b$ 每次先固定，下面只要求**形式二次项的界**对 $b$ 一致。末层展开的起始 $\ell$ 和高次余项均可依赖 $b$。

令 $h_b$ 为[格距 $b$ 的 $(0,1)$ 帐篷窗](axis.md#有限个面上的下界)，取差分 $f_b=h_b-\tau_{be_0}h_b$。$Y=J/c_e$。则
$$
\boxed{\quad
\limsup_{\ell\to\infty}
\frac{|\mathbb E Y(f_b)^2-Q_{\rm P}(f_b,f_b)|}{e^2}
\le C b\log(2/b).
\quad}\tag{1}
$$
$Q_{\rm P}$ 为质量一 Proca 协方差。这里的常数不依赖 $i$ 或连续聚点。证明把幺正规范下径向 Jacobian 与纵向大协方差的贡献一起处理，未对二者分开取绝对值。

## 笛卡尔标签的局域界

在粗层，设实径向标签为 $r$、键标签为 $a$。取实笛卡尔标签 $X=(u,v,B)$，复标量数据及其伙伴、键数据为
$$
l^{-1}(b+g(u+i v)),\qquad l^{-1}(b+g(u-i v)),\qquad l^{-1}g B .
$$
把 [`GE` 和 `GW`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGFiv.lean#L27-L38) 的相同逐站函数读在这组数据的临界构形上，实部之和分别记作 $U^{\rm C},R^{\rm C}$，暂不包括径向对数项。$v=0$ 时为原幺正规范的光滑项。这里 $U^{\rm C}$ 含经典 Hessian。

有一个与 $b,l$ 无关的 $\alpha>0$，使 $b$ 充分小后，在 $\|X\|_\infty\le 2b/g$ 上，$k=1,\ldots,4$ 有
$$
\begin{aligned}
|\partial_{j_1}\cdots\partial_{j_k} U^{\rm C}|
 &\le C_k g^{k-2} e^{-\alpha\operatorname{diam}\{j_i\}},\\
|\partial_{j_1}\cdots\partial_{j_k} R^{\rm C}|
 &\le C_k g^k e^{-\alpha\operatorname{diam}\{j_i\}} .
\end{aligned}\tag{2}
$$
指数的距离以当层格步数计算。这里特别说明**前因子**的一致性。对经典逐站项用[`EngLoc`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperElpProof.lean#L867)，对其余项用[`Good.flow`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L56-L69) 的 `Loc` 界。二者在取 $b$ 前有固定的正域参数 $c_s,c_D$。取固定 $\theta>0$ 使 $b+4\theta$ 小于 $k_{\rm GG}.c_2$ 且 $k_{\rm GG}.C_m(b+4\theta)<\min(c_s,c_D)$，这里 $k_{\rm GG}$ 为已有的极小化常数表。用半径 $\theta/g$ 的复上确界球，在 $b$ 取到足够小时同时覆盖所述实域及与 $\theta/g$ 成比例的邻域。

[`famD` 与 `hol_D`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperShfProof.lean#L68-L135) 允许两份标量数据为不同的线性函数。把[`lab_NBd`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLocProof.lean#L1248-L1272)的两条标量界分别对 $u+i v,u-i v$ 作，代价至多两倍，数据界 $b+4\theta$ 足够。这同时给输入标签的全纯性、临界构形和读回数据的等式。对[`loc_fam` 的单开关证明](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGLfive.lean#L52-L111)同样只需在 `famD` 的这两槽分别用上述界。输出的逐站归零差仍分别至多
$2 C_e g^{-2}e^{-g_M(D-1)}$ 与 $2 C_W e^{-\gamma_A(D-1)}$，$D$ 为被改站的距离。这次全纯球的比例常数 $\theta$ 也先于 $b$ 选定。由[逐槽 Cauchy 的求和法](self.md#在选粗格距前保留衰减率)得 (2)。

[`Loc.gauge` 和 `Loc.conj`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L31-L42) 给两项在相应邻域内的规范不变性及 $(u,v,B)\mapsto(u,-v,-B)$ 对称。后者也可由 `Crit` 方程的共轭与[唯一性](restriction.md#无去除区的递推逐步相同)确认共轭构形的对应。把常值相位取 $\pi$，在总标量 $b/g+u=v=0$ 处，含奇数个标量方向的导数为零。再沿常值实标量从零积分到 $b/g$，由 (2) 的附加一个指标绝对可和，得在真空 $X=0$ 有
$$
|R^{\rm C}_{1,u}|\le C gb,\qquad
|(U^{\rm C}_3)_{ijk}|\le Cgb\, e^{-\alpha'\operatorname{diam}\{i,j,k\}}
\quad\text{若含奇数个标量槽}.
\tag{3}
$$
$\alpha'>0$ 可比 (2) 小。其它三次导数仍有 $Cg$ 的界。

## 只在形式积分中换规范

对[形式二次修正](self.md#形式计算与线性项的去除)用记账参数 $s$。原径向密度的相对因子为 $\prod_x(1+sg r_x/b)$，其余指数负号内为
$$
s^{-2}U^{\rm C}(s r,0,s a)+R^{\rm C}(s r,0,s a),
$$
略去常数。另附加独立实站点标准高斯变量 $F$。在原点附近引入站相位变量 $\lambda$，令
$$
b+sg(u+i v)=(b+sg r)e^{isg\lambda},
\qquad B=a-\nabla\lambda,\qquad F=\nabla^*B-bv .
$$
$\nabla$ 是粗格不除格距的梯度。$s=0$ 处按连续延拓，即 $u=r,\ v=b\lambda$。对固定 $r,a$，
$$
-\partial_\lambda F=\nabla^*\nabla+b^2+sgb\,\operatorname{diag}u .
$$
从 $(r,\lambda,a)$ 到 $(u,v,B)$ 的绝对 Jacobian 为 $\prod_x(b+sg r_x)$。因此径向因子恰好消去。由上述规范不变性，变换后指数负号内为
$$
s^{-2}U^{\rm C}(sX)+\tfrac12\|\nabla^* B-bv\|_2^2
+R^{\rm C}(sX)-\log\det\big(\nabla^*\nabla+b^2+sgb\,\operatorname{diag}u\big).
\tag{4}
$$
任意粗曲率读数 $Da=DB$ 保持不变。

这里是有限环面上的形式恒等式。可先在 $s=0$ 的可逆线性变换后逐次微分。对任意形式坐标场 $T_s=T_0+sT_1+s^2T_2$，$T_0$ 线性可逆，其余为多项式，含 Jacobian 的积分导数是全散度积分。具体地，对密度 $f_s$，换元引入的导数项为
$\operatorname{div}_x\{f_s(T_s x)\det(DT_s)\,(DT_s)^{-1}\partial_sT_s\}$，取固定定向。每个系数都是多项式乘正定高斯，积分为零。反解 $\lambda$ 的各阶系数也为多项式，因为在 $s=0$ 只需解固定正定矩阵。故至二阶系数严格相同，不要求坐标在大场上单值。测量的原始概率律仍由[双向比较](expansion.md#双向比较)处理。

记 (4) 的后两项合为 $\widetilde R$ 的形式系数，其一阶与二阶张量分别为 $\widetilde R_1,\widetilde R_2$。行列式的导数只读实标量 $u$。一次额外向量为 $-gb$ 乘 $(\nabla^*\nabla+b^2)^{-1}$ 的对角，二次项在任意无 $u$ 分量的方向上为零。

## 高斯协方差

记粗格无量纲动量 $p\in[-\pi,\pi]^3$，$\delta_j=e^{ip_j}-1$，$D_p=|\delta|^2+b^2$。以下常数对任意 $l=5^{N-i}$ 一致。先看原标签的[二阶精确公式](label.md#粗细三阶恒等式)。其站场、键场独立，设相应乘子为 $C_r,C_a$，则
$$
0\le C_r\le C/D_p,\qquad
C_a=A_p+b^{-2}\delta\delta^* S_p,\qquad
0\preceq A_p\preceq (C/D_p)I,\quad 0\le S_p\le C/D_p.
\tag{5}
$$
使用以起点为相位原点的键变换，故梯度符号为 $\delta$。说明归一。对标签恒等式中 $\sqrt b$ 倍的块均值，两侧作用在[物理标量 Green 线](label.md#物理高斯核)，粗乘子是 $b^{-2}$ 乘各细像的 $1/(m^2+|k_\epsilon|^2)$ 与相应块均值 Fourier 系数模平方之和。细像频率为 $(p+2\pi n)/b$，取落在细区者。各分母至少 $c(m^2+|p|^2/b^2)$，而块均值的模平方对所有像求和为一，由有限 Fourier 正交即得。键的线均值只多一个模不超过一的因子。矢量核中的两根纵向导数经均值后，用 $\mathcal B_N\nabla_\epsilon=b^{-1}\nabla\mathcal P$，即给 (5) 的纵向项。针变量在 $C_r$ 和 $S_p$ 各加 $l/(2K_{N-i})=O(1)$。$C_r$ 还是非负格核，行和为 $O(b^{-2})$，由标量格热核或正 Neumann 级数可见。

在 $s=0$，$F$ 独立于原标签，故
$$
u=r,\qquad
v=\frac{b}{D_p}(\delta^*a-F),\qquad
B=\left(I-\frac{\delta\delta^*}{D_p}\right)a+\frac{\delta F}{D_p}.
$$
令 $\mathcal C$ 为新高斯协方差。由 (5) 得
$$
\|\mathcal C(p)\|\le C/D_p,\qquad
\|\mathcal C_{vB}(p)\|\le C b\,|\delta|/D_p^2,\qquad
\mathcal C_{uB}=\mathcal C_{uv}=0 .
\tag{6}
$$
例如 $(I-\delta\delta^*/D_p)\delta=(b^2/D_p)\delta$ 消去纵向的大因子。先对固定 $b$ 取热力学极限，或在足够大、门槛可依赖 $b$ 的环面中，对频率取归一平均。$1/D_p$ 的平均为 $O(1)$，$b|\delta|/D_p^2$ 的平均为 $O(b\log(2/b))$。所以 $\mathcal C$ 的格核逐项有界，混合 $v,B$ 核另有 $Cb\log(2/b)$ 的上界。行列式一次导数中用到的格 Green 核对角也为 $O(1)$。

## 差分面的二次项

测量 $f_b$ 对应的键表记 $j$，它是一枚方环再作一次格差分。因此
$$
\delta^*\widehat j=0,\qquad
|\widehat j(p)|\le C|\delta|^2 .
$$
令 $V=\mathcal C j$。由 (6)，
$$
V_u=0,\qquad
\|\widehat V\|_\infty+\|V\|_2\le C,\qquad
\|V_v\|_2\le C b .
\tag{7}
$$
最后一式因为 $|\widehat V_v|\le C b|\delta|^3/D_p^2$，其平方的频率平均为 $O(b^2)$。

按[二阶修正公式](self.md#有限环面上的二阶式)在 (4) 的坐标中计算，$U_3,U_4$ 换成 $U^{\rm C}_3,U^{\rm C}_4$。高斯二次项以外有四份贡献。

1. $-\widetilde R_2(V,V)$ 至多 $C g^2$。行列式部分为零，余下用 (2) 与 (7)。$-U^{\rm C}_4(V,V,\mathcal C)/2$ 亦为 $O(g^2)$，因为内部核逐项有界，顶点的其它指标绝对可和。
2. 令 $t=\widetilde R_1+U^{\rm C}_3:\mathcal C/2$，收缩在后两槽。由共轭对称只有 $u$ 分量。格点上 $|t|\le C g b\log(2/b)$。确实，$u,u,u$、$u,v,v$、$u,B,B$ 用 (3)，$u,v,B$ 用 (6) 的混合格核界。行列式和其余一阶项已由 (3)–(6) 控制。于是 $\|\mathcal C t\|_\infty\le C g b^{-1}\log(2/b)$。在
   $U^{\rm C}_3(\mathcal C t,V,V)$ 中，两槽 $V$ 均为键或均为相位时，顶点有 $Cgb$ 的界；一相位一键时顶点只付 $Cg$，但 $\|V_v\|_2\le Cb$。结合指数核的行和得 $O(g^2\log(2/b))$。
3. 两个三阶顶点的迹项为 $O(g^2)$。确实 $U^{\rm C}_3$ 在共同平移下不变，在实真空附近这由[`Loc.trans`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L33-L42)及[`famD` 的读回性质](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperShfProof.lean#L68-L84)得到。也可由幺正规范下的[标签三阶式](label.md#粗细三阶恒等式)和局部极坐标变换得到。故 $U^{\rm C}_3(V,\cdot,\cdot)$ 的双频矩阵元在单位化 Fourier 基下至多
   $C g\,|\widehat V(p+q)|/\mathcal V$，$\mathcal V$ 为粗体积。这里用的是 (2) 对相对位置的绝对和，$\widehat V$ 用未除体积的 Fourier 和。由 (6) 和 (7)，迹至多
   $$
   C g^2 \|\widehat V\|_\infty^2
   \left(\mathcal V^{-1}\sum_p D_p^{-1}\right)^2
   \le C' g^2 .
   $$

形式原矩与形式截断二点相同，因为曲率在共轭下奇。以上四项合计 $O(g^2\log(2/b))$，估计对所有平移一致。由 (4) 的形式等价性与[末层二阶展开](self.md)，得到真实协方差与参考高斯项之差至多
$C g^2\log(2/b)+O_b(g^3(1+|\log g|)^K)$。先在各 $b$ 下取两次物理极限，参考高斯项给 $Q_{\rm P}$，再用 $g^2=e^2 b$，得 (1)。这里仅取每个 $i$ 固定时的上极限，不将 $b$ 与 $e$ 作未经控制的同步选择。
