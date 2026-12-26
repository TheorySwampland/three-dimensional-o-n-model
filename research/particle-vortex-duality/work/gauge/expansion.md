# 从末层局部权到粗面四阶截断量

**研究推导，待复核。** 本页把 GG 固定版本用于单个面四阶下界的局部输入改用于一组面。先在有限环面证明一个双向误差式。只取至二次小参数阶，允许所用面间的粗格步数增长到 $\ell^2/100$。推导不使用无符号展开等于原模型，也不假设可以对无穷体积的微扰级数逐项积分。

## 命题

取[共同反项](family.md)及[末层的输入](coarse.md#末层的输入)，$\kappa,d$ 固定，$E_0=e^{-\ell}$，$\epsilon=d/5^N$，$P=\ell^4$，$M$ 为末层边长，$\mathcal V=M^3$。仍以 $H$ 记末层 Hessian，$C=H^{-1}$。记 $U$ 为[经典能量 `Eu`](hessian.md#所用驻定性)，$U_k=D^k U(0)$。在粗面上取实系数 $w$，支于至多四个面，直径不超过 $\ell^2/100$，$\|w\|_1\le4$，写
$$
X_w=\langle w,5^{-N/2}\mathcal Q_N\mathfrak f\rangle,\quad
a=D^*w,\quad v=Ca,\quad q=a^\mathsf T C a,\quad b=U_3(v,v,\cdot).
$$
足够大 $\ell$ 下，在每个 $N\ge1$、每个充分大的可容许环面有
$$
\boxed{\begin{aligned}
\mathbb E X_w^2&=q+O(E_0^2),\\
\kappa_4(X_w)&=3 b^\mathsf T C b-U_4(v,v,v,v)
                   +O(E_0^3(1+\ell)^K).
\end{aligned}} \tag{1}
$$
$K$ 为固定有限常数，误差常数可依赖 $\kappa,d$。各主项及下面使用的 $U_3(v,v,v)=0$ 由[加源经典驻点](classical.md#消去粗标签)计算。特别地，每个主项不依赖于 $w$ 的整体粗格平移，该计算不依赖本页的概率论论证。对 (1) 作极化可读出混合矩，四枚面可以有重合。

## 附加的已有输入

除[末层比较](coarse.md)已经取得的 `IntUAt`、`BulkW`、$H$ 的谱上下界和 $C$ 的矩阵元指数衰减外，使用以下同一证明版本的输入。下面各个 `TPre` 条件都只使用其中类的结论，按[选择次序](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperExpG.lean#L122-L132)逐级对固定有限份门槛取交，在选择 $\ell$ 之前取完共同类及 $d$，不改变任意层族的顺序。

1. [`HEntT`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGCpl.lean#L29-L42) 给 $|H_{ij}|\le C_1\exp[-c_1 d(i,j)]$，其中 $d(i,j)$ 表示两个标签的所属格点在环面上的距离。
2. [`L3T` 的声明](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGlow.lean#L269-L281)及[取得](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGLthree.lean#L13-L16)。在 $z$ 的半径 $r_A=\lfloor\ell^2\rfloor$ 内没有分量站点 $W$ 的族中，固定半径 $r_I=\lfloor\ell^2/4\rfloor$ 外所有标签及其余变量。内标签条件密度在 $[-P,P]$ 盒中，除常因子及 $e^{\pm e^{-20\ell}}$ 内的变动外，为
   $$
   \exp[-x^\mathsf T Hx/2-V(x)],\qquad
   V(x)=U(x)-x^\mathsf T Hx/2+R(x).
   $$
   其中 $R$ 是[`GW` 的实部和减 `Glg` 的实部和](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGFiv.lean#L94-L110)。这里用的是各族密度的绝对值，固定后的外标签均在窗口内，固定因子为零时整纤维可略。见[内变量的保留、权分解及窗口](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGCore.lean#L1038-L1154)。对归一条件期望而言，两向密度比至多 $e^{2e^{-20\ell}}$。
3. [`FamT`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGFiv.lean#L27-L45)及[取得](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGLfive.lean#L199-L282)。按[`FamB`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGAna.lean#L91-L96)，$U,R$ 的逐站项是半径 $c/E_0$ 的复上确界范数球中全纯函数的实部。将一处标签归零时，第 $z$ 项改变量至多 $C_1 E_0^{-2}e^{-c_1 d(z,i)}$ 和 $C_1 e^{-c_1 d(z,i)}$，这里按所属格点同时将四个标签归零。因而对每个固定 $1\le k\le5$，在 $|x_i|\le P$ 有
   $$
   |\partial_{i_1}\cdots\partial_{i_k}U(x)|\le
   C_k E_0^{k-2}e^{-c_k\operatorname{diam}\{i_j\}},\qquad
   |\partial_{i_1}\cdots\partial_{i_k}R(x)|\le
   C_k E_0^k e^{-c_k\operatorname{diam}\{i_j\}} . \tag{2}
   $$
   实际对每个站项任取所微分的一个位置减去相应归零项，所求导数不变，然后用 Cauchy 估计。在距 $z$ 最远的所用位置取差，衰减因子同时供对 $z$ 求和和付出直径权。由[真空值和驻定性](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGSev.lean#L2609-L2628)，$U_1=0,\ U_2=H$。

## 双向比较

在真实粗键上取主值面角除以 $E_0$，模超过 $4P$ 时改为零，记作 $\widehat F_p$。令 $w_z$ 为 $w$ 的平移，对 $j=2,4$ 取
$$
S=\sum_z \langle w_z,\widehat F\rangle^j,\qquad \lambda=\exp(-\ell^2/2) .
$$
在[按族的密度](coarse.md#末层的输入)上取绝对值，分别乘 $e^{\pm\lambda S}$ 再归一，记为 $\nu_\pm$。这里在各族用对应粗键值代入 $S$。有
$$
\nu_- S-C_2\mathcal V\lambda\le \mathbb E_{\rm true}S
\le \nu_+ S+C_2\mathcal V\lambda,\qquad
\nu_\pm |W|\le C_2\mathcal V\lambda(1+\ell)^{16}.
\tag{3}
$$
确实，写 $Z_{\rm abs}$ 为未倾斜的绝对值总质量，$Z$ 为真配分。[`BulkW`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGlow.lean#L41-L51) 取 $W_{\rm par}=e^{\ell^2}$，同时给出
$$
0\le\log(Z_{\rm abs}/Z)\le C_2\mathcal V\lambda^2,\qquad
\log\mathbb E_{\rm abs}e^{\gamma|W|/8}\le C_2\mathcal V\lambda^2
$$
其中 $\gamma$ 为[末层的指数](coarse.md#末层的输入)。第一式使用比较真配分与空族、绝对值配分与空族两次。对 $s=\pm\lambda$，先在真实正律用 Jensen，再用 `IntUAt` 及绝对值，最后用对数矩母函数的凸性，
$$
s\mathbb E_{\rm true} S
\le \log(Z_{\rm abs}/Z)+\log\mathbb E_{\rm abs}e^{sS}
\le C_2\mathcal V\lambda^2+s\nu_{\operatorname{sgn}s}S .
$$
又 $|S|\le C\mathcal V(1+\ell)^{16}$，故在任一倾斜律下对 $|W|$ 用上面的指数矩界只多付 $2\lambda\sup|S|$。得 (3)。

因此在 $\nu_\pm$ 下对所有平移取平均，仅需考虑 $r_A$ 内无 $W$ 的中心 $z$。其余中心的期望比例至多 $C(1+\ell)^6\nu_\pm|W|/\mathcal V$。对所留中心，改变内标签时至多 $C(1+\ell)^6$ 项 $S$ 的和项会变，每项至多 $C(1+\ell)^{16}$。倾斜引入的对数密度变动为 $O(\lambda(1+\ell)^{22})$。所测四个面都在内盒深处，测量等于未经截断的 $\langle a_z,x\rangle^j$，因为 $4P E_0<\pi$。由 `L3T`，接下来只要以一致精度估计内盒的未倾斜条件律
$$
d\mu_I\propto e^{-x^\mathsf T Hx/2-V(x)}\,dx_I,\qquad |x_i|\le P .
$$
固定外部标签任意，$I$ 是 $r_I$ 内的标签集。

## 内盒的分部积分

为省记号，$O_*(E_0^k)$ 表示 $O(E_0^k(1+\ell)^{K'})$，$K'$ 为可变的固定有限数。由 (2) 及 Taylor 展开，
$$
\begin{aligned}
W_1(x)&=DR(0)x+\tfrac16 U_3(x,x,x),\\
W_2(x)&=\tfrac12 D^2R(0)(x,x)+\tfrac1{24}U_4(x,x,x,x),\\
\partial_i V(x)&=\partial_i W_1(x)+\partial_i W_2(x)+O_*(E_0^3).
\end{aligned} \tag{4}
$$
余项逐坐标一致，因为 (2) 的其余指标绝对可和，$P$ 只按 $\ell$ 的多项式增长。特别有 $\max|\partial_iV|=O_*(E_0)$。

先控制距 $z$ 不超过 $3r_I/4$ 的单个位置 $j$ 的尾。取 $w_i'=e^{-\delta d(i,j)}$，$\delta>0$ 固定充分小，$Q=\sum_{i\in I}(w_i'x_i)^2$，$S_0=\sum_{i\in I}(w_i')^2\le C$. 记 $U_{\rm box}=x^\mathsf T Hx/2+V$。则有
$$
\sum_{i\in I}(w_i')^2 x_i\partial_i U_{\rm box}\ge c Q-1 .
$$
内盒二次型经权共轭的改变量由指数衰减和 Schur 行和至多 $C\delta$，取其小于原正下界的一半。外部交叉项的系数向量 $(w_i'\sum_{k\notin I}H_{ik}x_k)_{i\in I}$ 的范数至多 $C P e^{-c' r_I}$，将内点分为距 $j$ 小于和大于 $r_I/8$ 即得。$V$ 项用逐坐标界及 $S_0$ 吸收。对向量场 $((w'_i)^2 x_i Q^k)_{i\in I}$ 在矩形盒作分部积分，边界项外法向非负，得
$$
c\,\mu_I Q^{k+1}\le (S_0+2k+1)\mu_I Q^k .
$$
取 $k$ 与 $P^2$ 成充分小的固定比例，用 Markov 即得 $\mu_I(|x_j|\ge P/2)\le C e^{-c P^2}$。

对 $i$ 距 $z$ 至多 $r_I/2$、$f$ 为任意固定次数的单项式，可在 $3r_I/4$ 半径内每个坐标 $x_j$ 作分部积分，先乘一维截断，$|x_j|\le P/2$ 时为一，$|x_j|\ge 3P/4$ 时为零。撤截断及其导数所付至多固定多项式乘 $e^{-cP^2}$，用到了 $H$ 的有界行和。将所得等式乘 $C_{ij}$ 求和，超出 $3r_I/4$ 的项按指数尾补齐，得到
$$
\mu_I(x_i f)=\sum_j C_{ij}\mu_I\left[\partial_j f-f\partial_j W_1-f\partial_j W_2\right]+O_*(E_0^3).
\tag{5}
$$
这里所有标签都参加右端多项式求值，外标签只代入其固定值。补齐后可用 $CH=1$ 消去高斯部分。所有求和用的常数均不依赖环面大小。

## 有限阶递推

引入纯形式变量 $u$，只保留 $u^0,u^1,u^2$。对全环面高斯 $G\sim\mathcal N(0,C)$ 定义
$$
\mathcal M_u(f)=
\frac{\mathbb E[f(G)\exp(-uW_1(G)-u^2W_2(G))]}
{\mathbb E[\exp(-uW_1(G)-u^2W_2(G))]}\pmod{u^3}.
$$
指数与比值均按有限阶形式运算，写 $[\cdot]_{u=1}$ 为截断后系数求和。则对所有位置在 $r_I/8$ 内、固定次至多四的单项式 $f$，有
$$
\mu_I f=[\mathcal M_u(f)]_{u=1}+O_*(E_0^3).
\tag{6}
$$

这里给出体积一致性的细节。高斯分部积分给 (5) 的形式版本，其中 $W_j$ 项乘 $u^j$ 且无误差。求 $u^b$ 系数时，第一项使单项式次数降二，第二、第三项使 $b$ 降一或二，最多把次数增一或二。其系数表关于新指标的绝对和至多 $C E_0^j$，并有离原指标的指数尾，来自 (2) 及 $C$ 的衰减。因此迭代至 $f=1$ 所得各系数对任意固定次数一致为 $O(E_0^b)$，起始值 $\mathcal M_u(1)=1$。这种算法不需要单独界定体积广延的 $\mathbb E W_j$。

对 $\mu_I$ 用相同的有限递推，累计次数为三或以上的分支用 $|x_i|\le P$ 及刚才的系数绝对和，总代价 $O_*(E_0^3)$。原单项式次数至多四，累计次数不足三时，单项式次数至多六，带 $W_j$ 的步数至多二，不带 $W_j$ 的步数至多三。每步丢弃距被消去的原指标大于 $r_I/32$ 的新指标，代价至多 $O((1+\ell)^{K'}e^{-c r_I})$，形式递推同样可丢弃。因此保留项的被消去指标始终在 $r_I/2$ 内，(5) 可反复应用。两种递推的保留项一致，得 (6)。

## 读取四次系数

省掉平移下标，以 $a=D^*w,\ v=Ca$。对形式矩用高斯平移，
$$
\mathcal M_u(e^{t a^\mathsf T G-t^2 q/2})
=\frac{\mathbb E\exp[-uW_1(G+tv)-u^2 W_2(G+tv)]}
{\mathbb E\exp[-uW_1(G)-u^2 W_2(G)]}
\pmod{u^3}.
$$
只用 $t$ 在零处的有限阶导数。$W_1$ 为奇多项式，因此二阶矩的 $u^1$ 项为零，二阶矩为 $q+O(E_0^2)$。由[经典能量加源](classical.md#消去粗标签)得 $U_3(v,v,v)=0$，故 $W_1(G+tv)$ 的 $t$ 次数至多二，二次项是 $b^\mathsf T G/2$。右端的 $t^4$ 项只来自 $u^2(W_1^2/2-W_2)$，乘 $4!$ 后正是
$$
u^2(3 b^\mathsf T Cb-U_4(v,v,v,v)).
$$
所以在内盒，$\mu_I[(a^\mathsf T x)^4-6q(a^\mathsf T x)^2+3q^2]$ 为 (1) 第二行的右端。上述估计与 (3) 分别用于二阶和四阶，主项对整体平移不变，因而给真实截断面读数的相同估计。

最后，[主值面角与真曲率的耦合](coarse.md#回到真曲率)对每面失效概率 $O(e^{-8\ell})$。单面 $X$ 的系数平方和至多一，由[面平均公式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNtForm.lean#L125-L136)的三维乘积权求和，或逐层 Young 不等式得出。故由[真实高斯支配](source.md#极限和全阶界)，超过 $4P$ 的概率至多 $2e^{-8P^2}$，读数的八阶矩也一致有界。对四个面取并集并用 Cauchy–Schwarz，改回真曲率所付至多 $O_*(E_0^4)$。真曲率均值零，减去 $3(\mathbb E X_w^2-q)^2=O(E_0^4)$ 即是 (1) 所需截断量。

## 六枚粗面

同一推导给六枚相对直径 $\le\ell^2/100$ 的粗面
$$
|\operatorname{cum}(X_{p_1},\ldots,X_{p_6})|\le C E_0^3(1+\ell)^K .
\tag{7}
$$
具体地，六面表取 $\|w\|_1\le6$，在 (3) 再取 $j=6$，所有截断多项式的上界改为 $C(1+\ell)^{24}$，与 $\lambda$ 相乘仍超出任何固定的 $E_0$ 次幂精度。递推 (6) 从六次单项式开始，累计次数小于三的节点上单项式次数至多八，不带 $W_j$ 的步数至多四。其余常数选择不变，最后改回真曲率用十二阶矩。上节高斯平移后 $W_1(G+tv)$ 关于 $t$ 的次数至多二，$W_2(G+tv)$ 至多四，所以 $u^0,u^1,u^2$ 中均无 $t^6$。由 (3) 和 (6) 逐阶比较真实矩 $m_j$ 得
$$
m_6-15q m_4+45q^2 m_2-15q^3=O_*(E_0^3).
$$
由于 $m_2=q+O(E_0^2),\ m_4=3q^2+O(E_0^2)$，把左端的 $q$ 换成 $m_2$ 的差为 $O(E_0^4)$，得到 $\kappa_6(X_w)$ 的界。极化即得 (7)，由矩收敛同样适用于 $Y=J/c_e$ 的连续粗面读数。
