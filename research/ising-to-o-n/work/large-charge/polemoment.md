# 界面条件下的偶矩精度与相遇量的发散增益

三维最近邻零场铁磁 XY，$\beta=\beta_\chi$，先取自由边界热力学极限。假设[轴向磁谱](projectionlimit.md)在全部二进尺度上满足 $S(2R)/S(R)\to1$。沿[界面预测](interfaceprediction.md#尺度与半空间)选出的无穷列 $R=2^j$，使用[分离协方差判据](contactfree.md)的记号
$$
 z_u=e^{i\theta_u},\quad G(u)=\langle z_u\bar z_0\rangle,\quad
 K(u)=\langle z_u^2\bar z_0^2\rangle,\quad
 g(t)=G(te_1),\quad k(t)=K(te_1),\quad
 X_R=\sum_{Q_R}G,\quad Y_R=\sum_{Q_R}K,
$$
其中 $Q_R=[-R,R]^3\cap\mathbb Z^3$。设
$$
 w_i=2^{3i}k(2^i),\quad b^2=k(2R),\quad a_R=X_R/|Q_R|,\quad
 \alpha=w_j/Y_R,\qquad
 P_L=\sum_{u\in Q_L}
 \left(\frac{\langle(\sum_{v\in Q_L}z_v)^2\bar z_u^2\rangle}
 {\langle |\sum_{v\in Q_L}z_v|^2\rangle}\right)^2 .
$$
结论是
$$
 \boxed{\qquad
 \frac{P_{32R}\,Y_R}{w_j^2}\longrightarrow\infty .
 \qquad}                                                             \tag{1}
$$
事实上对每个固定非负非零的平面光滑测试 $f$，支于 $(-1,1)^2$，令
$$
 x=Re_1,\qquad M=\sum_{p\in\mathbb Z^2}\frac{f(p/R)}{R^2\sqrt{a_R}} z_{(0,p)} ,
$$
都有
$$
 \boxed{\quad
 \frac{\langle z_x^2\bar M^2\rangle}{b\sqrt\alpha}\longrightarrow\infty .
 \quad}                                                              \tag{2}
$$
由[同窗三点比较 (4)](shellcost.md#把固定端的访问换成同窗访问)，(2) 推出 (1)。与[先前的正常数下界](contactfree.md)相比，新步骤是把二阶条件估计提升到每个偶阶，随后利用带符号的概率极限。

## 归一化与条件矩

取独立双副本，$q_u=\cos(2\theta_u)$，$Q_u^*=q_u+q'_u$，因此 $\mathbb E Q_u^* Q_v^*=K(u-v)$。以 $\xi$ 记[第一坐标零面的振幅及奇偶记录](signcut.md#两套角和界面正表示)，右侧正概率平均记为 $\mathbb E_\xi$，记录按 $d\nu_N=Z^2d\lambda$ 取样。这里 $N$ 为对称自由盒半径。对右半盒只读这些 $Q_u^*$ 的测试 $D$，有
$$
 [D]=Z\mathbb E_\xi D,\qquad
 \|[D]\|^2=\int |\mathbb E_\xi D|^2 d\nu_N
 =\mathbb E_{\Lambda_N}^{\otimes2} D\,\vartheta D                         \tag{3}
$$
对实 $D$ 成立，$\vartheta$ 是第一坐标反射。以下所有范数估计先固定 $R$，取 $N\to\infty$ 后使用，等式右端取全空间极限。对物理测试把这种极限范数记成 $\|D\|_{\rm refl}$。

令 $B$ 为以 $e_1$ 为中心、最大范数半径 $1/128$ 的开立方体。对实 $h\in C_c^\infty(B)$ 写
$$
 A(h)=\frac1{\sqrt{R^3Y_R}}\sum_u h(u/R)Q_u^* .
$$
关键估计为每个固定整数 $m\ge1$ 都有
$$
 \left\| A(h)^{2m}-(2m-1)!!\left(\int h^2\right)^m\right\|_{\rm refl}
      = o(\sqrt\alpha).                                               \tag{4}
$$
对任意固定 $p\ge2$ 个支撑两两分离的实测试，还有
$$
 \left\|\prod_{i=1}^p A(h_i)\right\|_{\rm refl}\le C\alpha^{p/2}.       \tag{5}
$$
各常数可依赖固定次数、测试及其分离距离，均与 $R$ 无关。我们只使用[整盒荷二慢变化](whitenoise.md)中 $\alpha\to0$ 的结论，不从白噪声弱极限直接推断 (4)。由[选尺](interfaceprediction.md#尺度与半空间)还知 $Y_R=R^{o(1)}$、$w_j\to\infty$，故 $\alpha^{-1}=R^{o(1)}$，并有
$$
 w_i\le 2^{|i-j|/4}w_j,\quad
 R^3 b^2\asymp w_j,\quad
 k(d)\le C b^2(R/d)^{13/4}\quad(1\le d\le R).                          \tag{6}
$$

## 多点求和需要的两种代价

用[按普通二点选择辅助偶极](hardycharge.md)式 (1) 的权
$$
 J(d)=\frac{\sqrt{g(\lfloor d/2\rfloor)}}{X_d}
       \sum_{u=0}^d(1+u)^2\sqrt{g(u)k(\lfloor u/8\rfloor)} .
$$
对 $1\le d\le 10R$，记 $L(d)=\max_{d\le v\le 10R} J(v)$。在所取尺度，
$$
 \sum_{d\le10R}d^2 L(d)^2\le C Y_R,\qquad
 L(d)\le C b(R/d)^{13/8}.                                           \tag{7}
$$
为证第一式，$J(v)\le C J(u)$ 对 $v/2\le u\le v$ 成立，因为和式内两只相关均递减，且前因子随距离不增。按二进壳取上确界，其平方乘壳体积可用本壳及前一壳的加权平方和控制。将上确界延伸到所有更远壳时，把最大值平方换成各壳上界平方之和，交换求和后只多一个几何常数。再用该文式 (1) 与 $Y_{10R}\le C Y_R$。

全列平坦给 $g(v)\asymp X_v/v^3$ 及 $g(u)\le C(v/(1+u))^{9/8}g(v)$ 对 $0\le u\le v$，由 $X_s\asymp s^2 S(s)$、相邻二进比值与[轴向位置比较](projectionlimit.md#壳定标与局部紧性)得到。于是上述和式可用 (6) 逐项估计。两个平方根贡献的次幂和为 $9/16+13/8<3$，故整和至多为 $C v^3\sqrt{g(v)}\, b(R/v)^{13/8}$。这也包括有限个最小距离，由 $R^3b^2\to\infty$ 可吸收 $k(0)$。代回即证第二式。

任意一列至少两枚 $Q_u^*$ 标签，令 $d_i$ 为各自最近其它标签的最大范数距离，零距改为一。只要所有距离不超过 $10R$，有
$$
 \left|\mathbb E\prod_i Q_{u_i}^*\right|\le C\prod_i L(d_i).           \tag{8}
$$
把每枚分给一个副本并展开为双荷，在每份用上述多点权即可。单枚所在的副本均值为零，分副本后最近距离可能增大，正是取 $L$ 的原因。于是 (5) 由反射两边的全部位置都相隔至少 $cR$、(7) 和 (3) 立得。对同一侧允许任意位置 $u_i/R\in B$，每个标签在本侧都有更近的标签，故
$$
 \left\|\prod_i Q_{u_i}^*\right\|_{\rm refl}\le C\prod_i L(d_i)         \tag{9}
$$
其中距离只在本侧标号间计算。

## 只保留紧对

令
$$
 r=\lfloor R\alpha^{7/4}\rfloor,\qquad s=\lfloor R\alpha^{7/12}\rfloor .
$$
故 $1\ll r\ll s\ll R$。在 $A(h)^{2m}$ 中保留能配成 $m$ 对的项，每对距离至多 $r$，以标签编号较小者为锚点，任两锚点的第一坐标相隔至少 $s$。证明其余项的反射范数为 $o(\sqrt\alpha)$。满足要求的配对唯一，因为每对中两点必然互为唯一最近的其它标签，即使同点也如此。

在 (9) 中令每个标签指向最近的其它标签，几何距离相同按被指向标签编号最小者破平局。每个分支恰有一个二环。事实上沿环各边长不增，较长环只能所有边长相同，破平局规则在这种环上不可能自洽。对每张图放宽选择限制，保留指向边的权。权核为
$$
 H(u,v)=\frac{L(1\vee|u-v|_\infty)}{\sqrt{R^3Y_R}},\qquad u/R,v/R\in B .
$$
由 (7)，
$$
 \sum_{u,v}H(u,v)^2\le C,\qquad
 \sup_u\sum_v H(u,v)^2\le C R^{-3},\qquad
 \sup_u\sum_v H(u,v)\le C\sqrt\alpha .
$$
若有树枝，树边总数为正偶数。逐叶求和再求二环，得到 $O(\alpha)$。只含二环时，有一对长于 $r$ 的贡献至多为
$$
 C Y_R^{-1}\sum_{d>r}^{10R}d^2 L(d)^2
 \le C\alpha(R/r)^{1/4}=O(\alpha^{9/16}).
$$
有两个锚点的第一坐标间距小于 $s$ 时，先求各锚点的伴点，贡献至多 $Cs/R=O(\alpha^{7/12})$。图的数目只依赖 $m$，以上都可忽略。最后在保留项中把伴点上的 $h$ 换成锚点的 $h$。由光滑性、(9) 与二环求和，误差 $O(r/R)$。可将 $h$ 在窗外延零，因支撑紧含于 $B$，充分大时所有新伴点仍在 $RB$。

## 居中紧对的误差

现在对每个固定配对求和，各锚点权仅为 $h(u/R)^2$，各自的位移独立取遍 $|v|_\infty\le r$。故可将每对 $Q_u^*Q_{u+v}^*$ 换为
$$
 K(v)+D_v(u),\qquad
 D_v(u)=|\mathcal C|^{-1}\sum_{\pi\in\mathcal C}
     (Q_u^*Q_{u+\pi v}^*-K(v)),
$$
$\mathcal C$ 为整个立方群。若全取常数，所得为
$$
 (Y_r/Y_R)^m\left[\left(\int h^2\right)^m+O(s/R+1/R)\right].
$$
由 $K(v)\le k(|v|_\infty)$ 与 (6)，
$0\le 1-Y_r/Y_R\le C\alpha(R/r)^{1/4}=O(\alpha^{9/16})$。共有 $(2m-1)!!$ 个配对，故这些项给出 (4) 中的常数及可忽略的误差。

考虑至少一对取 $D_v$ 的项。取反射范数平方，左右各有至少一个居中对。把其中第一坐标最小的居中锚点 $u$ 单独隔出来。所有未居中的对已是常数，不占支撑。其余居中锚点的第一坐标比 $u_1$ 至少大 $s$，因为反射两侧间距也大于 $s$。在 $u_1+\lfloor s/3\rfloor$ 处用反射 Cauchy–Schwarz。对单独这一对，令 $d=1\vee |v|_\infty$，[分离协方差界 (1) 与 (8)](contactfree.md)给出反射范数至多
$$
 C k(\lfloor d/8\rfloor)\sqrt{(d/s)\log(e s/d)}.                       \tag{10}
$$
当 $v=0$ 时对有界居中单点直接用该文 (1)。对其余居中对，放回各自的两点乘积减常数，再作镜像。每对距其他对及镜像均远大于对内距离，故 (8) 给这一侧的反射范数至多为所有其余居中对的
$$
 C_m\prod_i\big[L(d_i)^2+k(\lfloor d_i/8\rfloor)\big] ,
$$
这里 $d_i$ 是各对的内部距离，最低取一。每个因子对位移求和后为 $O(Y_R)$。原来已取常数的对也满足这一点。

给定最左对的标签，取绝对值后放宽锚点限制，每个锚点求和至多付 $C R^3$。故整项的反射范数平方至多为
$$
 \begin{aligned}
 \frac C{Y_R}\sum_{d=1}^{r} d^2 k(\lfloor d/8\rfloor)
                       \sqrt{(d/s)\log(e s/d)}
 &\le C\alpha(R/r)^{1/4}\sqrt{(r/s)\log(e s/r)}\\
 &\le C\alpha^{1+7/48}\sqrt{\log(e/\alpha)}=o(\alpha).
 \end{aligned}
$$
第一步按 (6) 作二进壳求和，靠近零的壳有四分之一次幂的几何衰减。最左对只有有限种选择，故有居中对的所有项反射范数均为 $o(\sqrt\alpha)$。这就证明 (4)。

## 两个界面权

用[分离协方差判据末节](contactfree.md#从条件上界到相遇下界)中的
$$
 t=b^{-1}\mathbb E_\xi Q_x^*,\quad
 U=b^{-1}[q'_x-q_x],\quad P=|M'|^2-|M|^2,\quad
 P_*=\operatorname{Re}((M')^2-M^2),\quad
 H=\frac{\mathcal M_P U}{Z},\qquad H_*=\frac{\mathcal M_{P_*} U}{Z}
$$
在 $Z=0$ 处比值取零。这里 $\mathcal M$ 表示界面上相乘后在符号 Walsh 基中读出。由该文的正性及 (12)，
$$
 |H|\le H_*,\qquad
 \liminf_R\liminf_N\int tH\,d\nu_N>0 .
$$
对右侧只读 $Q^*$ 的有界实测试 $D$，Parseval 给
$$
 \int H_*\mathbb E_\xi D\,d\nu_N=
 b^{-1}\mathbb E_{\Lambda_N}^{\otimes2}
       [(q'_{-x}-q_{-x})P_* D],                                       \tag{11}
$$
$H,P$ 亦然。由 (3) 在 $Z=0$ 处 $[D]=0$，因此没有漏项。用常数一得到
$$
 \mu_R:=\lim_N\int H_* d\nu_N=b^{-1}\langle z_x^2\bar M^2\rangle.
$$
同时转两物理副本 $\pi/2$，可见 $H_*$ 加权的 $Q^*$ 分布关于整体反号对称，$H$ 加权的带符号分布关于整体反号反对称。

还需 $\limsup_N\|H_*\|_2\le C$。将平方范数用 $\|\mathcal M_{P_*}U\|^2$ 上界，展开成两枚双荷和四枚平面磁腿的物理矩，再除以 $b^2$。每个双荷同其余点距离至少 $R$，由[多点权](hardycharge.md)及 (7) 各付 $C b$。每个普通腿若到最近其它普通腿的距离截在 $[1,R]$ 后为 $d$，则其权至多 $C\sqrt{a_R}(R/d)^{9/16}$，由同一多点权及全列平坦得出。对四个平面位置平均，这四只奇异因子的乘积有一致界。确实按最近标签图逐叶求和，二环时幂次 $9/8<2$ 仍可积。每腿的 $\sqrt{a_R}$ 被磁窗定标抵消。这证明所需二范数上界，也适用于 $H$。

取一个固定非负 $h\in C_c^\infty(B)$，积分为一，支撑在 $e_1$ 的充分小邻域。[小窗替换 (10)](contactfree.md#界面条件二阶矩的波动)及上述二范数界给
$$
 \liminf_N\int H\mathbb E_\xi A(h)\,d\nu_N\ge c\sqrt\alpha            \tag{12}
$$
对充分大的所选半径成立。这里 $b\sqrt{R^3/Y_R}\asymp\sqrt\alpha$，离散权的总量取 Riemann 极限。另一方面，[该文 (13) 及其后估计](contactfree.md#从条件上界到相遇下界)给 $\mu_R\ge c\sqrt\alpha$。

## 有界密度与一阶高斯混沌

反设沿子列 $\mu_R\le C\sqrt\alpha$。对右侧的读数 $A(\cdot)$，以 $H_* /\mu_R$ 和 $H/\mu_R$ 加权并先按 (11) 取自由极限，所得概率律和带符号律记成 $\mathsf P_R,\mathsf D_R$。有 $|\mathsf D_R|\le \mathsf P_R$，对称性与反对称性如上。由 (3)、(4) 与 Cauchy–Schwarz，对每个固定实测试 $g\in C_c^\infty(B)$，
$$
 \mathsf P_R[A(g)^{2m}]\longrightarrow(2m-1)!!\left(\int g^2\right)^m .
$$
奇阶矩为零。故在任意有限组测试上，$\mathsf P_R$ 趋于实高斯白噪声 $\mathcal W$，且全部固定阶矩一致可积。对 $p\ge2$ 个支撑两两分离的测试，由 (5) 得
$$
 \left|\mathsf D_R\left[\prod_i A(g_i)\right]\right|
 \le C\alpha^{(p-1)/2}\longrightarrow0 .                              \tag{13}
$$

为明确取极限，只需选一个可数测试族，含 (12) 的 $h$、每个有理小立方内的一族稠密光滑紧支测试及其有理线性组合。沿进一步子列令正测度 $\mathsf P_R\pm\mathsf D_R$ 的全部有限维分布收敛，可由 $2\mathsf P_R$ 支配和对角抽取得到。极限之半和是白噪声律。极限之半差写成 $F\,d\mathcal W$，则 $|F|\le1$，且 $F$ 均值为零。检验多项式可由上述矩界截断后取极限。

白噪声下，两两分离的 $p$ 个测试的普通乘积即 Wick 乘积。其线性张成在第 $p$ 阶高斯混沌中稠密。确实在 $L^2(B^p)$ 中，多点对角集合为零测，互不相交有理小立方中测试的张量积可逼近对角集合外的函数，随后对称化即可。由 (13)，$F$ 与全部 $p\ge2$ 阶混沌正交。再由高斯正交分解，$F$ 只能属于一阶混沌。非零一阶读数是非退化高斯变量，不可能有界，故 $F=0$。这与 (12) 除以 $\mu_R$ 后的严格正下界矛盾，证明 (2)。

式 (1) 仍允许 $P_{32R}=o(w_j)$，因为 $w_j/Y_R\to0$。目前没有把这项发散增益提升成对 $P_{32R}/w_j$ 的正下界，因而尚未排除平坦分支。
