# 双窗零点谱的远尾与最短路流

取有限零场铁磁 XY 图，或无限局部有限铁磁图的自由穷竭极限。设 $f,g$ 是有限支撑非负权，$U=G_{fg}=\langle z_f\bar z_g\rangle>0$。令
$$
 M_n=\langle z_f^n\bar z_g^n\rangle,\qquad
 H(t)=\sum_{n\ge0}\frac{M_n}{(n!)^2 U^n}t^n
     =\prod_{k\ge1}(1+\lambda_k t),\quad
 \lambda_1\ge\lambda_2\ge\cdots>0 .
$$
[匹配谱](../spectrum.md)在有限克隆截断给出最后的乘积。原 XY 的各阶系数可取截断和自由图极限。有限谱归一化后总和为一，因此按大小排序的收敛子列给出 $\exp(at)\prod(1+\lambda_k t)$，$a=1-\sum\lambda_k\ge0$。事实上序号大于 $m$ 的平方和至多 $1/m$，对乘积尾部取对数时二次余项趋零。因 $M_n\le(\|f\|_1\|g\|_1)^n$，在正实轴有 $\log H(t)=O(\sqrt t)$，故 $a=0$。下文还会得到 $H$ 的无穷多根。

设正边图上两窗支撑 $F,B$ 的最短距离为 $d$，允许 $d=0$。记
$$
 h(x)=\min\{\operatorname{dist}(F,x),d\}.
$$
只保留从层 $h$ 到层 $h+1$ 的有向边集合 $E_+$，权为 $w_{xy}=J_{xy}/2$。这是有限图，哪怕原图无限。称 $a,b,p$ 合格，若 $a,b$ 为 $F,B$ 上的概率向量，$p\ge0$ 是 $E_+$ 上的边流，净出量为 $a-b$。这样的流正是最短路上的单位输运，且 $\sum p_e=d$。在 $d=0$ 时要求 $a=b$。设
$$
 \log L=\max_{a,b,p}
 \left[\sum_{x\in F}a_x\log(f_x/a_x)
 +\sum_{y\in B}b_y\log(g_y/b_y)
 +\sum_{e\in E_+}p_e\log(w_e/p_e)\right].
 \tag{1}
$$
零权项取零。可行集非空紧，故 $0<L<\infty$。

**结论。** 固定图和两窗，记 $q=d+2$。则
$$
 \boxed{\begin{aligned}
 \lim_{n\to\infty}\big((n!)^d M_n\big)^{1/n}&=L,\\
 \lim_{k\to\infty}k^q\lambda_k
 &=\frac LU\left(\frac{q\sin(\pi/q)}{\pi}\right)^q .
 \end{aligned}}                                                        \tag{2}
$$
这是对高序号的结论。特别地，图距离每多一步，远尾多衰减一个整数幂。除 $U$ 外，主项全部由最短路子图和窗决定。$d=0$ 时 $L=(\sum_x\sqrt{f_xg_x})^2$。若仅有一条最短路 $\gamma$，则 $L=f_{\gamma(0)}g_{\gamma(d)}\prod_{e\in\gamma}w_e$。本页未将图和窗同时变化时的起始序号控制成统一量。

## 高荷的上下界

下界使用非负箭头展开。取一个最大化流，按最短路分解为概率混合。对每个 $n$ 把各路概率乘 $n$ 后作整数舍入，保持总数 $n$，所得归一化端点和边流记为 $a',b',p'$。可使它们趋向所选流。在两窗的 $n$ 次乘积内选端点重数 $na',nb'$。在所有 $E_+$ 物理边上只放相应的 $np'_e$ 支顺向箭头，其余边求和为删边真空配分。后者与原真空配分比至少为 $\exp(-\sum_{e\in E_+}J_e)$，一致于含有所选有限邻域的自由图。故
$$
 M_n\ge e^{-\sum_{E_+}J_e}
 \frac{n!\prod f_x^{na'_x}}{\prod(na'_x)!}
 \frac{n!\prod g_y^{nb'_y}}{\prod(nb'_y)!}
 \prod_{e\in E_+}\frac{w_e^{np'_e}}{(np'_e)!}.
$$
当 $d=0$ 不必指定边。乘 $(n!)^d$ 后取对数除以 $n$，由 Stirling 公式得到 (1) 的下界。

上界取任意有限支撑实函数 $v$，对流上每支 $x\to y$ 的箭头乘
$$
 n^{h(y)-h(x)}e^{v(y)-v(x)} .
$$
由净出量约束，所有 $n$ 对起终点贡献固定的 $n^{nd}$，以及终点的 $e^v$ 与起点的 $e^{-v}$。因此用新的箭头权读取 $M_n$ 时窗权改为 $f e^v,g e^{-v}$，并在外面乘 $n^{-nd}$。对新的角积分取模，只有 $E_+$ 的顺向权给出线性于 $n$ 的指数。其他修改都局限于有限条边，反向项有界。以同一无偏移的真空归一，得到
$$
 M_n\le n^{-nd}\left(\sum f_xe^{v_x}\sum g_ye^{-v_y}\right)^n
 \exp\!\left(n\sum_{xy\in E_+}w_{xy}e^{v_y-v_x}+O_v(1)\right).
$$
所有常数在穷竭中一致。故上极限的对数至多为
$$
 \inf_v\left[\log\sum f_xe^{v_x}+\log\sum g_ye^{-v_y}
       +\sum_{xy\in E_+}w_{xy}e^{v_y-v_x}-d\right].                    \tag{3}
$$

核对 (3) 等于 $\log L$。两个对数各是端点概率熵加上线性项的上确界，而
$w e^u=\sup_{p\ge0}p(1+\log(w/p)+u)$。因此方括号可写成
$$
 \sup_{a,b,p}\bigl\{\mathcal H(a,b,p)+\sum_e p_e-d+
           v\cdot(a-b-\operatorname{div}p)\bigr\}
$$
其中 $\mathcal H$ 是 (1) 方括号，$a,b$ 仍是概率，$p$ 只要求非负。只需在 $F,B,E_+$ 的端点上优化 $v$。先限于 $\|v\|_\infty\le K$，由有限维凸凹极小极大定理交换次序。这里 $v$ 域紧，关于 $v$ 仿射，另一侧连续凹。也可先将 $p$ 限于包含 $w_e e^{2K}$ 的充分大盒。交换后线性项给出 $-K\|a-b-\operatorname{div}p\|_1$。因 $-p\log p$ 在无穷远压过一次项，交换后的最大化向量一致有界。取 $K\to\infty$ 的聚点，约束必须满足，否则目标趋于负无穷。约束成立时 $\sum p_e=d$，故极值正是 (1)。证明了 (2) 第一式。

## 由系数到逐根渐近

写 $C=L/U$，$\alpha=1/q$。由已证第一式，
$$
 H(t)=\sum_{n\ge0}\frac{(Ct)^n e^{o(n)}}{(n!)^q}
 \quad\Longrightarrow\quad
 \log H(t)\sim q(Ct)^\alpha\qquad(t\to+\infty).
$$
确实对任意 $\epsilon>0$ 可在两侧给 $C$ 乘 $e^{\pm\epsilon}$，另用一个常数因子处理有限个小项。对没有误差项的级数，令 $s=(Ct)^\alpha$，各项为 $(s^n/n!)^q$，总和至多 $e^{qs}$，只留 $n=\lfloor s\rfloor$ 给相同对数主项。

函数 $u\mapsto\log H(e^u)$ 凸，故用固定步长 $\delta$ 的左右差分夹住导数，先令 $u\to\infty$，再令 $\delta\downarrow0$，得
$$
 D(t):=tH'(t)/H(t)=\sum_k \frac{t}{t+r_k}
        \sim (Ct)^\alpha,\qquad r_k=1/\lambda_k .
 \tag{4}
$$
从而有无穷多个根。为给出逐根常数，以下直接证明所需的计数极限。令
$$
 \nu_t=t^{-\alpha}\sum_k\delta_{r_k/t}.
$$
因为 $\#\{r_k\le y\}\le2D(y)\le C_1 y^\alpha$ 对所有 $y>0$ 成立（小 $y$ 用 $\sum\lambda_k=1$），有 $\nu_t([0,x])\le C_1 x^\alpha$。故任意趋向无穷的序列上可取局部弱收敛子列。二进壳估计使 $\int_{x>A}(1+x)^{-1}d\nu_t\le C' A^{\alpha-1}$，$A\ge1$。于是 (4) 蕴含每个极限测度 $\nu$ 满足
$$
 \int_0^\infty \frac{b}{b+x}\,d\nu(x)= C^\alpha b^\alpha\qquad(b>0).
$$
该式唯一确定 $\nu$。事实上将 $(1+x)^{-1}d\nu$ 推到 $u=1/(1+x)\in[0,1]$，得到有限测度。在 $b=1$ 的邻域展开 $1/(1+(b-1)u)$，确定该测度的全部矩，故由多项式稠密性唯一。用 Euler 积分直接核对
$$
 d\nu(x)=C^\alpha\frac{\sin(\pi\alpha)}{\pi}x^{\alpha-1}dx .
$$
因此在无质量的边界点 $1$ 取计数，得
$$
 \#\{r_k\le t\}\sim
 C^\alpha\frac{\sin(\pi\alpha)}{\pi\alpha}t^\alpha .
$$
单调反演给出 (2) 第二式，重数已按标签计入。

## 分隔层给出的非渐近上界

设原图有 $m$ 级连续的分隔区。精确定义为两两不交的非空点组 $A_0,\ldots,A_m$，$F\subset A_0,B\subset A_m$。其余点每个连通分量只接触一个组，或只接触两个相邻组，直接组间边也只连接相邻组。以下先在有限图上使用。将各组分别锁到一个角，去掉常数因子，记第 $j$ 和第 $j+1$ 组间的角核为 $F_j$，其 Fourier 系数为 $c_{j,n}$，相对曲率为 $T_j$，$0\le j<m$。

令 $N(f)^2=G_{ff}$、$\rho=U/(N(f)N(g))$。有
$$
 \boxed{\quad
 \lambda_n\le
 \frac{1}{\rho(n!)^{1/n}}
 \min\left(1,\frac{\|f\|_1\|g\|_1}{N(f)N(g)(n!)^{1/n}}\right)
 \prod_{j=0}^{m-1}\min\left(1,\frac{2T_j}{(n!)^{1/n}}\right).
 \quad}                                                                 \tag{5}
$$
确实，在[多组角的收缩式 (3)](../shape.md#每个谐波上的收缩)用两端 $z_f^n,\bar z_g^n$，所有中间组取常数一。锁角后的相邻角差独立，故有
$$
 M_n\le
 \min\{n!N(f)^n N(g)^n,\|f\|_1^n\|g\|_1^n\}
 \prod_{j=0}^{m-1}\frac{c_{j,n}}{c_{j,0}}.
$$
第一项的界来自 Cauchy–Schwarz 和复 Wick。用[净荷阶乘界](../shape.md#净荷的阶乘代价)及
$\lambda_n^n\le\prod_{k=1}^n\lambda_k\le e_n(\lambda)=M_n/((n!)^2U^n)$，即得 (5)。

特别地，取单组间隙、相对曲率 $T$，不看窗的一范数，有
$$
 \lambda_n\le\frac{2e^2 T}{\rho n^2},\qquad
 \sum_{k>n}\lambda_k\le\frac{2e^2 T}{\rho n}.
$$
在距离 $d\ge1$ 时取 $A_j=\{x:h(x)=j\}$，每个 $T_j$ 仅为相邻层边强之和。保留一范数界即得到与 (2) 同幂的有限序号上界。对无限图，最后一层可在各自由盒中取，所有相邻层边强之和在充分大盒中都已固定。更一般的分隔只要有一致的有限图曲率界，同样能取极限。这些估计控制谱尾，尚未给出随磁窗和间距一同增大时首若干谱权的统一正下界。

## 多层亏损下界

这里用 $\delta=1-M_2/(2U^2)=\sum_k\lambda_k^2$ 表示四阶缺口，以区别于图距离。任取非空的层指标子集 $J\subset\{0,\ldots,m-1\}$，$l=|J|$，有
$$
 \boxed{\qquad
 \delta\ge\frac{(\rho/e)^{1/l}}{4e\,(\prod_{j\in J} T_j)^{1/l}} .
 \qquad}                                                               \tag{6}
$$
由上节的角差乘积和[无重复谱下界](../shape.md#从高荷回到四阶)，取 $n=\lfloor1/\delta\rfloor$ 得
$$
 \frac\rho e\le
 \rho\left(\frac{M_n}{n! U^n}\right)^{1/n}
 \le\prod_{j=0}^{m-1}\min\{1,2e T_j/n\}
 \le (4e\delta)^l\prod_{j\in J}T_j .
$$
这也说明 $\sum_j(\log(1/(4e\delta T_j)))_+\le\log(e/\rho)$。特别在相关系数很小时，可以用多个彼此分开的曲率读数来减轻 $\rho$ 的损失。

在三维最近邻临界 XY 自由态，设 $F\subset Q_s$，$B\subset Q_{C R}\setminus Q_R$，其中 $C>1$ 固定，$1\le s\le R$。取 $r_j=8^js$，取任意 $m\ge1$ 满足 $8^m s\le R$。分隔组依次为 $Q_s$、各中间的 $\ell^\infty$ 半径 $r_j$ 的格点球面及 $Q_{r_m}$ 外部。每级相邻组间的曲率至多 $6\mathcal T_{r_j}$，因为内组在半径 $r_j$ 以内，外组在半径 $4r_j$ 以外，应用[环带六面比较](../../os/vector/twist.md#把三维环带压到一个标准柱体)。先在大自由盒使用该比较再送极限。由[临界二点下界](../../infrared/sharpness/extension.md)及 $N(f)N(g)\le\|f\|_1\|g\|_1$，有 $\rho\ge c_C R^{-2}$。于是
$$
 \delta\ge c_C R^{-2/m}
 \left(\prod_{j=0}^{m-1}\mathcal T_{8^js}\right)^{-1/m}
 \ge c'_C s^{-1}\exp\!\left(-\frac{2\log R}{m}
                              -\frac{m-1}{2}\log8\right).
 \tag{7}
$$
最后用裸梯度界 $\mathcal T_r\le C_\beta r$。例如固定任意 $0<\gamma<1$，当 $s\le R^\gamma$ 时，可取 $m$ 为 $2\sqrt{\log R/\log8}$ 附近的正整数，对充分大的 $R$ 得
$$
 \boxed{\quad
 \delta\ge c_C s^{-1}\exp(-2\sqrt{\log 8\,\log R}).
 \quad}
$$
这里利用的是多层条件角的独立性和最小幂次的优化。该结论适于两窗尺度悬殊的情形，不能把同一 $m$ 选择推广到 $s\asymp R$。

## 消去远窗距离

上面的次幂损失还可只用小窗半径。固定 $0<\gamma<1$，现允许 $B$ 为 $Q_R$ 外任意有限集，$s\le R^\gamma$。则
$$
 \boxed{\qquad
 \delta\ge c_\gamma s^{-1}\exp(-2\sqrt{\log 8\,\log s}).
 \qquad}                                                               \tag{8}
$$

取最后一组为半径 $b=8^m s$ 的格点球面，不再把外部点全部接线。条件在该球面自旋上，将 $z_g^n$ 换成外区的条件期望。这是球面上荷为 $n$ 的函数。由[全对齐比较](../../continuity/order.md)及[非中心 Wick 式 (3)](seam.md#正场下的非中心-wick-上界)，其模至多为 $W^n$，$W$ 是该球面全固定角零时的 $z_g$ 均值。确实去掉固定球面后外侧只受非负实场，全部 $n$ 个插入同号。内侧仍用 $z_f^n$。对中间各组用上一节的乘积角收缩，得
$$
 M_n\le \sqrt{n!}\,N(f)^n W^n
             \prod_{j=0}^{m-1}\frac{(2T_j)^n}{n!}.
$$
可先取大自由盒后取极限。用 $n=\lfloor1/\delta\rfloor$ 及 $D_n=M_n/(n!U^n)\ge e^{-n}$，即使舍去 $1/\sqrt{n!}$ 仍有
$$
 (4e\delta)^m\prod_j T_j\ge U/(e N(f)W).                              \tag{9}
$$

只需 $b\le R^{(1+\gamma)/2}$ 且 $R$ 充分大。由[外区的首次越界估计](../../infrared/scale.md#首次越界与临界下界)，将球面收缩为公共点，保留其余外区点，得到
$$
 W\le C\sum_{y\in B}g_y
     \sum_{x:\,|x|_\infty=b+1} G_{xy}.
$$
这里 $g_y$ 是第二窗权。右侧已将外区自由二点放大到全格。对任意这样的 $x,y$ 及 $a\in Q_s$，有 $G_{xy}\le C_\gamma G_{ay}$。这里无需轴向倍增。记 $r=|y|_\infty$。对于距 $y$ 至多 $C_{\gamma,N} b$ 的位移 $v$，沿任一坐标的 $N$ 阶单位差分满足
$$
 |\Delta_i^N G(0,v)|\le C_N r^{-N}.
$$
沿 $y$ 的最大轴读正转移，留出的时间至少 $r/2$，法向差分用 $(1-e^{-E})^N$，横向差分用[联合谱锥](../../ward/flux/cone.md)的 $|e^{ip_i}-1|^N\le C_N E^N$，与 $e^{-rE/2}$ 合并即得。对两个位移的坐标绝对值逐个替换。减小位移只能增大相关；要估计减小一步长 $h\le 2b$ 后的新值，可从原位、再向外 $h,2h,\ldots,(N-1)h$ 的 $N$ 个值作有限差分外推。这些值都不超过原位，误差至多 $C_N(h/r)^N$，因为步长 $h$ 的差分是 $h$ 个单位差分之和。取 $N(1-\gamma)/2>2$，误差由临界各向下界 $c r^{-2}$ 吸收。实际操作时先以坐标反射统一正负，所有位移仍有同一根轴的长度至少 $r/2$，从而差分估计可逐步使用。这就证明了所需比较。

故 $W\le C_\gamma b^2 U/\|f\|_1$。由 (9)、$N(f)\le\|f\|_1$ 及前面的裸梯度界，
$$
 \delta\ge c_\gamma b^{-2/m}s^{-1}8^{-(m-1)/2}.
$$
取 $m$ 为 $2\sqrt{\log s/\log 8}$ 附近的正整数，$b$ 满足所需限制，因为 $s\le R^\gamma$。$R$ 有界时 $s$ 也有界，可用[单对角四点界](../../dimer-hit/rigidity.md#有限图上的严格下界)给出的 $\delta\ge c/|F|$ 处理。这里 XY 点积核为单分量核的两倍，旋转对称给 $M_2=8\langle X_fX_gY_fY_g\rangle$，故该页的归一化双窗缺口正是 $\delta$。代入 $b=8^ms$ 即得 (8)。
