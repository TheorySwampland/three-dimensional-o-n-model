# 固定有限次分配后的真实热导数

研究推导，待复核。取 $N=k+2\ge3$，逆温度 $t$ 在正紧区间 $J=[t_0,T]$。本页给出一张局部随机记录，它和温度无关，取值有限，保留了两维活动自旋。任意同表下的真实边能之和与每个异点活动内积的条件协方差都有正下界，见 (2)。此外还有不同表之间的比较以及记录概率的单侧导数序。与[半格标签](label.md)相比，这里用到所有格点，但无须随温差细分。尚未把条件协方差的符号传到无条件。

## 每角只报一个整数

可取有限简单图，特别是三维偶周期立方盒，度及键权非负行和都以 $D$ 为界。记
$$
 U=\sum_{ij}J_{ij}s_i\cdot s_j,\qquad
 s_i=(\cos\alpha_i\,\omega_i,\ \sin\alpha_i\, e^{\mathrm i\phi_i}),
 \qquad z_i=\sin\alpha_i\, e^{\mathrm i\phi_i}.
$$
无向边只计一次，$0<\alpha_i<\pi/2$。保留圆周相位 $\phi_i$。对 $k=1$ 报出 $\omega_i=\pm1$，对 $k\ge2$ 用通常球坐标展开 $\omega_i\in S^{k-1}$，末角在 $(0,2\pi)$，其余角在 $(0,\pi)$。零测集上任意约定。所有 $\alpha$ 及展开 $\omega$ 用的角称为 $y_a$，每点 $k$ 个，角域为 $(0,A_a)$。单点均匀先验下各角独立，$\alpha$ 的密度正比于 $\sin\alpha\cos^{k-1}\alpha$，其它角密度正比于 $\sin^m y$ 或常数。记为 $f_a$。

令 $\Gamma$ 为这些角上的简单图。同一个位置或一条物理边两端的任意两个不同角相连。作以下条件独立的分配。

* 每个角自己试 $K$ 次，每次以概率 $y_a/(1+y_a)$ 得一分，否则零分。
* 每对 $ab\in\Gamma$ 分 $M$ 次，每次只发一分，按 $y_a:y_b$ 的比例随机分给两端之一。

只报每角的总得分 $b_a$，不区分来源。包括 $k=1$ 时另报的符号在内，整表记为 $q$。整数 $K,M$ 可以只依赖 $N,D,J$。于是每点的字母表有固定上界，所有可实现的表在几乎每一自旋配置下都有正条件概率，$k=1$ 时限于所报符号一致的配置。写 $q\le q'$ 指所有得分不减且所报符号不变。

## 比较

下面可预先指定足够小的 $\rho>0$，再选定 $K,M$。对 $\beta\le\theta$ 在 $J$，记 $\delta=\theta-\beta$。令 $\mu_t$ 为密度正比于 $e^{tU}$ 的真零场律，$\lambda_t$ 为其整表律。只取可实现表。

**一、角和有效键。** 若 $q\le q'$，则有两份条件律 $\mu_\beta(\,\cdot\mid q)$、$\mu_\theta(\,\cdot\mid q')$ 的耦合，使
$$
 y'_a\ge e^{-\rho\delta} y_a,\qquad
 r'_i\ge e^{-\rho\delta}r_i,\qquad
 \theta r'_i r'_j\ge e^{(1/T-2\rho)\delta}\beta r_i r_j ,
 \qquad r_i=\sin\alpha_i.                                            \tag{1}
$$
还允许在两份律中分别加场 $\sum_i h_i\Re z_i$、$\sum_i h_i'\Re z_i$，其中 $h_i'\ge e^{\rho\delta}h_i\ge0$。

**二、真零场的热导数。** 若 $i\ne l$，$F_{il}=\Re(z_i\bar z_l)$，有常数 $c>0$ 只依赖 $N,D,J$，使
$$
 \begin{split}
 \mu_\theta(F_{il}\mid q')&\ge e^{c\delta}\mu_\beta(F_{il}\mid q),\\
 \boxed{\qquad
 \operatorname{Cov}_{\mu_t}(F_{il},U\mid q)
         =\partial_t \mu_t(F_{il}\mid q)
         \ \ge c\,\mu_t(F_{il}\mid q)\ge0 .
 \qquad}                                                             \tag{2}
 \end{split}
$$
相连点对的右端严格为正。对任意 $h_i\ge0$，有
$$
  \mu_\theta(e^{e^{\rho\delta}\sum h_i\Re z_i}\mid q')
           \ge \mu_\beta(e^{\sum h_i\Re z_i}\mid q).
                                                                         \tag{3}
$$

**三、表的热评分。** 写 $|b|=\sum_a b_a$。在给定的符号类内，下列二者均随表得分逐点非降，
$$
 q\longmapsto e^{\rho\delta |b|}\frac{\lambda_\theta(q)}{\lambda_\beta(q)},
 \qquad
 q\longmapsto \mu_t(U\mid q)+\rho|b|.                               \tag{4}
$$
即使所报符号为空，此序也没有直接给出两次记录律的随机支配。

## 联合密度

给定角度后，得分表的条件概率为
$$
 c_b\prod_a y_a^{b_a}(1+y_a)^{-K}
             \prod_{ab\in\Gamma}(y_a+y_b)^{-M},\qquad
 c_b=[Y^b]\prod_a(1+Y_a)^K\prod_{ab\in\Gamma}(Y_a+Y_b)^M .
$$
记 $H(y)=\sum_{ij}J_{ij}\cos\alpha_i\cos\alpha_j\,\omega_i\cdot\omega_j$。积分掉相位后，角度和表的联合密度除与角度无关的常数外为
$$
  \prod_a f_a(y_a)y_a^{b_a}(1+y_a)^{-K}
       \prod_{ab\in\Gamma}(y_a+y_b)^{-M}
       e^{tH(y)} Z_{\rm circ}(t,y,h).                               \tag{5}
$$
$Z_{\rm circ}$ 是单位圆周的配分，耦合 $tJ_{ij}r_i r_j$，场 $h_i r_i$。所有分配因子合起来有界，上式可积。球坐标函数的一、二阶导数有界，$\Gamma$ 的度有界，故存在仅依赖 $N,D$ 的常数 $C$ 使
$$
 \sup_a\left(|H_a|+\sum_d |H_{ad}|\right)\le C,
 \qquad H_{ad}=0\quad (a\ne d,\ ad\notin\Gamma).
$$

用 $u_a=e^{\rho t}y_a$ 代替 $y_a$。在固定表下，设角密度的对数为 $L$。要证同一支撑内
$$
           L_{u_a u_d}\ge0\quad(a\ne d),\qquad
           L_{u_a t}\ge0 .                                         \tag{6}
$$
加场且 $\beta<\theta$ 时令 $e^{-\rho t}h_i(t)$ 沿途光滑非降，可以插值两个端值。同温时另沿固定温度增加场，下面的圆周项对此也有序。

* 略去圆周因子时，异角混合导数为 $e^{-2\rho t}(tH_{ad}+M/(y_a+y_d)^2)$，这里第二项只在 $ad\in\Gamma$ 时添加。因此固定 $M\ge TC(4\pi)^2$ 即可。
* 换元后，每个 $-M\log(y_a+y_d)$ 只多一个与角度无关的常数，$b_a\log y_a$ 也是如此。记 $g_a=\log f_a$。先验贡献 $-\rho e^{-\rho t}(y_a g_a'(y_a))'\ge0$，因为 $y\cot y$ 在 $(0,\pi)$ 递减，$-y\tan y$ 在 $(0,\pi/2)$ 递减。$-K\log(1+y_a)$ 贡献 $K\rho e^{-\rho t}/(1+y_a)^2$。$tH$ 的贡献为
  $$
     e^{-\rho t}\left((1-\rho t)H_a-\rho t\sum_d y_d H_{ad}\right).
  $$
  选定 $\rho>0$ 后，只须 $K\rho/(1+2\pi)^2\ge C(1+\rho T+2\pi\rho T)$。
* 圆周项使用 [Ginibre 不等式](https://arxiv.org/pdf/1708.00058v3#page=13)。同向场可用一个共同的额外点表示。对数配分关于各耦合的一阶、二阶偏导均非负。换元后的各耦合随 $u$ 非降，异角混合导数非负。在 $2\rho<1/T$ 时，耦合以及它们对 $u_a$ 的一阶导数都随 $t$ 非降。对边的耦合用 $\alpha\cot\alpha\le1$，对其角导数再用固定 $u$ 时 $\cos\alpha$ 不减。场的两项也由所取的插值立即得到。链式法则遂给 (6)。

## 序及导数

由 (6) 的第一式，固定 $t,q$ 的 $u$ 律正关联。可先把开盒向内截断作有限网格的 FKG，再取极限。由第二式及 $q'\ge q$，在低逆温的支撑上，高逆温对低逆温角密度之比逐点非降。表变化只额外乘上 $\prod_a u_a^{b'_a-b_a}$ 及常数。故将高逆温律限于这个较小支撑再归一，已随机支配低逆温律。解除所有上端截断仍然增大，这是高逆温律的正关联。取有序耦合，再按各自条件律补相位，利用正弦函数在 $[0,\pi/2]$ 上凹且递增，即得 (1)。

零场下给定角度，$F_{il}$ 的均值为 $r_i r_l$ 乘以单位圆周相应的余弦关联。由 (1) 及圆周 Ginibre，余弦关联至少得到所有耦合同时乘 $e^{(1/T-2\rho)\delta}$ 的增益。[圆周端点响应 (6)](../inequality/mobility.md#不在两个端点时)给出因子至少为 $e^{c_0(1/T-2\rho)\delta}$，其中 $c_0>0$ 在行和至多 $DT$ 时一致，亦可细分对数倍率后连乘。取 $\rho$ 足够小使 $c=c_0(1/T-2\rho)-2\rho>0$。分配规则不依赖 $t$，故直接求导得到 (2)。圆周给定角度下同向场指数矩随耦合和场非降，再用 (1) 即得 (3)。

对 $q'\ge q$，在固定 $t$ 的零场下，将 (5) 相除有
$$
  e^{\rho t(|b'|-|b|)}\frac{\lambda_t(q')}{\lambda_t(q)}
       =\frac{c_{b'}}{c_b}\,\mu_t\left(\prod_a u_a^{b'_a-b_a}\ \middle|\ q\right).
$$
右边随 $t$ 非降，取两端或微分即得 (4)。

## 无条件还欠哪一项

写 $G(q)=\mu_t(F_{il}\mid q)$、$B(q)=\mu_t(U\mid q)+\rho |b|$，则
$$
 \partial_t\mu_t(F_{il})\ge
 c\,\mu_t(F_{il})+\operatorname{Cov}_{\lambda_t}(G,B)
                   -\rho\operatorname{Cov}_{\lambda_t}(G,|b|).    \tag{7}
$$
$G,B$ 在给定的符号类内都递增。记录的组合系数 $c_b$ 含有一分只能分给一端的竞争，不能由 (6) 推出记录律正关联。最后一项也不能因均值不变就去掉。确实在零场每个单点自旋均匀，故
$$
  \lambda_t |b|=M|\Gamma|+
                  K\sum_a\mu_t\!\left(\frac{y_a}{1+y_a}\right)
$$
完全不随温度变。若直接要求两次记录律在上述次序下有序耦合，就会强迫所有得分几乎处处相同。式 (7) 需要控制的是特定热协方差。

## 允许不发分

还有适合局部改表的版本。对每条角边每次分配，按 $1:y_a:y_d$ 三选一，依次为不发、发给 $a$、发给 $d$。公式中将 $y_a+y_d$ 和 $Y_a+Y_d$ 分别换成 $1+y_a+y_d$ 和 $1+Y_a+Y_d$。取 $M\ge TC(1+4\pi)^2$。此时每条角边给 $L_{u_a t}$ 的贡献为
$$
                 \frac{M\rho e^{-\rho t}}{(1+y_a+y_d)^2}\ge0 ,
$$
故 (1)–(4) 不变。总分均值的最后一个等式不再适用。对本版本，甚至可用修改后的 (5) 直接定义任意实表 $0\le b_a\le K+M\deg_\Gamma a$ 的归一化律，不要求来自某个分配，结论 (1)–(3) 对这个闭盒内的所有表成立。

记 $P_t(h\mid q)=\log\mu_t(e^{\sum h_i\Re z_i}\mid q)$。设 $0\le h_i\le1$，$i$ 为位置。此时对任意两表，
$$
 \boxed{\quad
 P_\theta(e^{\rho\delta}h\mid q')\ge P_\beta(h\mid q)
       -C_1\left(\#\{i:\omega'_i\ne\omega_i\}
                    +\sum_a(b_a-b'_a)_+\right).
 \quad}                                                              \tag{8}
$$
第一项只在 $k=1$ 时计。确实改一个符号只改有界的邻边作用。改一个实得分时，任一对数配分的导数是 $\log y_a$ 的均值。给定其它角和所有相位后，单角密度与 $y_a^{b_a}f_a(y_a)$ 相比，乘子的振幅比有统一上界。这用到分配分母至少为一。因此 $\langle|\log y_a|\rangle$ 在整个实表盒及所需场强范围内有统一上界。先把高侧符号改成低侧，得分改成两表的逐点最大，再用 (3) 和这一导数界就得到 (8)。
