# 荷二二点与普通单端访问的双边比较

**研究稿，待复核。** 固定三维最近邻零场铁磁 XY，取磁化率阈值 $\beta_\chi$ 的自由态。令 $|x|=|x|_\infty$，$Q_R=\{x:|x|\le R\}$，$z_x=e^{\mathrm i\theta_x}$，记
$$
 \begin{gathered}
 C(U)=\langle z^U\rangle,\quad G(x)=C(x-0),\quad K(x)=C(2x-2\cdot 0),\quad
 H_{uv}(y)=C(2y-u-v),\\
 g(r)=G(re_1),\quad k(r)=K(re_1),\quad X_R=\sum_{Q_R}G,\qquad
 \mathcal B_R=\sum_{Q_R}G^2,\quad \mathcal K_R=\sum_{Q_R}K .
 \end{gathered}
$$
点名在荷表中代表该处的一枚单位荷。取[普通单端链](ordinarybubble.md)，在单份有向物理流中均匀配对，先对固定两端取自由盒穷竭，随后将从零出发的链的另一端 $v$ 送至无穷。按不同点计数，访问概率为
$$
             P(x)=\lim_{|v|\to\infty} H_{0v}(x)/G(v),\qquad
             \mathcal P_R=\sum_{Q_R}P(x)^2 .
$$
这里没有加第二份真空。$\mathcal P_R$ 是两条独立普通单端链在 $Q_R$ 内的平均交点数。

## 结论

对所有整数 $R\ge1$ 有
$$
                \boxed{\quad \mathcal P_R\asymp\mathcal K_R .\quad}     \tag{1}
$$
更强的局部结论如下。固定 $0<\eta<1/2$ 和 $C_0\ge1$，写
$$
 v_j=2^{3j/2}\sqrt{k(2^j)},\qquad
 V_i=\max_{0\le j\le i} 2^{-\eta(i-j)}v_j .
$$
令 $D$ 为任一固定有非空内部的闭长方体，包含于
$\{x\in\mathbb R^3:0<|x|_1<1\}$。若 $R=2^i$ 满足
$V_i\le C_0 v_i$，则
$$
 \boxed{\quad
   \sum_{x\in RD\cap\mathbb Z^3}P(x)\ge c_D R^3\sqrt{k(R)},\qquad
   \sup_{x\in RD\cap\mathbb Z^3}P(x)\le C_D\sqrt{k(R)} .
 \quad}                                                               \tag{2}
$$
常数与起始半径仅依赖 $D,\eta,C_0$ 和模型，(2) 用于超过此起始值的所有上述半径。还有点态结论，对每个固定 $0<c<1$，
$$
       \boxed{\qquad\inf_{|x|_1\le cR}P(x)\gtrsim_c\sqrt{k(R)} .\qquad} \tag{2a}
$$
因此在 (2) 的整个长方体内有 $P(x)\asymp_D\sqrt{k(R)}$。没有对普通二点另加纪录条件，也不用 Wick 分解。结合[两个泡图的乘积 (1)](kernelgain.md)，得到
$$
                   \mathcal B_R\mathcal P_R\gtrsim\log^2(2+R).
                                                                         \tag{3}
$$

## 送走普通端后的三次矩

在有限自由盒，按[单链有序访问 (3)](orderhit.md)取两端 $0,v$ 各带一枚第一色外腿的球面配对测度 $\mu_{0v}$，除以真空配分。$L_x$ 为从零到 $v$ 的开链在 $x$ 使用的接合数，$d_x$ 为该点总接合数，置
$$
       p_x=L_x/(2+2d_x),\qquad T_E=\sum_{x\in E}p_x,qquad
       d\nu= d\mu_{0v}/G^{\rm box}_{0v}.
$$
$\nu$ 的质量为 $1/2$。小写 $p_x$ 是这套球面配对下的标记份额。它与普通链的访问概率只在积分后作如下联系，
$$
          \lim_{|v|\to\infty}\lim_{\rm box}\int p_x\,d\nu=P(x)/8 .
                                                                         \tag{4}
$$
固定满足 (2) 条件的 $R$。以下所有迭代上极限 $\limsup_*$ 先穷竭自由盒，再沿 $v=2^n e_1$，$2^{3n/2}g(2^n)$ 为历史纪录的子列送 $n\to\infty$。由[严格端点](strictendpoint.md)有任意大的此种纪录，并且 $X_{|v|}/|v|^3\lesssim G(v)$，由分壳即得。对任何固定 $0<\alpha<\gamma<\infty$ 及
$E\subseteq\{x:\alpha R\le |x|\le\gamma R\}$，
$$
 \limsup_*\int T_E^3\,d\nu\lesssim_{\alpha,\gamma}
                        R^9 k(R)^{3/2},\qquad
              \sup_{x\in E} P(x)\lesssim_{\alpha,\gamma}\sqrt{k(R)} .
                                                                         \tag{5}
$$
常数也可依赖 $\eta,C_0$。第一式用[任意削弱图的三次矩 (4)](kernelgain.md#允许削弱的三次矩)于未削弱图，远距参数取 $|v|$。该文为固定 $\eta=1/1024$ 写出，三次矩推导只需 $3\eta<3/2$。对每个固定的 $R$，所涉内壳的半径最终均小于 $|v|^{1/32768}$。用有限个二进壳覆盖 $E$，其编号 $j=i+O_{\alpha,\gamma}(1)$，故 $V_j\lesssim V_i\le C_0 R^{3/2}\sqrt{k(R)}$，向外用 $k$ 不增，向内用最大值的定义。该文的 $X_{|v|}/|v|^3$ 除以 $G(v)$ 后有界，即得第一式。第二式由[近腿 (1)](nearleg.md)同样取极限。只在 (4) 使用单端链，不需对整条球面链取无限体积极限。

## 用六点交换迫使一阶矩达到同一量级

取 $D$ 内部的一个小闭立方体 $D'$，与 $D$ 边界距离为正。取充分小而固定的 $\epsilon>0$，令
$$
       E=\{x:\epsilon R\le |x|<2\epsilon R\},\qquad
       F=RD'\cap\mathbb Z^3 .
$$
使 $x\in E,y\in F$ 时 $y-x\in RD$。两组点数均与 $R^3$ 可比，常数可依赖 $D$ 与 $\epsilon$。用 $G_{xy}=G(x-y)$、$K_{xy}=K(x-y)$。因 $|x-y|_1<R$，有 $K_{xy}\ge k(R)$。又取 $\epsilon$ 充分小可保证
$$
                 G_{xy}+G(y)\le G(x)/8 .
                                                                         \tag{6}
$$
确实左端至多 $2g(\lfloor c_D R\rfloor)$，右端至少 $g(\lceil6\epsilon R\rceil)/8$，用[单点预测 (6)](../continuity/prediction.md#逐点的尺度比较)的 $g(t)\lesssim(s/t)g(s)$ 即得。此处用于临界零磁化自由态。

记 $U=x-y$、$A=v-0$，
$$
                  F_{xy}=C(U+A),\qquad J_{xy}=C(2U+A).
$$
由 Ginibre 余弦不等式和复 Wick 上界，
$$
 F_{xy}\ge G(x)G(v-y)-G(x-v)G(y) .
$$
这是对 $x-0,v-y$ 的余弦作比较，再对反向项用两种配对。由[固定平移比](densityfree.md)，固定 $R$ 后 $G(v-y)/G(v),G(v-x)/G(v)\to1$。结合 (6)，对所有充分远的 $v$，
$$
           F_{xy}-G_{xy}G(v)\ge \tfrac12 G(x)G(v).                 \tag{7}
$$

另一方面，[两个方向的六点交换 (7)](pointmirror.md)给出
$$
          K_{xy}F_{xy}\le G_{xy}J_{xy}+H_{y0}(x)H_{xv}(y).
$$
用[逐腿反射 (1)](pointmirror.md)和 (6) 得
$$
 H_{y0}(x)\le C_D\sqrt{k(R)}G(x),
$$
因最小距离至少 $c_\epsilon R$，纪录条件控制 $k(\lfloor c_\epsilon R/8\rfloor)\lesssim_\epsilon k(R)$。在有限盒中还有[标记后的有序访问 (4)](gaussmark.md#从远标到三个近标)
$$
 J^{\rm box}_{xy}\le K^{\rm box}_{xy}G^{\rm box}_{0v}
                         +32G^{\rm box}_{0v}\int p_x p_y\,d\nu .
$$
具体地，两普通端互配时抽出开链，余图上的双荷关联至多是原图的 $K^{\rm box}_{xy}$。否则接回两枚标记即是一条先过 $x$ 后过 $y$ 的开链，放松次序后支付 $32p_xp_y$。由此先将 (7) 代入六点交换，再用此上界，除以 $G(x)G(v)$，并用 $G_{xy}/G(x)\le1$。对 $E\times F$ 求和，有限点位固定时先取自由极限，最后送远端走掉。因
$H_{xv}(y)/G(v)\to P(y-x)$，得到
$$
 c_D R^6 k(R)
 \le C\limsup_*\int T_E T_F\,d\nu
     +C_D\sqrt{k(R)}\sum_{x\in E,y\in F}P(y-x).                     \tag{8}
$$
若逐项使用有限盒上界，可先将包含全部 $J_{xy}^{\rm box}$ 的和一起放大，再取迭代上极限，所以第一项确为同一测度上的乘积积分。

令 $b=R^{-3}\sum_{RD\cap\mathbb Z^3}P$。第二项至多 $C_D R^6\sqrt{k(R)}b$，因为固定位移有至多 $|E|$ 个原像。第一项只要 $F$ 中的**一阶**访问就能控制。事实上，按 Cauchy–Schwarz 和 Hölder，
$$
 \int T_E T_F\,d\nu
  \le\left(\int T_F\,d\nu\right)^{1/2}
     \left(\int T_E^3\,d\nu\right)^{1/3}
     \left(\int T_F^3\,d\nu\right)^{1/6} .
$$
由 (4)–(5)，右端迭代上极限至多 $C_D R^6 b^{1/2} k(R)^{3/4}$。代回 (8)，以 $s=b/\sqrt{k(R)}$ 记，即 $1\le C_D(s+\sqrt{s})$，故 $s\ge c_D$。这证明 (2)。

## 单端访问的位置比较

取一个坐标整面、半整面或过格点的整数对角面，反射记为 $\vartheta$。假设原点与 $a$ 在同一闭半空间。由[单普通端反射比较](shellcost.md#把固定端的访问换成同窗访问)，另一普通端取反射不变权 $\delta_v+\delta_{\vartheta v}$，得
$$
           H_{\vartheta a,v}(0)+H_{\vartheta a,\vartheta v}(0)
                       \le H_{a,v}(0)+H_{a,\vartheta v}(0).
$$
固定反射和 $a$，除以 $G(v)$ 送 $v$ 至无穷。反射是格点正交对称复合固定平移，故 $G(\vartheta v)/G(v)\to1$。又平移第一端到零并用[固定平移比与任意方向单端律](densityfree.md)，$H_{a,v}(0)/G(v)\to P(-a)=P(a)$。因此
$$
                  P(\vartheta a)\le P(a),\qquad
          |x|_1\le |y|_\infty\ \Longrightarrow\ P(x)\ge P(y).
$$
第二式先把 $y$ 的两个较小坐标缩至零，再把主轴距离缩至 $|x|_1$，最后用对角反射将该坐标依次分拆为三个坐标，立方对称允许调整符号与次序。取一个同时满足 $\inf_{z\in D}|z|_\infty>c$、$\sup_{z\in D}|z|_1<1$ 的闭长方体，在 (2) 中对其格点平均，即证 (2a)。

## 在全部尺度上求和

取任一上述 $D$，固定 $\eta\in(0,1/2)$。置 $\mathcal I=\{i:V_i=v_i\}$。由 (2) 和 Cauchy–Schwarz，对所有充分大的 $i\in\mathcal I$，
$$
                  \sum_{x\in 2^iD\cap\mathbb Z^3}P(x)^2\gtrsim v_i^2 .
$$
这些盒在全部二进尺度上的重数一致有界。每个 $j$ 选取达到 $V_j$ 最大值的 $i\le j$，则 $i\in\mathcal I$ 且 $v_j^2\le 2^{-2\eta(j-i)}v_i^2$。按 $i$ 求和，每个纪录只付一个收敛的几何级数。于是
$$
       \mathcal K_{2^n}\lesssim\sum_{j=0}^n v_j^2
              \lesssim\sum_{i\le n,\ i\in\mathcal I}v_i^2
              \lesssim\mathcal P_{2^n},
$$
有限个初值用 $P(0)=1$ 吸收，第一步用[荷二位置比较](pointmirror.md)按最大范数分壳。一般 $R$ 取下方相邻的 $2^n$，$v_{n+1}^2\le8v_n^2$，故仍有同一上界。反向为[混合下界 (1)](mixedbubble.md)，证毕。

临界性用在 (5) 的研究稿输入、纪录远端的存在和 (6) 的单点预测。这里的第三矩用于给真实普通单端链的访问概率作下界，未证明两条单端链几乎处处相遇无穷次，也未得到全尺度普通平方泡图相对于末壳的上界。
