# 正场二阶矩体积与零场二点的严格幂次

三维最近邻铁磁 XY 模型取 $\beta=\beta_\chi$，全格自由态记
$$
 G(x)=\langle s_0\cdot s_x\rangle_0,\qquad
 X_R=\sum_{|x|_\infty\le R}G(x),\qquad h_R=(R^3X_R)^{-1/2}.
$$
下标零代表零场。对全格齐次纵场 $h>0$ 记
$$
 K_h(x)=\langle\sin\theta_0\sin\theta_x\rangle_h,\qquad
 \chi(h)=M(h)/h=\sum_x K_h(x),\qquad
 \xi^2(h)=\frac1{2\chi(h)}\sum_x x_1^2K_h(x),\qquad Q(h)=hM(h)\xi(h)^3 ,
$$
其中 $M$ 是纵向磁化。每个场值先取自由盒穷竭。

## 结论

若规范方差下没有非零无质量高斯自由场子列极限，则有 $0<\eta<1/2$ 及 $C<\infty$，使
$$
 \boxed{\quad
 \frac{X_R}{X_r}\le C (R/r)^{2-\eta}\quad(1\le r\le R),\qquad
 G(x)\le C(1+|x|_\infty)^{-1-\eta}.
 \quad}                                                               \tag{1}
$$
特别地，$Q(h)$ 在零附近有界蕴含 (1)，因为[正场二阶矩判据](../lee/volume.md)排除了所有协方差不纯为接触项的高斯极限。这里不假定临界指数存在。(1) 比 $X_R=o(R^2)$ 多给了两个任意尺度之间的幂次增益。

还能对单个场值作检验。记 $\mathcal T_R$ 为自由侧壁、截面 $[-4R,4R]^2$、长度 $2R+2$ 的双固定端柱相对角曲率。定义
$$
 B_R^*=\min\left\{\frac{\chi(h_R)}{X_R},\,\frac{\xi(h_R)}R,\,
                  Q(h_R),\,\mathcal T_R\right\}.
$$
任给 $D<\infty$，存在整数 $j_0\ge1$ 和 $\delta>0$，使得对全部整数 $m\ge n\ge j_0$ 有
$$
 \boxed{\quad
 \frac{X_{2^m}}{X_{2^n}}\le C 2^{2(m-n)}
 \exp\!\left[-\delta\,\#\{j:n\le j<m,\ B_{2^j}^*\le D\}\right].
 \quad}                                                               \tag{2}
$$
$C$ 只依赖模型，其余常数可另依赖 $D$。因而只要满足上界的尺度在从头数起的二进区间有正的下密度，就已有 $X_R\le C R^{2-\eta}$。若对每个 $\eta>0$ 都有 $\sup_R X_R/R^{2-\eta}=\infty$，则对每个固定 $D$，四个量同时大于 $D$ 的尺度在某列越来越长的初始二进区间中所占比例趋于一。

## 轴向谱的单步降幅

按[临界频率比较](../infrared/scale.md)与[窄锥夹逼](../os/vector/infrared.md)，取可和高温侧轴向谱沿一个逆温度子列的局部一致极限 $F$，频率避开原点。将这个选择固定。三维点积谱的密度记作 $\widehat G$。有
$$
 \begin{gathered}
 F(1/R)\asymp X_R\ge cR,\qquad F(t)\ \text{不增},\quad t^2 F(t)\ \text{不减},\\
 \widehat G(p)\le F(|p|_\infty),\qquad
 \widehat G(p)\ge F(|p|_1)-C\quad (|p|_1\le\pi/2).
 \end{gathered}                                                        \tag{3}
$$
谱不等式按几乎处处理解。临界性用于高温侧可和近似及 $X_R\ge cR$，在一般有序相不能用 (3)。

对实数 $R\ge1$ 置 $x_R=2(1-\cos(1/R))$，$H(R)=x_R F(1/R)$。则 $H$ 不增，且对每个固定 $u>0$ 和 $R,uR\ge1$ 有
$$
 \boxed{\qquad |H(uR)-H(R)|\le C_u[H(R)-H(2R)] .\qquad}             \tag{4}
$$
为证，先在可和高温侧用[轴向反射正性表示](../infrared/scale.md)。此时 $H(R)$ 是下列函数对同一个非负测度的积分，$a\in[0,1)$，
$$
 \phi_a(x_R)=\frac{(1-a^2)x_R}{(1-a)^2+a x_R}.
$$
对任意 $x,y>0$，差恰为
$$
 \phi_a(x)-\phi_a(y)=
 \frac{(1-a^2)(1-a)^2(x-y)}{[(1-a)^2+a x][(1-a)^2+a y]} .
$$
用 $x_R\asymp R^{-2}$，$x_R-x_{2R}\asymp x_R$，$x_{uR}\asymp_u x_R$，就有
$|\phi_a(x_{uR})-\phi_a(x_R)|\le C_u[\phi_a(x_R)-\phi_a(x_{2R})]$。
先积分，再沿上述固定高温子列取极限，即证 (4)。该比较把单步相对降幅趋零传给每一个固定倍率。

## 一步几乎不降就见到高斯自由场

考虑任一整数列 $R\to\infty$ 满足 $H(2R)/H(R)\to1$。由 (4)，对于每个固定 $b>0$，
$$
 \frac{F(b/R)}{F(1/R)}=\frac{x_R}{x_{R/b}}\frac{H(R/b)}{H(R)}\longrightarrow b^{-2}.
$$
这里允许 $H(R)\to0$。

将自旋场按 $\Psi_R(f)=(R^3 F(1/R))^{-1/2}\sum_x f(x/R)s_x$ 放大。由 (3)，它是[端点规范场](../os/vector/endpoint.md)乘介于两个正常数之间的数。抽取收敛子列时让此数也收敛。端点研究稿给出紧性、各阶矩收敛、空间旋转不变性及互异点矩密度的实解析性。在 $[-\pi R,\pi R]^3$ 内令
$$
 L_R(q)=\widehat G(q/R)/F(1/R),
$$
外面置零。由 (3) 与频率单调性，$L_R(q)\le\max\{1,|q|_\infty^{-2}\}$。右边局部可积，每个局部测度弱极限的密度 $L$ 都满足
$$
 |q|_1^{-2}\le L(q)\le |q|_\infty^{-2}.
$$
这里用 $F(1/R)\to\infty$ 消去 (3) 中的加法误差。该密度恰为极限场的点积谱密度。确实，代入协方差的格点 Fourier 公式，测试函数变成 $R^{-3}\sum_x f(x/R)e^{\mathrm i q\cdot x/R}$。在上述频率盒内沿最大坐标离散分部求和给一致任意幂衰减，紧集上一致收敛到连续 Fourier 变换，故大频率尾部及原点邻域均可统一截断。

旋转不变性使 $L$ 径向。对几乎所有半径，沿该球面上容许的方向趋近坐标轴即得 $L(q)=|q|^{-2}$。所以极限的单分量协方差为 $1/(8\pi |x-y|)$，无接触项。按[调和性与可去奇点证明](../os/vector/infrared.md)，此极限为高斯自由场。该证明只用极限协方差的这一形式、反射正性、互异点实解析性及单轴 Wick 和跨组比较，均保留于本次有界倍数的规范归一化。具体地，反射内积中正时支撑测试的 Laplace 算子给零范数，故各阶矩在分离区对第一点调和，实解析延拓到全部互异点区域。与 Wick 和作差后，按阶数归纳及跨组比较，每个碰撞点附近有界，因而是可去奇点，在无穷远处衰减即迫使差恒零。向量高斯性再由[两轴论证](../os/gaussian.md)给出。

因此若没有非零无质量高斯自由场子列，则存在固定 $0<\alpha<1$，使所有充分大的整数 $R$ 都满足 $H(2R)\le(1-\alpha)H(R)$。在二进半径上迭代，利用 $H(R)\asymp X_R/R^2$ 得二进半径间的 (1) 首式。两端向外取整到二进半径给出全部半径的结论，$\eta$ 可减小到 $1/2$ 以下。第二式用[格点压缩](../infrared/scale.md) $G(x)\le C X_r/r^3$，$r=|x|_\infty\ge1$。

## 只在被标记的半径上迭代

沿任一满足 $H(2R)/H(R)\to1$ 的列抽得上述收敛子列。对每个固定正整数 $A$ 有
$$
 X_{AR}/X_R\longrightarrow A^2 .
$$
事实上 $F(1/R)^{-1}\sum_x G(x)\delta_{x/R}$ 收敛到密度 $1/(4\pi |x|)$，对单个 Schwartz 测试用上面同一谱公式即得。盒的边界零质量，故比值趋于两盒的极限质量比。

取固定光滑紧支撑测试 $f$，$0\le f\le1$，在单位立方体等于一。写 $d_{AR}$ 为 $\sum_x f(x/(AR))s_x^1$ 的负四阶累积量除三倍方差平方。因 $f(\cdot/A)$ 是固定测试，$d_{AR}\to0$。固定 $t>0$ 及场 $h=t h_R$，在**较大半径** $AR$ 用[正场二阶矩判据 (1)](../lee/volume.md)，
$$
 \frac{\chi(h)}{X_R}\ \ge\
 \frac{X_{AR}/X_R}{2[1+C_f (h/h_{AR})^2\sqrt{d_{AR}}]} .
$$
因 $h/h_{AR}\to t A^{5/2}$，先取 $R$ 的下极限得至少 $A^2/2$，再令 $A\to\infty$。故 $\chi(h)/X_R\to\infty$。若 $\xi(h)/R$ 有界于某子列，则由二阶矩定义及 $K_h(x)\le G(x)/2$，
$$
 \chi(h)\le X_{\lceil 4\xi(h)\rceil}\le X_{AR}
$$
对某个固定 $A$ 成立，矛盾。第一步因 $\sum_x|x|^2K_h(x)=6\chi(h)\xi(h)^2$ 使盒内至少保留一半行和。因此 $\xi(h)/R\to\infty$，且 $Q(h)=t^2(\chi(h)/X_R)(\xi(h)/R)^3\to\infty$。最后，[有限半径状态方程 (3)](../lee/equation.md) 给 $\chi(h_R)/X_R\le C(1+\sqrt{\mathcal T_R})$，故 $\mathcal T_R\to\infty$。

于是存在 $\delta>0$，使所有充分大的整数 $R$ 满足
$$
 B_R^*\le D\quad\Longrightarrow\quad H(2R)\le e^{-\delta} H(R).
$$
否则只在 $B_R^*\le D$ 的半径中就能选出 $H(2R)/H(R)\to1$ 的列，产生矛盾。对 $R=2^j$ 逐步应用，未被计数的步只用 $H$ 的单调性，即得 (2)。最后，若没有任何正的幂次增益，则可选 $m\to\infty$ 使 $\log(2^{2m}/X_{2^m})=o(m)$，这是由 $X_R\le C R^2$ 和向上取二进半径得到的。固定 $n=j_0$ 代入 (2)，被计数的尺度个数只能为 $o(m)$。

本页没有证明 $Q$ 在零附近有界，亦没有无条件排除 $H(2R)/H(R)\to1$ 的列。对于有界 $Q$ 的推论，二阶矩定义及 $K_h(x)\le G(x)/2$ 还给出
$$
 \chi(h)\le X_{\lceil4\xi(h)\rceil}\le C\xi(h)^{2-\eta}
 \quad(h\text{ 充分小}).
$$
第一步已证，第二步用 (1) 及 $\chi(h)\to\infty$ 保证 $\xi(h)\to\infty$。这允许在正场传回自由侧壁柱时保留严格的幂次。
