# 固定两端的单链访问扩散与两条链合并后的真空比

三维零场最近邻铁磁单位球面 $O(N)$，固定整数 $N\ge2$。取[周期磁化率端点](../continuity/endpoint.md) $\beta_*$ 的全空间态，XY 也可取 $\beta_\chi$ 自由态。写
$$
 z=s^1+\mathrm i s^2,\quad G(x)=\langle z_x\bar z_0\rangle,\quad
 K(x)=\langle z_x^2\bar z_0^2\rangle,\quad
 H_{ab}(x)=\langle z_x^2\bar z_a\bar z_b\rangle,\quad
 p_{ab}(x)=\frac{H_{ab}(x)}{G(a-b)} .
$$
记 $g(r)=G(re_1), k(r)=K(re_1), Q_R=[-R,R]^3\cap\mathbb Z^3$，$X_R=\sum_{Q_R}G$，距离用最大范数。两端取 $a=0,b=Re_1$，$d(x)=\min(|x-a|,|x-b|)$。由[单链一访恒等式 (1)](universalwire.md)，普通球面开链从 $a$ 到 $b$ 访问 $x$ 的概率为 $(N+2)p_{ab}(x)/4$，此处指固定格点的热力学极限。换算用了 $H_{ab}(x)=8\langle s_a^1s_b^2s_x^1s_x^2\rangle$ 和 $G(a-b)=2\langle s_a^1s_b^1\rangle$，由平面旋转平均即得。

## 结论

假设有 $0<\delta\le1/64$ 使得
$$
 k(r)\le C (1+r)^{-3-64\delta},\qquad \alpha=3/2+8\delta .          \tag{1}
$$
则存在无穷多个 $R$，使
$$
 \boxed{\qquad p_{ab}(x)\le C'(1+d(x))^{-\alpha}
                     \qquad(x\in\mathbb Z^3).\qquad}                \tag{2}
$$
若 $r^\alpha g(r)$ 无界，则每个充分大的历史纪录 $R$ 都满足 (2)。常数只依赖固定模型与 (1)。因此这些尺度上 $\sum_x(1+d(x))^{8\delta}p_{ab}(x)^2\le C''$。对两对长度相同的轴向端点，亦可分别平移或作带符号坐标置换。若两组端点间的最小距离为 $D$，则
$$
 \sum_x p_{ab}(x)p_{a'b'}(x)\le C'(1+D)^{-16\delta}.                \tag{3}
$$
确实，展开 (2) 中两个端点的上界，逐项卷积两个 $(1+|x|)^{-\alpha}$ 即可。两中心相距 $l$ 时，各中心半径 $l/2$ 内的和至多 $C(1+l)^{3-2\alpha}$，外部按距离作二进求和亦然。

若 (1) 成立且 $r^\alpha g(r)$ 无界，还将证明一个必要后果。将两条**独立**的同端开链并入同一个图，沿纪录 $R$，下文构造的真空配分比 $Z_{tu}Z/(Z_t Z_u)$ 必以趋一概率小于 $R^{-16\delta}$。对 XY，此比值恒不小于一，因而
$$
 \boxed{\qquad N=2\quad\Longrightarrow\quad
           \liminf_{r\to\infty}\frac{-\log k(r)}{2\log r}\le3/2 .
          \qquad}                                                   \tag{4}
$$
这里使用 XY 的[磁化率尺度下界 (4)](../os/reflection.md)。一般分量下，若 $\limsup\log X_R/\log R\ge3/2$ 且下文的真空比有一致正概率的正常数下界，也有同一指数结论。后两个输入在一般分量下均不作假设用于证明 (2)。

## 辅助半径

以下使用[荷二逐腿权 (2)、轴值和 (6)](tensorhardy.md)及其临界输入
$$
 X_l\ge c l,\qquad X_l\le C l^2,\qquad
 g(\lfloor l/4\rfloor)\le C X_l/l^3,\qquad
 G(x)\le g(|x|),\quad K(x)\le k(|x|).
$$
逐腿权的证明还用了滑动红外。对距离 $l$ 的双荷，权为
$$
 J(l)=\frac{\sqrt{g(\lfloor l/4\rfloor)}}{X_l}
 \sum_{v=0}^l(1+v)^2\sqrt{g(v)k(\lfloor v/64\rfloor)}
 \le C l^{-\lambda},\qquad \lambda=3/2+16\delta .                    \tag{5}
$$
确实，半径 $u$ 的二进壳对和式至多贡献 $C\sqrt{X_u}u^{-32\delta}$，由 Cauchy–Schwarz 与 (1) 得出，首壳单独计。$u\le\sqrt l$ 时用 $\sqrt{X_u}\le Cu$，这部分和至多 $C l^{1/2-16\delta}\le C\sqrt{X_l}l^{-16\delta}$。更大壳直接用 $X_u\le X_l$ 得同一上界。

对充分大 $r$，若 $g(r)\ge r^{-\alpha}$，则存在二进整数 $s$ 满足
$$
 r^{1-\delta}\le s\le r/16,\qquad g(s/256)\le C_\delta g(s).         \tag{6}
$$
在此区间选相邻倍率为 $256$ 的二进点，若每步违反所写倍增，则 $g$ 从右到左至少扩大 $C_\delta^{\delta\log_{256}r-O(1)}$，取 $C_\delta$ 足够大即与 $g(0)\le1$ 矛盾。

记录两个局部推论。若大整数 $s$ 满足 $g(\lfloor s/256\rfloor)\le C_* g(s)$，则
$$
 \begin{aligned}
 G(se_1+w)&\asymp g(s) &&(|w|\le c_*s),\\
 H_{uv}(0)&\le C\sqrt{k(\lfloor s/256\rfloor)\,g(|u|)g(|v|)}
                         &&(|u|,|v|\ge s/2).
 \end{aligned}                                                       \tag{7}
$$
常数只依赖固定模型及 $C_*$。第一式用[轴点邻域反射差 (4)](oddchannel.md)，只需 $G$ 在固定小倍率的轴值上界。具体地沿 $e_1,e_1+e_2,e_1+e_3$ 三方向行走，每步两端都保留至少 $s/2$ 的法向坐标差（面对角用坐标和）。中间留出 $\lfloor s/32\rfloor$ 步正转移，两端各自反射平方范数至多 $C g(\lfloor s/256\rfloor)$。由 $\sup_{0\le v\le1}(1-v)v^{\lfloor s/32\rfloor}\le C/s$，累加误差至多 $C|w|g(s)/s$，选小 $c_*$。第二式直接用[轴点链 (8)](tensorhardy.md)取辅助距离 $\lfloor s/4\rfloor$。该式只需 $g(\lfloor s/64\rfloor)\le C_*g(\lfloor s/4\rfloor)$，后者由所给倍增推出。两式均不要求任意方向的普通二点下比较。

## 先在距离较近的盒内平均

设 $R$ 是 $r^\alpha g(r)$ 的纪录，且 $s$ 满足 (6)、$s\le R/16$。取边长与 $s$ 可比的小盒 $A$，中心 $se_1$，半径至多 $c_*s$，减小 $c_*$ 使其小于 $1/8$。将证
$$
             |A|^{-1}\sum_{y\in A}p_{ab}(y)\le C s^{-3/2-12\delta}. \tag{8}
$$
在有限图的普通开链概率下，令 $P_y$ 为开放链在 $y$ 的接合数除以 $N+2d_y'$，其中 $d_y'$ 为图在该点的总接合数。由[有序访问 (3)–(4)](orderhit.md)，$0\le P_y\le1/2$，$\lim_{\rm vol}\mathbb E P_y=p_{ab}(y)/4$。任意固定 $m\ge2$，点 $y_i\in A$ 两两相距至少 $l$，$1\le l\le s$，有
$$
 \limsup_{\rm vol}\mathbb E\prod_i P_{y_i}
      \le C_m l^{-\lambda(m-1)}.                                     \tag{9}
$$
事实上，所引 (4) 给出由两根普通腿和 $m$ 枚双荷组成的矩上界，除以链总质量 $g(R)/2$。在复标签展开的每项上，先用[多标签交换 (4)](labelexchange.md)与真空抽掉 $b$ 的一对。伙伴在 $a$ 或某个 $y_i$，故普通二点至多 $g(\lfloor R/2\rfloor)\le Cg(R)$，消去整个分母。余下至少 $m-1$ 枚双荷相互及离所有余下普通腿距离至少 $l/2$。用逐腿权与 (5)，普通腿付常数，即得 (9)。这一步将远端剥去后才估计标记，从而没有 $R/s$ 的损失。

为完整起见，给出从 (9) 到 (8) 的分格。取 $m$ 使 $\lambda/m\le4\delta$。在边长 $u=L^h\le s$ 的嵌套分格上写 $T_D=\sum_{y\in D\cap A}P_y$。当 $u>1$，记 $V_D$ 为该盒内互距至少 $l=u/L$ 的全部有序 $m$ 元组的 $\prod P_{y_i}$ 之和。按[稀疏标记分格](shellmark.md)，
$$
 T_D^m\le C_m\sum_{D'\text{ 直接子盒}} T_{D'}^m+2 V_D .
$$
确实，按各点权重比例独立抽取 $m$ 点。若至少一半概率分离，则用第二项。否则并集界给 $T_D\le 54m^2\max_{D'}T_{D'}$，因为每子盒连同邻格至多 $27$ 盒。零质量时平凡。

记 $F(u)=\limsup_{\rm vol}\sum_D\mathbb E T_D^m$。由 (9) 及盒数上界，
$$
 F(u)\le C_m F(u/L)+C_{m,L} s^3 u^{(3-\lambda)(m-1)},\qquad
 F(1)\le Cs^3 .
$$
取大整数 $L$ 使 $C_m L^{-(3-\lambda)(m-1)}\le1/2$，归纳到不超过 $s$ 的最大 $L$ 幂。该层只需 $C_L$ 盒覆盖 $A$，故 $\limsup_{\rm vol}\mathbb E\sum_A P_y\le C s^{3-\lambda+\lambda/m}$。除以体积得到 (8)。

## 从平均返回单点

先给一个远点界。若 $r=d(x)$ 充分大，则对任意两端（不要求纪录）
$$
                  H_{ab}(x)\le C g(r) r^{-\alpha}.                  \tag{10}
$$
若 $g(r)<r^{-\alpha}$，由[四标签比较 (1)](labelexchange.md)得 $H_{ab}(x)\le4G(a-x)G(b-x)\le4 g(r)^2$。否则取 (6) 的 $s$ 并用 (7)，注意 $(1-\delta)(3/2+32\delta)\ge\alpha$。特别地对纪录 $R$，只要 $r\ge cR$，便有 $g(r)\le C_c g(R)$，证得该部分的 (2)。

以下设 $1\ll r<cR$，不妨 $r=|x-a|$。取 $c$ 充分小，纪录性质保证 $R$ 满足 (7) 的倍增，故 $G(b-x)\asymp g(R)$。若 $g(r)<r^{-\alpha}$，普通四标签比较已足够。否则取 (6) 的 $s$ 和 (8) 中小盒内任意 $y$，写
$$
 u=a-x,\quad v=b-x,\quad u'=a-y,\quad v'=b-y .
$$
由 (7)，$G(u')\asymp g(s)\ge g(r)$（这里仅指下界至多损失常数），$G(v),G(v')\asymp g(R)$。固定双荷在零，由带背景三角式，
$$
 \sqrt{G(u')H_{uv}(0)}
 \le \sqrt{G(v)H_{uu'}(0)}+\sqrt{G(u)H_{u'v}(0)} .
$$
对 $H_{u'v}$ 用同一式插入 $v'$。平方、除以 $g(R)$，再分别对近端对、远端对用 (7)，得
$$
 \begin{aligned}
 p_{ab}(x)&\le C\left[
 \frac{H_{uu'}(0)}{g(s)}+
 \frac{g(r)}{g(s)}p_{ab}(y)+
 \frac{g(r) H_{vv'}(0)}{g(R)^2}\right]\\
 &\le C\left[
 \sqrt{k(\lfloor s/256\rfloor)}+p_{ab}(y)
 +\frac{g(r)}{g(R)}\sqrt{k(\lfloor R/256\rfloor)}\right].
 \end{aligned}                                                       \tag{11}
$$
末项至多 $C(R/r)^\alpha R^{-3/2-32\delta}\le C r^{-\alpha}$。对 $y$ 平均，(8) 及 $(1-\delta)(3/2+12\delta)\ge\alpha$ 给 (2)。有界 $r$ 用访问概率不超过一。

若 $r^\alpha g(r)$ 有界，取无穷多个 $R$ 使 $g(\lfloor R/2\rfloor)\le16g(R)$。这样的二进尺度存在，否则轴值和有界，与 $X_R\ge cR$ 矛盾。对任意 $x$，两端中较远者至少距 $R/2$，故四标签比较直接给 $p_{ab}(x)\le C g(d(x))$。这完成 (2) 的另一种情形。

## 两条独立链的真空比

回到任意零场有限铁磁球面图。取不同的 $a,b$，普通二点 $G(a,b)>0$，以下 $K(a,b)$ 也取有限图读数。令 $J(t)_{ij}=J_{ij}\sqrt{t_it_j}$，$Z_t$ 是以此边强积分全部自旋的配分函数，$Z=Z_{\mathbf1}$。固定一条从 $a$ 到 $b$ 的有序开放链 $\gamma$，记 $h_x$ 为该链的访问次数，包含端点。抽取各点独立的
$$
 t_x\sim\operatorname{Beta}(N/2,h_x),\qquad t_x=1\quad(h_x=0),
$$
给定 $\gamma$ 后该乘积律记作 $\nu_h$。链的未归一质量（两端取第一色，除以真空配分）为
$$
 W(\gamma)=\left(\prod_{e\text{ 沿链}} J_e\right)
             \left(\prod_x c_N(h_x)\right)\int \frac{Z_t}{Z}\,d\nu_h(t).
                                                                        \tag{12}
$$
这由挑选链的编号边副本消去阶乘，再用
$c_N(m+h)=c_N(m)c_N(h)\int t^m\,d\operatorname{Beta}(N/2,h)$ 得到，其中 $m$ 是余下的配对数。各剩余半边分得 $\sqrt t$，正给削弱耦合。两条链取指定配对的质量 $W(\gamma,\eta)$ 用同一式，把步列合并，访问数换成 $h_x+h'_x$。这将 [XY 两条开迹的积分](twotrail.md)扩展到球面正配对。

令 $\mathbb P$ 独立抽两条链，各按 $2W(\gamma)/G(a,b)$。各链抽到后独立按 $Z_t\,d\nu_h/\int Z_t\,d\nu_h$ 和 $Z_u\,d\nu_{h'}/\int Z_u\,d\nu_{h'}$ 抽取 $t,u$。置
$$
 I=\sum_x h_x h'_x,\qquad V=\log\frac{Z_{tu}Z}{Z_t Z_u},\qquad (tu)_x=t_xu_x.
$$
则
$$
 \boxed{\qquad \frac{K(a,b)}{2G(a,b)^2}
                  \ge \mathbb E_{\mathbb P}\exp\{V-2I/N\}.\qquad}     \tag{13}
$$
确实，独立的 $\operatorname{Beta}(A,h)$ 与 $\operatorname{Beta}(A+h,h')$ 之积服从 $\operatorname{Beta}(A,h+h')$，比较各整数矩即可。第二因子随机支配 $\operatorname{Beta}(A,h')$，因为两密度之比递增，零参数情形按点质量处理。因此在未倾斜乘积律下，合并参数逐坐标随机支配 $tu$，取 $A=N/2$。$Z_t$ 由正配对展开逐坐标不减，故合并积分下界可直接使用 $Z_{tu}$。又
$$
 \frac{c_N(h+h')}{c_N(h)c_N(h')}
 =\prod_{j=0}^{h'-1}(1+2h/(N+2j))^{-1}\ge e^{-2hh'/N}.
$$
由 (12) 除以两条独立链的权即给条件于链的指数下界。最后 $K(a,b)=8\sum_{\gamma,\eta}W(\gamma,\eta)$，因为两正复端与两负复端有两种配对，各有内积乘积四。单链质量为 $G(a,b)/2$，合并得 (13)。

## 热力学极限和负协方差

沿 (2) 的尺度，在 (1) 下有
$$
 \limsup_{\rm vol}\mathbb P(I>T)\le C/T\qquad(T>0).                 \tag{14}
$$
先只计 $Q_L$ 内共访，由[单点重数 (5)](wirebubble.md)与独立性，期望上极限至多 $C\sum_{x\in Q_L}p_{ab}(x)^2\le C'$。该重数估计逐外端成立，由该文 (4) 的逐端变换和一访式即可。为从有限盒过渡到整个图，固定 $R$，$L>2R$。一条链出 $Q_L$ 须先碰到其内边界，周期边长充分大时也如此。由 (10) 和临界上界 $g(l)\le C/l$，出盒概率的上极限至多 $C L^{1-\alpha}/g(R)$，随 $L\to\infty$ 消失。先让图趋于全空间，再送 $L\to\infty$，即得 (14)，无需假设有限体积远尾的期望一致可积。

现在取 $r^\alpha g(r)$ 无界时的纪录 $R$。因 $g(R)\ge c R^{-\alpha}$，(1) 给 $k(R)/g(R)^2\le C R^{-48\delta}$。在 $I\le 8 N\delta\log R$ 且 $V\ge-16\delta\log R$ 时，(13) 右侧的被积函数至少 $R^{-32\delta}$。因此
$$
 \boxed{\quad
 \limsup_{\rm vol}\mathbb P(V\ge-16\delta\log R)
          \le C/\log R+C R^{-16\delta}.
 \quad}                                                              \tag{15}
$$
若 $\limsup\log X_R/\log R\ge3/2$，则 $r^\alpha g(r)$ 必无界，否则轴值和给 $X_R\le C R^{3-\alpha}$。

写 $e=ij$，$U_e=s_i\cdot s_j$，$d_e=-(\log t_i+\log t_j)/2$，$d_e'$ 对 $u$ 同样定义。令 $J_e(v,w)=J_e\exp(-v d_e-w d_e')$。矩形积分给
$$
 V=\int_0^1\!\int_0^1\left[
 \sum_e d_e d_e' J_e(v,w)\langle U_e\rangle_{v,w}
 +\sum_{e,l}d_e d_l' J_e(v,w)J_l(v,w)
            \operatorname{Cov}_{v,w}(U_e,U_l)\right]dv\,dw .
$$
第一和非负，故 (15) 要求第二和的积分以高概率至少负到 $-16\delta\log R$。XY 的 Ginibre 余弦不等式使每项协方差非负，而[反射下界](../os/reflection.md)保证 $\limsup\log X_R/\log R\ge3/2$，与 (15) 矛盾。任意严格超过 $3/2$ 的下极限指数都蕴含某个 (1)，故得到 (4)。

一般分量时，本页将快衰减的可能性限制为普通磁化率和的上增长指数严格小于 $3/2$，或上述具体的负协方差情形。尚未排除这两种情形。XY 下另由[三标记](threemark.md)已有荷二磁化率发散。即使对 XY，(4) 也容许 $k(r)=r^{-3+o(1)}$，并未证明荷二二点和有严格正增长指数。
