# 单副本反对称磁腿与任意分量的相遇下界

沿用[荷二张量矩](tensorhardy.md)的模型、选态与记号。取三维最近邻零场铁磁 $O(N)$，任意固定整数 $N\ge2$，周期磁化率端点 $\beta_*$ 的平移不变态，XY 也可取 $\beta_\chi$ 自由态。令 $z=X+\mathrm iY=s^1+\mathrm i s^2$，
$$
 G(x)=\langle z_x\bar z_0\rangle,\quad K(x)=\langle z_x^2\bar z_0^2\rangle,\quad
 H_{uv}(x)=\langle z_x^2\bar z_u\bar z_v\rangle,\qquad g(r)=G(re_1),\quad k(r)=K(re_1).
$$
这里 $X,Y$ 无下标表示分量，带格点下标时表示其位置。记 $Q_R=[-R,R]^3\cap\mathbb Z^3$，$X_R^{\rm sum}=\sum_{Q_R}G$。取 $R=2^j$，
$$
 a=X_R^{\rm sum}/|Q_R|,\quad b=\sqrt{k(R)},\quad w_i=2^{3i}k(2^i).
$$
固定 $0<\rho\le2,\ 0<\sigma<\rho/4,\ C_0\ge1$，只考虑
$$
 X_l^{\rm sum}/X_R^{\rm sum}\le C_0(l/R)^\rho\quad(1\le l\le R),\qquad
 w_i\le C_0 2^{\sigma(j-i)} w_j\quad(0\le i\le j).                    \tag{1}
$$
没有大于 $R$ 的尺度假设。定义
$$
 M=\frac{\sum_{u\in Q_R} z_u}{\langle|\sum_{u\in Q_R} z_u|^2\rangle^{1/2}},
 \qquad P_R=\sum_{x\in Q_R}\langle z_x^2\bar M^2\rangle^2 .
$$

## 结论

在 $Q_R$ 内取四个小立方盒，中心分别为
$$
 x_0=3Re_1/4,\qquad y_0=-3Re_1/4,\qquad
 u_0=(3/4-\epsilon)Re_1,\qquad v_0=Re_1/4 ,
$$
各取最大范数半径 $\lfloor\delta R\rfloor$，中心取整。以下横线为 $x,y,u,v$ 在对应盒内独立均匀平均。记 $G_{xy}=G(x-y)$，其余类似。置
$$
 F_{uv}=\langle z_x\bar z_y z_u\bar z_v\rangle,\quad
 W_{uv}=G_{xy}G_{uv}+G_{xv}G_{uy},\qquad
 J_{uv}=\langle z_x^2\bar z_y^2 z_u\bar z_v\rangle.
$$
式中 $vu$ 表示对换两根普通磁腿的符号。存在固定 $0<\delta<\epsilon/20<1/160$ 和 $c>0$，使一切充分大且满足 (1) 的 $R$ 有
$$
 \boxed{\quad
 \frac{|\overline{(F_{vu}-F_{uv})-(W_{vu}-W_{uv})}|}{a^2}
                  +\frac{P_R}{R^3 k(R)}\ge c .
 \quad}                                                              \tag{2}
$$
常数只依赖模型与 (1)。第一项是四个分离磁窗的 Wick 误差。第二项有直接的开链意义。按[任意分量的一访公式 (1)](universalwire.md)，在两份独立球面配对图中各抽一条普通开链，两端等权取自 $Q_R$ 并按二点质量加权。则在 $Q_R$ 中共同访问的不同点数的期望，先在有限图计算再取热力学极限，恰为
$$
                    \frac{(N+2)^2}{4}\,P_R .                         \tag{3}
$$
确实，$\langle z_x^2\bar z_u\bar z_v\rangle=4\langle X_uY_v X_xY_x\rangle$，由共同内部旋转或正配对公式得到，而 $G_{uv}=2\langle X_u X_v\rangle$。式 (3) 对 $N=2$ 也成立。因而若沿所取尺度磁场趋于高斯，普通开链的相遇一阶矩至少是该荷二壳的固定倍数。没有把两条独立开链的相遇概率认作四阶亏损。

## 普通二点的交换项有固定大小

由[轴值和比较 (6)](tensorhardy.md)、(1) 及轴向对数凸，
$$
 g(t)\asymp a,\qquad k(t)\asymp b^2\qquad(c_1R\le t\le C_1R)
$$
对任意固定 $0<c_1<C_1<\infty$ 成立。普通轴值下界先用 (1) 删去小盒，再从一段轴值外推，见[单点预测 (2)](pointprediction.md)。临界态滑动红外还给 $X_{\lfloor hR\rfloor}^{\rm sum}\ge c h^2 X_R^{\rm sum}$，固定 $0<h<1/8$、$R$ 充分大。由 (1) 可取 $0<\epsilon<h/4$ 使 $X_{\lceil 2\epsilon R\rceil}^{\rm sum}\le c h^2 X_R^{\rm sum}/2$。外壳每点至多 $g(\lfloor2\epsilon R\rfloor)$，故
$$
 g(\lfloor2\epsilon R\rfloor)\ge c' a/h
$$
且 $c'$ 独立于 $h$。

还需把轴值传到小盒。对 $T=G,K$ 及相应的 $A=a,b^2$，位移在 $t e_1$ 附近，$t/R$ 在固定正紧区间内，横向和纵向总偏移至多 $\delta'R$，有
$$
       |T(t e_1+d)-T(t e_1)|\le C (|d|_1/R) A
       \qquad(|d|_1\le\delta'R).                                    \tag{4}
$$
取 $\delta'$ 充分小，常数允许依赖这个紧区间。沿 $e_1,e_1+e_2,e_1+e_3$ 把位移分成至多三段整步长，段上相对同一方向法面的正投影均至少 $c R$。如[三向反射](pointprediction.md#用面对角反射控制误差)，在法向投影的约四分之一处取镜面，留出 $m\asymp R$ 次法向正转移。两端反射平方范数至多 $C A$，因为镜像距离均与 $R$ 可比。单步差用 $\sup_{0\le\lambda\le1}\lambda^m(1-\lambda)\le C/R$，累加即证。

先取 $h$ 足够小，再取上述 $\epsilon$，最后缩小固定 $\delta$。在四个盒上由 (4) 有
$$
 G_{xy}\asymp a,\quad K_{xy}\asymp b^2,\qquad
 W_{vu}-W_{uv}=G_{xu}G_{vy}-G_{xv}G_{uy}\ge c_1 a^2.                 \tag{5}
$$
确实 $G_{xu}$ 可保证至少为 $c'a/(2h)$，而另三项在选择 $h$ 前已有固定倍率上下界。还可使 $K_{xy}/G_{xy}$ 相对于中心值的偏差小于任意预定的 $\eta>0$。

## 两个方向的六点比较

记 $\theta=(P_R/w_j)^{1/2}$。对一个双荷与两个普通端分别在不同指定盒中的任何三点，由[逐腿权 (2)、(11)](tensorhardy.md)有 $H_{uv}(x)\le C ab$，且
$$
 \overline{H_{uv}(x)}\le C ab\theta .                                \tag{6}
$$
后一式对任意三个不同的盒成立。由非负性把两个普通端和双荷端均放大到 $Q_R$，磁窗分母平方可比 $R^6a$，再对双荷端用 Cauchy–Schwarz 即得。也有 $F_{uv}\le C a^2,\ J_{uv}\le C ab^2$，均非负。

由[任意分量的带背景六点式 (2)](labelexchange.md)，
$$
 \left|\sqrt{G_{xy}J_{uv}}-\sqrt{K_{xy}F_{uv}}\right|
       \le\sqrt{H_{yv}(x)H_{xu}(y)} .
$$
乘回两根号的和再除以 $G_{xy}$，用 (5)、(6) 和 Cauchy–Schwarz 得
$$
 \left|\overline{J_{uv}}-\overline{(K_{xy}/G_{xy})F_{uv}}\right|
       \le C ab^2\theta .
$$
对 $vu$ 也成立。由 $F_{uv}\le C_\epsilon a^2$，先将上节的 $\eta$ 取充分小，保证更换中心系数的误差不超过 (5) 下界对应量的四分之一。于是若 (2) 第一项小于 $c_1/4$，则
$$
        \overline{J_{vu}-J_{uv}}\ge ab^2(c_2-C\theta).               \tag{7}
$$

## 只在一份自旋上变换符号

置
$$
 q=X^2-Y^2,\quad r=2XY,\qquad
 D_{uv}=Y_u X_v-X_u Y_v,\quad D^*_{uv}=Y_u X_v+X_u Y_v .
$$
内部共同旋转与实共轭给出
$$
 \langle q_y r_x D_{uv}\rangle=(J_{vu}-J_{uv})/4,\qquad
 \langle r_x D^*_{uv}\rangle=H_{uv}(x)/2 .                           \tag{8}
$$
例如 $D_{uv}=\Im(z_u\bar z_v)$，$q_y r_x$ 的总荷零部分为 $\Im(z_x^2\bar z_y^2)/2$。取反对称组合是为了在 (8) 第一式的零面右侧只出现具有非负符号系数的 $r_x$ 与一个可被 $D^*$ 支配的插入。$q_y$ 则完全由振幅决定。

取横向偶周期方格、轴向先无限长的圆柱。层权为层内边两侧各半、轴向边全权。转移 $K_0$ 为自伴正半定紧算子，因为跨层单点核 $e^{\beta s\cdot t}$ 展开成张量幂的正和，层内权仅在两边作相同乘法。连续严格正核给出单重最大特征值 $\lambda$ 和正单位首向量 $\psi$，从有限自由长度两端送到无穷得到该平稳柱态。对固定位置令横向周期趋无穷，任何聚点都是全平移、内部正交不变的 Gibbs 态，按[磁化长度分类](../continuity/sphere.md)即为所取态。XY 自由态也可用相同的分类，因为它是平移和内部旋转不变的。这里采用该研究稿的固定温度结论。

单点按 $N$ 个分量的绝对值和符号表示。先验为振幅律乘独立均匀符号，零分量可忽略。对全层符号作正交 Walsh 变换 $\mathcal W$，即用各符号子集的乘积为基，子集采用计数测度，连同振幅律记作 $\sigma_0$。变换后的
$$
 T=\mathcal W(K_0/\lambda)\mathcal W^{-1},\qquad Z=\mathcal W\psi
$$
分别有非负核和非负坐标。前者逐边展开指数即知，后者将 $K_0/\lambda$ 的高幂作用于常数一再取极限即可。令 $\nu=Z^2 d\sigma_0$。在 $Z>0$ 上令 $\mathcal P f=T(Zf)/Z$，得到平稳可逆正谱 Markov 链。确实 $TZ=Z$，正核使 $Z>0$ 的支撑和其补集之间无转移。振幅读数与 $\mathcal W$ 交换，故所有仅含 $q$ 的时间矩与物理柱态相同。

对右半柱的插入 $A$，以 $[A]$ 表示从远处的 $\psi$ 出发，按时间反序依次相乘并用归一化转移传播至零面后作 Walsh 变换所得向量。$[1]=Z$，对实插入有 $\langle[A],[B]\rangle=\langle A\,\vartheta B\rangle_{\rm cyl}$，$\vartheta$ 是零面反射。用横线平均有关的盒变量，置
$$
 Zt=b^{-1}\overline{[q_{\vartheta y}]},\qquad
 U=(ab)^{-1}\overline{[r_x D_{uv}]},\qquad H=U/Z\quad(Z>0).
$$
第一式成立因为 $q$ 是振幅读数，右边在 $Z=0$ 上为零。记 $\limsup_{\rm cyl}$ 为固定 $R$ 后对横向周期取上极限。下证
$$
 \limsup_{\rm cyl}\|t\|_{L^4(\nu)}\le C,\qquad
 \limsup_{\rm cyl}\|H\|_{L^2(\nu)}\le C,\qquad
 \limsup_{\rm cyl}\|H\|_{L^1(\nu)}\le C\theta .                        \tag{9}
$$

第一项用[四层预测](crossingfour.md)，输入恰为[荷二张量矩证明最后一节](tensorhardy.md#求和与预测)的四层和同层矩。它们全是物理矩。每层横向均匀概率权的二范数至多 $C_\delta/R$，传播时间在 $[R/2,R]$ 内，故得到所需界。这里补充一个极限细节。一般分量不假定有限柱的矩被全空间支配。固定 $R$ 和权时，四层引理的 $A(l)=Rb(R/l)^{1/2+\sigma/\rho}\|f\|_2$ 为给定的正数，$1\le l\le R$。同层四阶矩和每个固定 $l,u$ 的 $\|\mathcal P^l(q_f\mathcal P^u q_f)\|_2^2$ 收敛到所需的物理矩。引理中最大值仅取到 $R$，唯一用到无界 $u$ 的地方是对 $F_0$ 按几何权 $c_j$ 求和。可在该步先只取 $j\le J$，余下的和在最大值比 $M\ge1$ 时至多
$C_R\sum_{j>J}(R/(1+R))^j$，由各 $q_f$ 的固定无穷范数和分母最小值给出，独立于柱宽。先取 $J$ 使尾项小于该引理 (6) 下界的四分之一，再令柱宽充分大使有限多项均满足两倍常数的输入。若最大值在 $R$ 以前取得，几何权的尾只会更小。这样所得最终常数与 $R$ 无关。

第二项用 $\|U\|_{L^2(\sigma_0)}$。反射平方展开后有两枚双荷、四根普通腿，六个中心两两相距至少 $c_\delta R$。$r_x$ 是纯荷二分量，普通腿为 $z,\bar z$ 的线性组合。每个全空间项由[逐腿权](tensorhardy.md)至多 $C b^2a^2$。第三项逐层使用 Walsh 系数，$r_x,Y_uX_v,X_uY_v$ 的乘法矩阵全非负，故
$$
 |U|\le (ab)^{-1}\overline{[r_x D^*_{uv}]}
$$
逐坐标成立。乘 $Z$ 后积分，过柱宽极限，用 (8)、(6) 得第三项。由此
$$
 \frac{|\overline{J_{vu}-J_{uv}}|}{4ab^2}
   =\lim_{\rm cyl}\left|\int tH\,d\nu\right|
   \le C\theta^{1/2},
$$
其中使用 $\|H\|_{4/3}\le\|H\|_1^{1/2}\|H\|_2^{1/2}$。与 (7) 合并即得 (2)。

## 作为二点问题的用法

若磁场按窗方差归一后沿这些半径有高斯极限，(2) 的第一项趋零。具体地，盒指示可用光滑函数逼近，归一后的边界薄层方差由 $G\ge0$ 及 $X_{2R}^{\rm sum}\le C X_R^{\rm sum}$ 至多为常数乘相对体积。由[磁场指数矩](../continuity/endpoint.md#方差单位和场)也可在四范数逼近，故高斯 Wick 等式适用于这些盒。反之若沿满足 (1) 的无穷列 $P_R/w_j\to0$，这些固定分离窗的四阶累积量不消失。可改为固定光滑窗而保持正下界，因而任一收敛子列的磁场非高斯。所有窗之间有固定的时间间隙，这个检验不靠接触项。

## 两条独立开链的二阶矩

在 (3) 的两份图中，记 $I$ 为 $Q_R$ 中共同访问的不同点数，$P_*=(N+2)^2P_R/4$，$Y_R^{\rm sum}=\sum_{Q_R}K$。对任意固定整数 $m\ge2$，无需 (1)，有
$$
 \boxed{\quad
 \limsup_{\rm vol}\mathbb E I^2
 \le C_{N,m} Y_R^{\rm sum}\, |Q_R|^{1/m} P_*^{1-1/m} .
 \quad}                                                             \tag{10}
$$
这里 $\limsup_{\rm vol}$ 为固定 $R$ 后沿原态的有限图逼近。相对于[普通泡图估计](wirebubble.md)，用实际荷二和替换普通二点平方和，保留了近乎一次的 $P_*$。代价为任意小固定幂，在 $Y_R^{\rm sum}$ 与普通泡图的比值未给出时两界可取较小者。

证明沿用该文按行取权，给出极限细节。固定 $R$，取使左边达到上极限的子列，再令一条链在盒中是否访问各点的指示 $L_x$ 联合收敛，这一步是有限集合紧性。写 $p_x=\mathbb E L_x$，$T_{xy}=\mathbb E L_x L_y$，以下关于开链只用这组极限读数。令 $f=1_{Q_R}$，$M_f^\alpha=\sum f_i s_i^\alpha,\ S_f=\langle (M_f^1)^2\rangle$。由[一次换色标记 (4)](wirebubble.md#每个活跃点只插一对标签)，对任何非空点集 $A\subset Q_R$，
$$
 \mathbb E\prod_{x\in A}L_x\le
 \frac{C_N^{|A|}}{S_f}
 \bigg\langle M_f^1 M_f^{\alpha(|A|)}\prod_{x\in A}q'_x\bigg\rangle ,
 \qquad q'_x=X_xY_x,\quad
 \alpha(l)=\begin{cases}1&l\text{ 偶},\\2&l\text{ 奇}.\end{cases}
$$
原式以含重数次数乘指数作左边，支配这里的指示。右边为物理矩，先取有限图极限即得。对 $h\ge0$ 支在盒内，把 $(\sum h_x L_x)^m$ 按出现的不同点数 $l$ 分组，用 $L_x^k=L_x$ 且 $h_x^k\le h_x\|h\|_\infty^{k-1}$。各固定标号的坐标单项式矩均非负，故放松剩余 $l$ 个点的互异限制后有
$$
 \mathbb E(\sum h_x L_x)^m
 \le C_{N,m}\sum_{l=1}^m\frac{\|h\|_\infty^{m-l}}{S_f}
 \big\langle M_f^1 M_f^{\alpha(l)}(\sum h_x q'_x)^l\big\rangle
 \le C'_{N,m} (\sqrt{Y_R^{\rm sum}}\|h\|_2)^m .
$$
末步用 Cauchy–Schwarz、磁窗四阶界及[张量矩 (1)](tensorhardy.md)，因为 $2q'=\Im z^2$，且 $Y_R^{\rm sum}\ge K(0)>0$。

取 $h_y=T_{xy}$，则
$$
 \sum_y T_{xy}^2
 =\mathbb E L_x\sum_y h_y L_y
 \le C_{N,m} p_x^{1-1/m}\sqrt{Y_R^{\rm sum}}\,(\sum_y T_{xy}^2)^{1/2}.
$$
平方并求和，用两链独立及 $\sum p_x^2=P_*$ 得 (10)。由同窗项 $H_{xx}(x)=K(0)>0$ 和磁窗分母平方至多 $|Q_R|^2$，$P_*\ge c|Q_R|^{-3}$。所以对每个 $\eta>0$，有
$$
 \liminf_{\rm vol}\Pr(I>0)\ge c_{N,\eta} R^{-\eta} P_R/Y_R^{\rm sum}.
$$
结合 (2)，若分离窗的 Wick 误差趋零，右边可用 $c_{N,\eta} R^{-\eta} w_j/Y_R^{\rm sum}$ 代替。这里不能令 $\eta=0$，也还没有将这个概率转为磁场的四阶亏损下界。
