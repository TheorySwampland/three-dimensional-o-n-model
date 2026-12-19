# 相邻电荷的跨层切换与切缝响应

在有限连通横截面 $B$ 上用[传递核](../lee/spectrum.md)，横向边界自由，轴向边的耦合为 $\beta>0$，同一横向边在各层的耦合相同，允许各边不同。记 $K$ 为端层内部各计半权的传递核，$\lambda_p$ 为荷 $p$ 扇区的最大特征值，$\psi_p$ 为非负 Fourier 系数的单位首特征向量。取
$$
 E_p=\log(\lambda_0/\lambda_p),\qquad d_p=E_p-E_{p-1},\qquad
 a_p(x)=\langle\psi_p,z_x\psi_{p-1}\rangle,\qquad z_x=e^{i\omega_x}.
$$
这里 $p\ge1$，内积对第二项线性。首向量的严格正 Fourier 系数给出 $0<a_p(x)\le1$。由[荷凸性](../lee/spectrum.md)有 $0<d_1\le d_2\le\cdots$；该处证明只需各层相同、铁磁和截面连通。

## 结论

对非负横截面权 $f$ 写 $A=\sum_x f_x z_x$、$c_p(f)=\sum_x f_x a_p(x)$，
$$
 g_f(t)=\langle A\psi_0,(K/\lambda_0)^t A\psi_0\rangle .
$$
任给整数 $P\ge1$，置 $m=\lceil200P\log(2P)\rceil$。对任何满足 $2mLd_P\le1$ 的正整数 $L$，有
$$
 \boxed{\displaystyle
 \max_{1\le p\le P}c_p(f)^2\le 8e\sum_{j=1}^{2m}g_f(jL).}                  \tag{1}
$$
右边没有同层接触项。该界只用传递正性、铁磁性和 Lee–Yang 交错。

现在取题设三维柱 $B=B_R=[-4R,4R]^2\cap\mathbb Z^2$，轴向耦合 $\beta_\chi$，横向耦合不超过 $\beta_\chi$。常数与 $R,P$ 及这些横向耦合一致。对任意格点 $x$ 和长度至多 $C_0 r$ 的任意横向坐标线段 $D$，$r\ge1$，有
$$
\begin{aligned}
 \max_{1\le p\le P}a_p(x)^2
 &\le C P\log^2(2P)\,d_P,\\
 \max_{1\le p\le P}\sum_{x\in D}a_p(x)^2
 &\le C m r d_P\big[1+\log_+(1/(r d_P))\big].
\end{aligned}                                                               \tag{2}
$$
第二个常数可依赖 $C_0$，$\log_+ b=\max(0,\log b)$。例如若 $R d_P\le C_1$，整条横缝旁的平方和至多 $C(C_1)P\log(2P)$。仅用[同层局域矩](moment.md)和临界核在一维线段上的行和会得到 $O(P\log(2R))$。

在每一层沿同一条直缝把横跨该缝的至多 $8R+1$ 条边强度一起变为 $J$，其余边不动。只要 $0<J\le\beta_\chi$ 时截面连通，就有
$$
 \boxed{\displaystyle
 \left|\log\frac{d_p(J')}{d_p(J)}\right|
 \le C p\log^2(2p)\,R |J'-J| \qquad(1\le p\le P).}                         \tag{3}
$$
允许 $J$ 或 $J'$ 取零，按连续性解释。若 $R d_P$ 有界，缝改动在该参数点的导数还满足 $|\partial_J d_p|\le C P\log(2P)$。这些结论先固定截面求无限时间谱，无需先取大电荷极限。

## 两种配对的差

对 $p\ge0$、$t\ge0$ 整数，定义
$$
 C_p^+(t;x,y)=\langle z_y\psi_p,(K/\lambda_p)^t z_x\psi_p\rangle,\qquad
 C_p^-(t;x,y)=\langle \bar z_y\psi_p,(K/\lambda_p)^t\bar z_x\psi_p\rangle .
$$
所有矩阵元均为非负实数。下面证明同时适用于两种方向的估计
$$
 \boxed{\displaystyle
 |C_p^\pm(t;x,y)-C_{p-1}^\pm(t;x,y)|
 \le e^{\mp t d_p}a_p(x)a_p(y).}                                          \tag{4}
$$

取 $[-N,N]\times B$，$N>t$，端点 $u=(-N,o)$、$v=(N,o)$，$o\in B$。时间较早的标点为 $X=(0,x)$，较晚的标点为 $Y=(t,y)$。先让 $X$ 带正号、$Y$ 带负号。令 $Z_k(N)$ 为两端插入 $z_u^k\bar z_v^k$ 的未归一化积分。取红、蓝两份，分别为 $p,p-1$，公共分母为 $Z_p(N) Z_{p-1}(N)$。在红份加插入 $z_X\bar z_Y$ 和在蓝份加同一插入的两种分子，经上述归一化并令 $N\to\infty$，给出 (4) 左边的两个矩阵元。若两标点重合，左边为零，可直接略过。

逐边展开两种方向的指数级数，约定箭头 $i\to j$ 的角因子为 $\bar z_i z_j$，故箭头净出量等于插入荷。将两份流的边副本合并并均匀编号。记原方向为 $A_0$，把蓝份反向后的方向为 $D_0$。给定每条边的副本数 $n_e$，每对合格方向的权都是 $\prod_e (J_e/2)^{n_e}/n_e!$，因为两方向相同者属红，反向者属蓝。下文以点名代表该点的单位荷。两种分子中 $A_0$ 的净出量都为 $(2p-1)(u-v)+X-Y$，$D_0$ 的净出量分别为
$$
 u-v+X-Y,\qquad u-v-X+Y .
$$
在 $D_0$ 的四个标点各加一条外腿使其平衡，在各点均匀配对入出半边。配对因子只依赖总度数和外腿数。所有下述反转都保留 $A_0$、编号、无向配对及外腿位置，只反转 $D_0$ 一条开迹连同两端外腿，因此保权。闭圈不变。

* 若 $X,Y$ 配成一条开迹，反转这条迹即把红插入的这一类和蓝插入的这一类双射，故它们相消。
* 余下的红插入类配为 $u\to Y,X\to v$，反转 $X\to v$；余下的蓝插入类配为 $u\to X,Y\to v$，反转 $Y\to v$。两者恰好给出净出量 $u+v-X-Y$ 下两种互斥的端头配对。由 $v$ 出发的迹的终点确定逆操作。

所以归一化后两者之差的绝对值，至多为最后两类之和。还原红蓝流并求掉配对，最后两份的荷为
$$
 p u-(p-1)v-Y,\qquad (p-1)u-p v+X .
$$
对应的两个分子因子为
$$
 \langle z_o^{p-1},K^{N-t}\bar z_y K^{N+t}z_o^p\rangle,\qquad
 \langle z_o^p,K^N z_x K^N z_o^{p-1}\rangle .
$$
各扇区取首特征投影，端向量的重叠与 $Z_p(N)Z_{p-1}(N)$ 完全抵消，剩下 $(\lambda_p/\lambda_{p-1})^t a_p(y)a_p(x)$。若先插负荷，则将正负标点的时间互换，剩下的比值倒转，证得 (4)。这里用了[相邻电荷开迹](../lee/line.md)的两套方向，但保留了两个标点的配对差。

顺便得到一个谱推论。对 $z_x\psi_{p-1}$ 在第 $p$ 扇区的谱测度，去掉 $\psi_p$ 投影后，能量相对于 $E_p$ 至少为 $d_{p+1}-d_p$。事实上
$$
 0\le C_{p-1}^+(t;x,x)-e^{-t d_p}a_p(x)^2
 \le C_p^+(t;x,x)\le e^{-t d_{p+1}} .
$$
对非负剩余谱测度令 $t\to\infty$ 即得。这个结论只约束该向量看得到的谱。

## 交替的单边源

直接递推 (4) 给出的逐点常数会随荷指数增长。为得到 (1)，令 $p$ 取到 $c=\max_{1\le k\le P} c_k(f)$，不妨 $c>0$，写 $d=d_p$。在荷 $k$ 扇区定义
$$
 T=e^{d(k-p)}K/\lambda_p .
$$
由凸性，$T$ 是正自伴压缩，且在 $\psi_p,\psi_{p-1}$ 上均为恒等。令 $s\ge0$，
$$
 B_s=T^{L/2}e^{s\bar A}T^{L/2},\qquad
 F_p(s)=\langle\psi_p,(B_s^* B_s)^m\psi_p\rangle .
$$
半整数幂只在算子乘积中使用，合并后相邻源间均为整数 $L$ 步。由正算子的谱 Jensen 不等式及 $B_s\psi_p$ 在荷 $p,p-1$ 两个首向量上的投影，
$$
 F_p(s)\ge\|B_s\psi_p\|^{2m}\ge(1+s^2 c^2)^m.                            \tag{5}
$$

把 $T$ 的总荷因子移到各个源。令 $t_j=jL$，$0\le j<2m$，按从早到晚，在偶数 $j$ 加 $s e^{d t_j}\bar A$，奇数 $j$ 加 $s e^{-d t_j} A$，各取指数。剩下的传递为 $K/\lambda_p$。确实两端都是荷 $p$，每个单项的荷跳跃 $\delta_j$ 总和为零，中间各段的因子恰为 $\exp(-d\sum_j t_j\delta_j)$。保留这些源和 $d$，把两端改成 $\psi_0$、传递改成 $K/\lambda_0$，记所得为 $F_0(s)$。置 $V_k=[s^2] F_k(s)$，$k=0,p$。

这里需要[零点交错](moment.md)的单边源版本
$$
 F_p(s)\le e^{s^2 V_0}(1+s^2 V_p/p)^p .                                   \tag{6}
$$
为核对适用性，先把这 $2m$ 个时刻置于有限柱内，两端延长并用 $z_u^k\bar z_v^k$，除以无中间源时的积分。单点 Bessel 截断后，各正、负源变量都是 $s$ 的非负实倍数，允许某一侧的系数为零。按上述交错证明，逐次作端点偏导 $\partial_{a_u},\partial_{b_v}$，每一步的比为右半平面实部非负的奇有理函数，零变量由向右平移取极限处理。平衡性仍给偶、奇交替，两个符号的源各有正权点，连通性保证充分大截断的所需常数项或一次项为正。因此按降序列出的因子 $1+y_{k,i}s^2$ 满足 $y_{p,p+i}\le y_{0,i}$。前 $p$ 个因子的乘积至多 $(1+s^2 V_p/p)^p$，其余至多 $e^{s^2 V_0}$，因为 $V_k=\sum_i y_{k,i}$ 在多项式阶段成立。先去截断，再在固定截面和固定源位置下让两端趋远，即得 (6)。这个步骤没有把多层带荷积分看成概率。

二阶系数只涉及一正一负源。每一对时刻的权至多 $e$，同层不可能配对，所以
$$
 V_0\le 2e m\sum_{j=1}^{2m}g_f(jL).
$$
对这 $m^2$ 对时刻逐一用 (4)，从 $k=1$ 望远镜求和到 $p$。因 $|t_i-t_j|d_k\le1$，得到
$$
 V_p\le V_0+ e^2 m^2 p c^2 .
$$
在 (5)、(6) 取 $s=1/c$。若 $V_0/c^2\le m/4$，则
$$
 m\log2\le m/4+P\log(1+m/4+e^2m^2)<m\log2,
$$
最后一步用 $m\ge100$、$\log(1+m/4+e^2m^2)\le3\log m$ 和 $\log m\le10\log(2P)$。矛盾给出 $c^2\le4V_0/m$，即 (1)。

## 临界估计和缝的微分

只在此处使用 $\beta_\chi$。由自由边界 Ginibre 增边及[临界红外界](../infrared/scale.md)，
$$
 g_f(t)\le C\sum_{x,y\in B_R}\frac{f_x f_y}{1+t+|x-y|_\infty}.
$$
若 $2md_P\le1$，取 $L=\lfloor(2md_P)^{-1}\rfloor$，有 $1/(4md_P)\le L\le1/(2md_P)$。令 $f$ 是单点指示，(1) 给 $C\log(2m)/L$。若 $f$ 支撑在线段 $D$，按行和估计算子范数，有
$$
 \sum_{j=1}^{2m}g_f(jL)
 \le C\|f\|_2^2 \sum_{j=1}^{2m} \log(1+C r/(jL))
 \le C\|f\|_2^2\,\frac rL [1+\log_+(mL/r)] .
$$
末步对 $j\le r/L$ 用递减函数从零起的积分，对剩余项用调和和。令 $f=a_p\mathbf1_D$ 并约去一份平方和，得 (2)。若 $2md_P>1$，则直接用 $a_p(x)\le1$ 和 $|D|\le C r$ 即可。

令 $F$ 为一层内随 $J$ 同步变化的缝边。对首特征值求导，两侧半权相加给
$$
 \partial_J\log\lambda_p=\sum_{\{x,y\}\in F} C_p^+(0;x,y).
$$
这是简单特征值微分公式，余弦的两个方向给出同一实数。故由 (4)
$$
 |\partial_J d_p|\le\sum_{\{x,y\}\in F}a_p(x)a_p(y).
$$
取 (2) 第一式的 $P=p$，除以 $d_p$ 后积分即得 (3)。第二式与两侧线段上的 Cauchy–Schwarz 给出 $R d_P$ 有界时的导数界。断开后的核仍在算子范数下连续，各扇区的范数也连续，(3) 的下侧保证固定 $R,p$ 时极限的 $d_p$ 严格为正。

由此，若某列有 $R E_q\le C q$ 对 $1\le q\le q_*$ 同时成立，取 $2P\le q_*$，则 $d_P\le E_{2P}/P\le2C/R$，可直接在同一列应用 (2)。对每个固定 $p$，(3) 允许强度改动 $O(1/R)$ 而相邻能隙只变常数倍。完整切开要改动固定量级的耦合，(3) 在该区间会损失随 $R$ 指数增长的因子。尚缺对整段插值的控制，未由此得到大电荷超线性。
