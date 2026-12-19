# 非对称荷源与整批电荷的逐边减弱预算

本篇直接在有虚角的短柱上估计逐边响应。把减弱限制在中间一段，令它沿时间平滑升降，再由算子范数读出均匀减弱后的无限时间谱。这样可以完全删去每层任意固定条数的边，也可对整缝使用不带对数的幅度。

## 定理

取三维最近邻 XY 模型，$\beta=\beta_\chi$，自由横截面 $B_R=[-4R,4R]^2\cap\mathbb Z^2$。记 $G(x)$ 为原临界全格自由态点积，$X_R=\sum_{|x|_\infty\le R} G(x)$。取刚度 $T=\mathcal T_R$ 创历史纪录的 $R$，即 $\max_{1\le r\le R}\mathcal T_r\le T$。$\mathscr E$ 含一层的全部横边和通往下一层的全部时间边。任意选取 $0\le\Delta_e\le\beta$，令每个时间步相应边的耦合为 $J_e=\beta-\Delta_e$。允许截面断开。记 $E_p(J)$ 为[主文](proof.md)中真实传递核在此参数下的扇区能量，按相对中性首值的对数定义。

对任意固定 $A<\infty$，有 $C_A,R_A<\infty$，使得在上述 $R\ge R_A$ 上
$$
 \boxed{\quad
 \sum_{e\in\mathscr E}\Delta_e\le A\min\{R^2/X_R,\sqrt T\}
 \quad\Longrightarrow\quad
 R E_p(J)\le C_A p\qquad (1\le p\le\lfloor T\rfloor).
 \quad}                                                               \tag{1}
$$
若时间边也允许为零，零算子扇区按能量 $+\infty$ 约定，结论在所列窗口内排除了这种情形。常数与位置、边数及残留耦合下界无关。

特别地，沿假想的无界刚度纪录列，$X_R\le C R^2$，任意固定的每层减弱总量都可行。因此每层可同时完全删去任意固定条数的横边，并将一整条直缝减弱 $a/R$，将全部边减弱 $a/R^2$，其中 $a$ 为任意固定常数。不同操作施于同一边时以零为限。对整缝，这去掉了[内区比较](integrate.md)在 $T$ 小于平面平方泡图时的损失。对集中在固定数目边上的改动，[有限切缝二次余项](finite.md)除以 $T/R$ 后还可能有 $R/T$ 的损失。这里的代价只含 $(\sum_e\Delta_e)^2/T$。末节还给出对分散减弱的进一步估计。

## 非对称源的局部比较

先取任意有限无场铁磁 XY 图，记 $z_i=e^{\mathrm i\theta_i}$。加入指数
$$
 \tfrac12\sum_i(a_i z_i+b_i\bar z_i),\qquad
 e^{-H}h_i\le a_i,b_i\le e^H h_i,\qquad h_i\ge0,\quad H\ge0 .
$$
$Z(J;a,b)$ 表示配分函数，角括号用它归一化。尽管带源积分未必为实角上的正测度，其荷单项式积分均为非负实数。写 $m_i(h)=\langle z_i\rangle_{h,h}$，$G_J(i,j)=\langle z_i\bar z_j\rangle_{0,0}$。有
$$
 \boxed{\quad
 0\le\langle z_i\rangle_{a,b},\ \langle\bar z_i\rangle_{a,b}\le e^H m_i(h),
 \qquad
 \langle z_i\bar z_j\rangle_{a,b}
 \le G_J(i,j)+e^{2H}m_i(h)m_j(h).\quad}                                 \tag{2}
$$
第一组界指两个量都在相同区间内。

先证单点。用[荷变量的 Lee–Yang 截断](../lee/response.md)，截断配分多项式 $P(a,b)$ 在所有变量实部为正时非零，系数非负，每个单项式正负总次数相等。取 $n_i=\deg_{b_i}P$。于是
$$
 Q(x,y)=\left(\prod_i y_i^{n_i}\right)
 P\big(-\mathrm i x,\mathrm i/y\big)
 =\left(\prod_i y_i^{n_i}\right)P(x,1/y)
$$
是实系数多项式，全部变量在上半平面时不为零。正实点上 $\partial_u\partial_v\log Q\le0$ 对任意两个坐标成立。确实，固定其余变量为正实数，由 Hurwitz 可保留上半平面稳定性。若 $u\ne v$，取 $v$ 在上半平面，关于 $u$ 的根都在闭下半平面，所以在固定正实 $u$ 处 $\partial_u Q/Q$ 的虚部非正。分母不消失由再次取实边界并用 Hurwitz 得到。令 $v$ 从上方趋向正实点，除以虚部取极限即得。相同坐标用一元实根性。

故 $\partial_{a_i}\log P$ 随任意 $a_j$ 不增，随任意 $b_j$ 不减。去截断及以连续性允许零源后，对 $2\partial_{a_i}\log Z=\langle z_i\rangle_{a,b}$ 亦然。取 $a=e^{-H}h,b=e^Hh$，由总荷平衡读数恰为 $e^H m_i(h)$。交换两种源即得另一个估计。

为证第二组界，沿 $z_i$ 的开路揭示。写 $\mathcal Z[F]$ 为插入 $F$ 后的未归一化积分，$\mathcal Z_s$ 把 $i$ 处的所有入射边和两种源都乘 $\sqrt s$。按[首次越界展开 (5)](../infrared/scale.md)的同一计数，$d=\mathbf1_{i=j}$ 时有
$$
 \mathcal Z[z_i\bar z_j]
 =d\int_0^1\mathcal Z_s[1]\,ds
 +\sum_{k\sim i}\frac{J_{ik}}2\int_0^1 s^{d/2}\mathcal Z_s[z_k\bar z_j]\,ds
 +\frac{b_i}2\int_0^1 s^{d/2}\mathcal Z_s[\bar z_j]\,ds .                \tag{3}
$$
在 $i$ 除插入的 $z_i$ 外有 $m$ 个正半边时，从 $m+1$ 个负半边中均匀选取一个。选中指定的 $\bar z_j$ 就停止，选中普通出边则前进一步，选中负源就停在外场。第一项余下的普通半边和源半边数为 $2m$，后两项为 $2m-d$，积分恰给 $1/(m+1)$。去掉 $\bar z_j$ 并取 $d=0$ 即为单点递推。逐个总阶数迭代有限终止，所有展开项非负。

按终止方式分两类。停在指定 $\bar z_j$ 时，沿路径的普通耦合与外源都只会减弱。若末端参数为 $\widetilde J,\widetilde a,\widetilde b$，则
$$
 \frac{Z(\widetilde J;\widetilde a,\widetilde b)}{Z(J;a,b)}
 \le\frac{Z(\widetilde J;0,0)}{Z(J;0,0)} .
$$
因为除以各自零场配分后，每个源单项式的系数为非负荷矩，随普通耦合增加而不减，由 Ginibre。故这类路径除以初始配分后的和至多为零源递推给出的 $G_J(i,j)$。若停在负源，末端另有单点读数 $\langle\bar z_j\rangle_{\widetilde a,\widetilde b}$。沿途 $a,b,h$ 在每个受影响的点一起乘相同因子，故该读数由单点界及实场增边增场至多为 $e^H m_j(h)$。丢弃各步额外因子 $s^{d/2}\le1$ 后，余下权恰按无 $\bar z_j$ 的单点递推求和，至多为 $e^H m_i(h)$。这证明 (2)，无须对非对称场假定截断关联支配。

## 中间的磁化界

取原柱 $[0,L]\times B_R$，$L=2R+2$，两端固定角零。内部耦合可任意减弱。对于距离两端均至少 $R/2$ 的点 $i$，其磁化满足
$$
 m_i^2\le C\,T X_R/R^3 .                                                \tag{4}
$$

这里给出有限体积证明。令 $r=\lfloor R/8\rfloor$，取辅助柱 $[-r,r]\times B_{2R}$，两端全固定角零，其余取原临界参数。对辅助柱中 $V=[-\lfloor r/2\rfloor,\lfloor r/2\rfloor]\times B_R$ 的每个点 $y$，其磁化都至少是 $m_i$。将原柱平移使 $i$ 对应 $y$，在平移后的柱中把时间 $-r,r$ 两层锁到角零，截去其外部，再把侧壁扩到 $B_{2R}$ 并补足耦合。每步均用实正场的 Ginibre 比较，因 $B_{2R}$ 能容纳移位后的 $B_R$。

令 $\langle\cdot\rangle_+$ 和 $\langle\cdot\rangle_f$ 分别为辅助柱的上述固定态与自由态。对 $F=\exp(u\sum_{y\in V}\cos\theta_y)$，$u\ge0$，由[内区真空比较 (3)](integrate.md)的证明，
$$
 \langle F\rangle_+\le e^{CT}\langle F\rangle_f .
$$
该证明的损失为两侧空段相应扭角曲率的常数倍。空段长至少 $r/2$，截面为 $B_{2R}$，由[短柱分片](../lee/spectrum.md#较短柱体与纪录半径)至多 $CT$。具体可用半径 $\lfloor R/256\rfloor$ 的端面贴片，片数有统一上界，另一端在每片的四倍盒外，由纪录性即得。由[实场响应](../lee/response.md)逐项受零场单分量二点支配，积分两次给 $\log\langle F\rangle_f\le C u^2 R^3 X_R$，这里用全格增边及 $X_{16R}\le C X_R$。Jensen 给 $u |V|m_i\le CT+C u^2R^3 X_R$，优化 $u$ 得 (4)。

## 沿时间升降的减弱

设 $S=\sum_e\Delta_e$。固定 $0<\delta<1/4$，取与 $L$ 同奇偶的整数 $m\in[\delta R,2\delta R]$，$k=(L-m)/2$。取
$$
 \chi_t=\min\{1,4(t-k)_+/m,4(L-k-t)_+/m\}\qquad(t\in\mathbb Z).
$$
层 $t$ 的横边及通往下一层的时间边都按该时刻的权减弱，插值参数为 $b\in[0,1]$，
$$
 J_{t,e}(b)=\beta-\Delta_e\min\{b,\chi_t\}.
$$
记两端分别固定为 $0,-\mathrm iH$ 的角配分为 $Z(b;-{\mathrm i}H)$，取端层半权。这是实角配分的解析延拓。删去固定层，内部点受两个端面的非对称荷源，其正负系数满足 (2) 的条件，$h$ 为两端角零时的实场。因而配分严格为正。

用 $U_t$ 表示层 $t$ 的内部作用，$M_t$ 为乘以 $e^{U_t/2}$ 的算子，$C_t$ 为从 $t$ 到 $t+1$ 的时间边卷积。令 $\lambda_j(t,s)$ 为均匀重复 $M_t C_s M_t$ 时荷 $j$ 的范数，省略 $b$。置
$$
 D(b)=\tfrac12\sum_{t=k}^{L-k-1}
   \big(\log\lambda_0(t,t)+\log\lambda_0(t+1,t)\big),\qquad
 \Phi(b)=\log Z(b;-\mathrm iH)-D(b).
$$
下面证明
$$
 \Phi(1)\ge \Phi(0)
       -C e^{2H}m S\,T X_R/R^3-C S^2 .                                 \tag{5}
$$
特别是 $S^2$ 前的常数不依赖 $\delta,H$。

在 $0<b<1$ 且 $b\ne\chi_t$ 时，仅 $\chi_t>b$ 的边发生变化。对其中一条 $e$，记 $G^b_e$ 为时间平移不变、每类耦合恰为 $\beta-b\Delta_f$ 的无限自由柱在该边的零场点积。$-D'(b)$ 对这条边的贡献至少为 $\Delta_e G^b_e$。确实，两份半权的中性对数范数微分给相应均匀无限柱的点积，横边在左右两个步骤中各出现一次半权，时间边在所在步骤的两项中各出现一次半权。所有这些均匀背景的耦合逐边不小于 $\beta-b\Delta_f$，可用 Ginibre。这里仅在固定有限截面耦合严格为正时微分，有限柱自由端点的中性首投影给出无限时间读数。

另一方面，$-\frac{d}{db}\log Z(b;-\mathrm iH)$ 中同一边的贡献由 (2)、(4) 至多为
$$
 \Delta_e\big(G^{\mathrm{int}}_{t,e}+C e^{2H}T X_R/R^3\big),
$$
其中 $G^{\mathrm{int}}$ 是删掉两个端层后内部图在当前耦合下的零场点积。将它与同一内部图的均匀参数 $\beta-b\Delta_f$ 比较，后者由增边至多为 $G^b_e$。沿直线增加参数，由[能量协方差 (4)](finite.md)和临界全格上界 $G(x)\le C/(1+|x|_\infty)$ 得
$$
 G^{\mathrm{int}}_{t,e}-G^b_e
 \le C\sum_{s,f}\frac{\Delta_f (b-\chi_s)_+}{(1+|t-s|)^2}.
$$
求和可扩大到所有 $s\in\mathbb Z$，$f\in\mathscr E$。每条活跃边的两个端点都在原柱内部且距两端至少 $R/2$。

把两种微分比较相减并积分。由于
$$
 \int_0^1\mathbf1_{\{b<\chi_t\}}(b-\chi_s)_+\,db
 =\tfrac12(\chi_t-\chi_s)_+^2,
$$
零场比较的总代价至多
$$
 C S^2\sum_{t:\chi_t>0}\sum_{s\in\mathbb Z}
 \frac{\min\{1,16|s-t|^2/m^2\}}{(1+|s-t|)^2}
 \le C S^2 .
$$
每个 $t$ 的内和为 $O(1/m)$。磁化项直接对至多 $m$ 个时刻相加。最后让 $b\uparrow1$，由核的范数连续性及中性首值严格为正得到 (5)。这个共同截断插值带来轮廓差的平方，若直接在一段时间上突然改动参数，集中在一条边时同一求和会损失对数。

## 由虚角选出顶荷

记原核为 $K$，原长 $j$ 的零端角配分为 $Z_j(0)$。在未减弱时，[虚角下界及中性归一化](proof.md#在虚角上同时使用上下界)给
$$
 \Phi(0)\ge \log Z_{2k}(0)+[4\log\cosh(H/2)-C_0]T .                     \tag{6}
$$
这里用 $D(0)=m\log\lambda_0$ 及原柱长 $2k$ 的曲率至多 $CT$，后者仍由短柱分片和纪录性，常数不依赖 $\delta$。

在 $b=1$ 时，首尾两段未动，端向量均为 $f=K^k(\cdot,\mathbf0)$。中间步骤 $M_t C_t M_{t+1}$ 在荷 $j$ 上的范数至多 $\sqrt{\lambda_j(t,t)\lambda_j(t+1,t)}$，由正卷积的平方根分解即得。每一项的荷范数至多相应中性范数，且至少 $m/3$ 个步骤完全处于目标参数 $J$。因此
$$
 \Phi(1)\le\log Z_{2k}(0)+
       \sup_{j\in\mathbb Z}\{H j-(m/3)E_j(J)\}.                           \tag{7}
$$
确实，每个 Fourier 系数先用荷 $j$ 的端向量平方范数 $\|P_j f\|^2$ 和上述步骤范数之积控制，乘 $e^{Hj}$ 求和时取上确界，余下 $\sum_j\|P_j f\|^2=Z_{2k}(0)$。角配分在每个有限复带上有界，Fourier 展开可在虚角处求和。对零耦合也可先用正耦合逼近，或直接用正半定卷积的平方根。

现设 (1) 左侧成立。先取 $H$ 充分大使
$$
 4\log\cosh(H/2)-C_0-C A^2\ge 3H/2 .
$$
再取 $\delta>0$ 充分小使 $2C e^{2H} A\delta\le H/4$，最后取 $R\ge R_A$。由 (5)–(7)，上确界至少为 $5HT/4$。故存在 $j>T$ 使 $Hj-(m/3)E_j(J)>HT$，于是 $R E_j(J)/j\le 3H/\delta$。用[整数荷凸性](../lee/spectrum.md)即得 (1)。零耦合情形从正耦合按范数连续性传递 $\lambda_p^j\ge\lambda_0^{j-p}\lambda_j^p$。整个论证只在每个固定 $R$ 上读取谱，所有阈值与荷无关。沿无界纪录列可先固定任意正整数 $p$，也可同时读取 $p\le\lfloor T\rfloor$ 的完整窗口。

## 分散减弱的细化

对一条直缝取 $d=2$，对全部边取 $d=3$。下式中 $s$ 跑过 $1\le s\le32R$ 的二进幂。若仅在所选边上作减弱，最大减量 $a$ 满足
$$
 a\le c\left[\frac{X_R}{R^{3-d}}
   +\left(\frac{R^{d-2}}{T}\sum_s \frac{X_s^2}{s^{4-d}}\right)^{1/2}
          \right]^{-1},                                                 \tag{8}
$$
则仍有 $R E_p(J)\le C p$ 对全部 $1\le p\le\lfloor T\rfloor$ 一致成立。这里 $c$ 为充分小的固定常数。

取固定 $\delta=1/8$。在 (5) 的零场比较中保留两边起点全格点积的平方。按时间和空间合计的 $\ell^\infty$ 距离分壳，每个活跃边的半径 $s$ 邻域至多有 $C s^d$ 条待比较边，而活跃边至多 $C R^d$ 条。由[两尺度估计](../infrared/scale.md)和轮廓差平方，至半径 $32R$ 的代价至多
$$
 C a^2 R^d\sum_s (s/R)^2 s^d (X_s/s^3)^2 .
$$
对余尾，空间直径至多 $8R$，用 $G(n,x)\le C X_R/(R^2 |n|)$，得到至多 $C a^2 R^{2d-6} X_R^2$，可由最后一壳吸收。故总计至多 $C a^2 R^{d-2}\sum_s X_s^2/s^{4-d}$。磁化项至多 $C e^{2H}a T X_R/R^{3-d}$。先固定足够大的 $H$，再取 $c$ 足够小即可重复 (6)–(7)。

例如若 $X_s\lesssim(s/R)^\alpha X_R$ 在 $1\le s\le R$ 同时成立，某个 $\alpha>1$，则由 $T\ge c_*>0$，(8) 给出温度幅度 $c/X_R$ 和缝幅度 $cR/X_R$。即使没有这一额外条件，(1) 已给出任意固定 $a$ 的 $a/R$ 缝幅度。这里使用 $\beta_\chi$ 的关键是[临界全格红外控制](../infrared/scale.md)使 (5) 中的接合代价没有 $R$ 损失，并给出 (4) 所需的磁化量级。有序相不能照此代入。尚缺把减弱预算提高到每层 $O(R)$ 条完全删边，或由目前允许的微小切缝与有限条完全切断直接推出大荷排斥。
