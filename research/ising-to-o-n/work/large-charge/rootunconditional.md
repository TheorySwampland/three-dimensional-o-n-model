# 荷二比不消失时的无穷根迹与首停增益

**研究稿，待复核。** 取三维最近邻零场铁磁 XY 的自由态，$\beta=\beta_\chi$ 为自由磁化率阈值。$|x|$ 用最大范数，$Q_r=\{|x|\le r\}$。写 $z_x=e^{\mathrm i\theta_x}$，$C(P)=\langle z^P\rangle$ 为整数荷矩，点名也表示正单位荷。设 $a=0$，
$$
 G(x)=C(a-x),\quad K(x)=C(2a-2x),\quad g(r)=G(re_1),\quad k(r)=K(re_1),
 \qquad X_r=\sum_{Q_r}G,\quad Y_r=1+\sum_{j=1}^r j g(j).
$$
此处不假定四点 Wick 分解、不作幂律假设。假定
$$
                  \limsup_{|x|\to\infty}K(x)/G(x)^2>0 .             \tag{1}
$$
每次固定位置、壳与远端后，先用自由盒穷竭，以下极限估计允许先取相应的盒上、下极限。

## 结论

用一份物理有向流，每条有向边的重数 $m$ 带权 $(\beta/2)^m/m!$，给定出减入为 $a-b$，按有源配分归一。令 $q$ 为 $|b|\to\infty$ 的[单端局部极限](densityfree.md)。独立抽两份 $q$，叠加箭头，根处补两枚正外腿，逐点独立均匀配对入、出半边。设 $D$ 为两枚外腿所出无穷迹的访问集。则
$$
                  \boxed{\quad\sum_{x\in D}g(3|x|)=\infty
                              \quad\text{几乎处处}.\quad}            \tag{2}
$$
一条独立的普通单份 $q$ 配对链几乎必然在 $D$ 中访问无穷多个不同点。特别地，[首停增益 (2)](stopcluster.md) 的四点反设可以去掉，仍有
$$
                    \boxed{\quad Rg(R)Y_R\to\infty .\quad}           \tag{3}
$$

## 把双荷回避用在普通二点纪录壳

由[全方向三角估计 (1)](fartriangle.md)，可沿轴选择 $b=n e_1$ 使 $K(b)\ge\kappa G(b)^2$，$\kappa>0$ 固定。对每个固定 $z$，
$$
      G(b-z)/G(b)\to1,\qquad
      \liminf_n K(b-z)/G(b)^2\ge\kappa .                             \tag{4}
$$
第一式用[固定平移比 (3)](densityfree.md)。第二式用[位置比较](../switch/visit/macro.md)及反射正性给出的轴向对数凸性，
$K(b-z)\ge k(n+|z|_1)\ge k(n)^{1+|z|_1/n}$。因 $k(n)\ge c_\kappa n^{-4}$，所多幂次无损。

按[严格端点 (1)](strictendpoint.md)，取二进半径 $r_i$ 严增，使 $r_i^{3/2} g(r_i)$ 是截至该处的二进纪录且趋于无穷。令
$$
 S_r=\{z:r\le |z|<2r\},\quad L_r=\sum_{S_r}G,\qquad
 W_h(F)=\frac1h\sum_{i=1}^h\frac{|F\cap S_{r_i}|}{L_{r_i}} .
$$
纪录给出 $X_r\lesssim r^3g(r)$，只须将较小二进壳按 $t^3g(t)\le (t/r)^{3/2}r^3g(r)$ 求和。又 $g(r/2)\le 2^{3/2}g(r)$，故对数凸性给 $g(6r)\gtrsim g(r)$。于是 $L_r\asymp X_r\asymp r^3g(r)$、$X_{4r}\lesssim L_r$，以及
$$
                    g(6r)L_r\longrightarrow\infty .                \tag{5}
$$

记 $U=a-b$。对 $j=1,2$ 取源 $(jU,0)$ 的两份独立流，和方向配对，$D_j$ 为全部开迹的访问集，记概率为 $\mathbb P_j$。由[单访与二访 (2)](endpointkernel.md)，
$$
             \limsup_n\mathbb E_1(W_h(D_1)-1)^2\le C/h .
$$
给出跨壳求和细节。先固定所有壳取 $n\to\infty$，单访极限是 $G(z)$，二访上界是
$G(z-w)(\sqrt{G(z)}+\sqrt{G(w)})^2$。单壳归一二阶矩至多 $C$，用 $X_{4r}\lesssim L_r$。对 $s\ge8r$ 的两个纪录壳，$z\in S_r,w\in S_s$，有 $G(w)/G(z)\le Cr/s$，这里用[滑动红外比较](../infrared/scale.md) $X_s/s^2\lesssim X_r/r^2$。平移 $S_s$ 只增加厚 $2r$ 的边带，质量至多 $Crs^2g(s/2)$。故归一交叉矩至多 $1+C\sqrt{r/s}$，几何求和即得。

按[双荷回避 (3)](twosurvival.md)的有限图随机标记版本，对 $t>0$，
$$
 \limsup_n\mathbb E_2 e^{-tW_h(D_2)}
       \le\kappa^{-1/3}\big(e^{-t}+Ct/\sqrt h\big)^{2/3}.
$$
所以先令 $h\to\infty$ 再令 $t\to\infty$，
$$
          \lim_h\limsup_n\mathbb P_2\{W_h(D_2)<1/3\}=0 .             \tag{6}
$$

## 将 (6) 传给两个独立单荷

取两份物理源为 $(U,U)$，合计箭头方向记为 $\alpha$。只观察合计编号副本、$\alpha$ 与其配对，概率记作 $\mu$，根迹访问集写作 $D^{(b)}$。用[移荷换向 (2)](twosource.md)，记 $\nu_z$ 是同一观测下源换为 $(a+z-2b,a-z)$ 而分母不变的测度。另在差方向独立配对并在 $b$ 加正负两外腿，令 $I_z$ 为其开迹访问 $z$ 的指标。则
$$
            \nu_z(f)=\mathbb E_\mu f I_z,\qquad
            \nu_a=\frac{K(b)}{G(b)^2}\mathbb P_2 .                   \tag{7}
$$
对每个固定 $z$，由 (6) 得
$$
             \lim_h\limsup_n\nu_z\{W_h(D^{(b)})<1/3\}=0.            \tag{8}
$$
确实，在第一副本添固定简单路 $a\to z$，在第二副本添反向路，在 $\alpha$ 配对中把新增副本单独接成一圈。原根迹完整保留，新源为 $(2U,0)$。在路上度数至多 $M$ 时，指定各类末号副本作新增副本，映射可逆于像上，边权及配对权损失至多 $C_{z,M}$。超出截断的质量由 (7) 及[有源度数指数矩 (3)](shellpower.md)一致趋零。先用 (6)，再令 $M\to\infty$。

对纪录半径 $r$ 令 $\bar\nu_r=L_r^{-1}\sum_{S_r}\nu_z$。由 (7) 及[背景二访 (1)](../switch/background.md)，
$$
                 \limsup_n\mathbb E_\mu
                    \left(L_r^{-1}\sum_{S_r} I_z\right)^2\le C .    \tag{9}
$$
事实上核 $B_{ij}=C(U+i-j)/G(b)$ 满足
$$
 B_{bz}=G(z)/G(b),\quad B_{zb}\le 2G(b-z),\quad
 B_{zw}\le G(z-w)+G(w)G(b-z)/G(b).
$$
代入 $\mathbb E I_z I_w\le 2(B_{bz}B_{zw}B_{wb}+B_{bw}B_{wz}B_{zb})$，先用 (4) 再按 $X_{4r}\lesssim L_r$ 求和即可。

以下是移荷下界中要保留的一致性。对每个固定局部事件 $A$，
$$
             \liminf_{i\to\infty}\liminf_n\bar\nu_{r_i}(A)
                        \ge c_\kappa\lim_n\mu(A) .                  \tag{10}
$$
先在两物理层各自固定一组边上所有有向重数，删去这些边，余图矩记 $C_*$。原余荷为 $P-b,Q-b$，其中 $P,Q$ 是固定净荷一。只须考虑原概率极限为正的精确读数。此时
$$
 \lim_{|v|\to\infty} C_*(Q-v)/G(v)\in (0,\infty).
$$
因为原第二层读数概率正是该比乘上一个与 $v$ 无关的正常数（指定的阶乘权乘删边真空配分比），且[单端唯一性](densityfree.md)适用于所有端向。同理适用于 $P$。于是固定 $z$ 后取 $n$ 足够大，再看充分大的 $|z|$，新旧质量比
$$
                \frac{C_*(P+z-2b)\,C_*(Q-z)}
                     {C_*(P-b)\,C_*(Q-b)}                          \tag{11}
$$
的第二因子至少为 $G(z)/(2G(b))$。门槛可依赖固定读数。

在无穷分量取固定点 $u$，写 $T=P-u$。各有限分量都平衡，故 $C_*(T)>0$。对 $j=1,2$ 有
$$
 \limsup_n
 \frac{|C_*(T+j(z-b))-C_*(T) C(j(z-b))|}{G(b)^j}
                          \le C_T G(z)                              \tag{12}
$$
对充分远的 $z$ 成立，常数可依赖删边。这是[中性团交换](tworemote.md)及[移荷估计 (7)](twosource.md)的逐距离版本。具体地，合并源时跨组连接由固定团到 $b$，余下配对须从 $z$ 接回固定团，或先有 $z$ 到固定团的连接，余项仍有 $j$ 根到 $b$ 的腿。分开源时同号交换把 $z$ 或 $b$ 移入固定团，分别付 $O_T(G(z))$ 或 $O_T(G(b))$，其余项付 $O_T(G(b)^j)$ 或 $O_T(G(z)G(b)^{j-1})$。删边对远方矩的影响沿有限条边积分，用同一交换估计处理一对中性端头。各项都用未删图复 Wick 上界，由 (4) 先对固定 $z$ 比较所有到 $b$ 的腿，再对固定团到 $z$ 的腿用固定平移比。这里未用双边幂律。

取[背景 Gram 矩阵 (2)](../switch/background.md)，如移荷估计中以 $b-T$ 为总荷，基点 $b$，指标 $u,z$，得到半正定矩阵
$$
 \left(1-\frac{C_*(T)C_*(T+i+j-2b)}
                   {C_*(T+i-b)C_*(T+j-b)}\right)_{i,j\in\{u,z\}} .
$$
第一个对角元至多一。由 (4)、(12)，先选 $|z|$ 充分大，再取 $n$ 充分大，第二个对角元至多 $1-\kappa/4$，同时 $C_*(T+z-b)\ge C_*(T)G(b)/2$。故 (11) 的第一因子至少是 $(1-\sqrt{1-\kappa/4})G(b)/2$。常数与读数无关。条件于物理重数的编号和 $\alpha$ 配对核相同，枚举精确读数先取有限项再单调收敛即得 (10)。未将 (7) 用于物理颜色事件。

## 从局部事件到径向势

沿子列使所有固定 $z$ 的 $\nu_z$ 同时局部收敛，极限记作 $\nu_{z,\infty}$。由 (7) 可行，$\mu$ 的局部极限 $\mu_\infty$ 就是结论中的两份 $q$ 加配对。对任意固定点 $x$，从其接合反向找到半径 $l>2|x|+2$ 仍未碰根或闭合的概率，由[逆向切段](differenceend.md)至多
$$
          C\sum_{|v|=l} C(a+x-b-v)^2/G(b)^2 .
$$
先令 $n\to\infty$，用复 Wick 上界和 (4)，所得上极限至多 $C l^2 g(\lfloor l/2\rfloor)^2=o(1)$，末步用[红外振幅消失 (1)](residuezero.md)。由 (7) 这也控制各 $\nu_z$。因此固定 $h$ 的访问集事件可传入极限，(8) 给每个 $\nu_{z,\infty}$ 下 $W_h(D)<1/3$ 的质量趋零。

若 $E=\{\sum_{x\in D}g(3|x|)<\infty\}$，由 (5) 必有 $W_h(D)\to0$，故 $\nu_{z,\infty}(E)=0$ 对每个 $z$ 成立。但 (9) 使 $\bar\nu_{r,\infty}$ 对 $\mu_\infty$ 的密度在 $L^2$ 中一致有界。以局部 $[0,1]$ 函数在 $L^2(\mu_\infty)$ 中逼近 $\mathbf1_E$，(10) 仍适用，得到 $\mu_\infty(E)=0$。这证明 (2)。

## 去掉接合权并返回实际镜面

在两份 $q$ 的实验中，$d'_x$ 记总接合数，$m_x$ 记属于根迹的接合数，包括外腿接合。令
$$
               \xi_x=(m_x-\mathbf1_{x=a})/(d'_x+1-\mathbf1_{x=a}).
$$
由[同荷根的换根](densityescape.md#同荷根的换根)，$\xi$ 满足对任意非负可测 $f$ 的恒等式
$$
       \mathbb E\sum_z\xi_z f(\xi,z)=
       \mathbb E\sum_z\xi_z f(\tau_z\xi,-z),
       \qquad(\tau_z\xi)_x=\xi_{z+x}.
$$
该段的有限图换根只用编号翻转。传极限所需的逆向截断已在上节给出，归一比用 (4)，单端唯一性用任意方向版本。并未调用该文随后在四点反设下的势发散结论。

这里 $\xi_0>0$ 且 $\mathbb E(1/\xi_0)\le \mathbb E d'_0<\infty$，因为两根腿必在不同接合上。将根律乘 $1/\xi_0$ 后归一，新旧概率等价。在恒等式中将测试改为
$$
       \frac{f(\mathbf1_{\{\xi>0\}},z)}{\xi_0\xi_z}
$$
并在分母为零处取零。由此新律下的集合指标 $\mathbf1_D$ 本身满足同一换根式。这样可以直接使用 (2)，无需在低密度壳上估计每个点的接合份额。

普通单份探针的前缀后一访及二访界在 (1) 下成立，见[无四点反设的推广](densityfree.md)末段。故[两次换根判据 (5)–(7)](densityescape.md)用于新律下的 $\mathbf1_D$，(2) 给出几乎必然有无穷多个共同点。由等价性可返回原律。

最后，按[真实镜面根的标记换向](rootprefix.md)开头的有限盒操作，以 $\Lambda_a$ 偏置选中的触面迹两臂在固定邻域的资料，由物理源从根到像点的两端流配对得到。镜距 $d\to\infty$ 时，[双端独立性](densityfree.md)给其极限正是两份 $q$ 叠加的根迹，独立普通探针的端距只需趋于无穷。固定 $m$，极限实验中在某个固定步数前见到至少 $m$ 个异于根的共同点的概率可任意接近一。先固定该步数再令 $d\to\infty$，这些前缀都在半径 $\lceil d^{1/3}\rceil$ 内。有限盒实验中所选两臂都在触面集内，故得到[首停文 (3)](stopcluster.md)，对端距至少 $2d$ 一致。该文其余部分仅须把 $rg(r)\to0$ 的依据换成红外振幅消失，即得 (3)。

临界性用于严格端点、滑动红外比较、局部极限与红外振幅消失。这里 (1) 仅用于选择双荷存活和普通探针下界的远端，真实镜面与真实探针均无此限制。未得到 (3) 的幂次速率。
