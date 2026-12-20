# Q1　删路后的磁化分配与真实总副本数

取[同址标签](contact.md)的均匀 $2q$ 标签图，$q\ge1$，体积 $V=L^3$。给 $q$ 条路径独立于图作均匀排序，普通格边步数为 $\ell_1,\ldots,\ell_q$，$P=\sum_j\ell_j$，全部格边副本数为 $K$。写 $\theta=N/2$，$M,W$ 为全盒向量均值和交错均值。按原始自旋的 $\bar X^{2q}$ 加权仍用 $\langle\cdot\rangle_q$，矩为 $M_q$。

## 一　结论

给定前 $j$ 条路径，按访问表升维。余下的零场自旋律再按均值模的 $2(q-j)$ 次幂加权，记此律下前 $N$ 维全盒均值的模平方为 $r_j$。这些条件律有一个同时实现，使
$$
    (r_0-r_1,\ldots,r_{q-1}-r_q,r_q)
                 =r_0(D_1,\ldots,D_q,D_*),                           \tag{1}
$$
其中 $D$ 与 $r_0$ 独立，严格服从 $\operatorname{Dirichlet}(1,\ldots,1,\theta)$。这里 $r_0$ 的律即 $\langle\cdot\rangle_q$ 下的 $|M|^2$ 律。式 (1) 对任意有限盒、任意标签数成立。它指定各步在历史下的条件边缘，额外的自旋变量不作独立重抽。

固定 $q$，若 $\beta_L\to\beta$ 有序，令 $m=m_*(\beta),\ d=3\beta b$，$b$ 是最近邻纵横差。则在上述共同实现下，
$$
       \sum_{i=1}^q\left|\frac{\ell_i}V-dD_i\right|
                         \longrightarrow0\quad\text{于 }L^2 .         \tag{2}
$$
特别地 $P/V\Rightarrow d\,\operatorname{Beta}(q,\theta)$。对总长度还有以下加强。对任意固定有界连续函数 $f$，
$$
 \boxed{\quad
   \mathbb E_q\left|
      \mathbb E_q[f(P/V)\mid K]
                  -\mathbb E f(d\,\operatorname{Beta}(q,\theta))
                      \right|\longrightarrow0 .
       \quad}                                                        \tag{3}
$$
也适用于半直线指标和固定多项式。给定的是未经平滑的总副本数。式 (1) 的有限体积独立性仅指磁化分配与 $r_0$，对 $P/V$ 与 $K$ 用的是 (3) 的极限断言。

## 二　一个有限盒的删路核

先在任何已升维的模型上取一对均匀标签，仍只用前 $N$ 个分量相互作用，单点先验是更高维均匀球面投影。取 $R=|M|^2$，删去新路径后重抽剩余自旋，记相应模平方为 $R'$。以 $a_p=\int u_Y^{2p}d\sigma(u)$ 表示单位球面矩。由[删路与另一轴](quadratic.md#二两种剪接)，
$$
  a_p\,\mathbb E(R')^p
       =\frac{\langle M_X^2 M_Y^{2p}\rangle}{\langle M_X^2\rangle}
       =a_p\,\frac{\theta}{\theta+p}
                        \frac{\langle R^{p+1}\rangle}{\langle R\rangle}.
$$
故 $R'$ 的律恰为按 $R$ 倾斜后的原模平方乘一个独立 $\operatorname{Beta}(\theta,1)$，由紧区间矩确定。

若尚有 $k$ 条路径待删，可预先指定配对为 $(1,2),(3,4),\ldots$。因各标签位置独立均匀求和，预先指定仅损失 $(2k-1)!!$，按任意固定标号置换后的有序路径边缘相同。删掉第一条后的残图配分因子比单对情形多出
$\langle M_X^{2(k-1)}\rangle_{\rm res}/(2k-3)!!$（$k=1$ 取一）。用正交对称，这意味着单对的路径与残自旋联合律只须再按 $(R')^{k-1}$ 倾斜。于是原模平方改为按 $R^k$ 倾斜，独立乘子改为 $\operatorname{Beta}(\theta+k-1,1)$。

这个乘积等式只直接给出了新模长的边缘。为同时得到正确的路径律，给定历史后先把当前模平方乘上独立的新乘子，再按刚才的联合律给定新模平方抽下一条路径。抽样只使用新模平方和原路径历史。于是新路径的边缘及给定新历史的模平方律恰是所需的，归纳即可。乘子依次为 $\operatorname{Beta}(\theta+q-1,1),\ldots,\operatorname{Beta}(\theta,1)$，由密度换元给 (1)。这不要求 $q$ 个不同颜色。

## 三　实际长度

令 $\kappa=3\beta\langle s_0\cdot s_{e_1}\rangle_{\infty}=Nc+d$，其中 $c$ 为单横轴最近邻均值乘 $3\beta$，$\lambda=d/m^2$。在删去前 $j$ 条路径的历史下，用 $s$ 表示残自旋前 $N$ 个分量，
$$
           A_Y=\frac{\beta_L}V\sum_{xy} Y_xY_y,\qquad
           A=\frac{\beta_L}V\sum_{xy} s_x\cdot s_y .
$$
先只取 $j$ 对标签的图，删尽后抽普通残自旋。原图由[全盒方向极限](loop.md#局部与整盒的磁化方向)有 $\langle(A_Y-c-\lambda M_Y^2)^2\rangle\to0$。删路后同一误差的期望等于原图按 $M_X^{2j}$ 倾斜后的期望，故也趋零（固定 $j$ 且 $m>0$）。残自旋的正交对称使之可对各轴相加，得
$$
             A-Nc-\lambda |M_{\rm res}|^2\to0\quad\text{于 } L^2 .
$$
总副本数除以 $V$ 趋于 $\kappa$，因为带标签配分的前两阶导数给出按 $M_X^{2j}$ 倾斜的 $A$ 的前两矩，二阶矩再加 $O(1/V)$。对残图条件于路径应用同一公式，如[删环式 (8)](partition.md)，可得
$$
           \sum_{i\le j}\ell_i/V+\lambda|M_{\rm res}|^2-d
                                   \longrightarrow0\quad\text{于 }L^2.
$$
从 $j$ 对改为 $q$ 对的前 $j$ 对，仅须把路径与残自旋联合律按 $|M_{\rm res}|^{2(q-j)}$ 倾斜，理由同第二节。该因子至多一，归一化常数有正下界，可用 (1) 在 $j$ 对的情形和 $r_0\to m^2$。因此在 (1) 的共同实现中 $\sum_{i\le j}\ell_i/V+\lambda r_j\to d$，作差即得 (2)。

## 四　给定总次数的奇偶投影

下面另作一个耦合。给定所有路径 $\gamma$ 及 $K$，写 $n=K-P$。由于余图全为闭环且格子二分，$n$ 必为偶数。按访问表 $v$ 升维的乘积先验为 $\omega_v$，相互作用和为 $U_v$，只使用前 $N$ 维。取辅助自旋，条件密度正比于 $U_v^n d\omega_v$，确为正测度。记其前 $N$ 维向量平均与交错平均为 $M',W'$。对 $p\ge1$ 令
$$
             T_p=|M'|^{2p}+|W'|^{2p}.
$$
对任意 $|g|\le1$ 定义
$$
     [F]_g=\frac1{Z_\beta}\int F\sum_{k\ge0} g(k)
                     \frac{(\beta U)^k}{k!}\,d\omega ,
$$
此节省略逆温下标 $L$。有精确等式
$$
  a_p\,\mathbb E_q[g(K)T_p]=
    \frac{[M_X^{2q}(M_Y^{2p}+W_Y^{2p})]_g}{M_q}.                     \tag{4}
$$
左边包括辅助自旋平均。确实由正交对称可先用 $Y$ 轴替换向量模。右边逐总次数剪下 $X$ 标签的路径。对残图，若剩余次数为奇，翻转一个子格使 $U_v$ 变号且交换 $M',W'$，故积分为零。若为偶，正是辅助条件律的积分。这里需要两个模相加，仅用均匀模会额外留下奇数次系数。

给定 $\gamma$ 后，辅助自旋边缘密度正比于 $\cosh(\beta U_v)$。因而可等价地先抽通常的残自旋，再以概率一半翻转一个子格。给定辅助自旋，$n$ 是参数 $\beta|U_v|$ 的偶条件 Poisson。于是
$$
    (K-P)/V-\beta|U_v|/V\longrightarrow0\quad\text{于 }L^2,
$$
由参数 $x$ 时一阶矩为 $x\tanh x$、二阶阶乘矩为 $x^2$ 及 $x\le3\beta V$ 可见。通常残自旋的 $|W'|^2$ 均值趋零，只需对横轴用删路公式，再用原图交错模二阶矩 $O(1/V)$。第三节给通常残自旋的 $\beta U_v/V=Nc+\lambda|M'|^2+o_{L^2}(1)$，右侧主项非负。翻转后取绝对值且两模交换，故
$$
          \lambda^p T_p-(d-P/V)^p\longrightarrow0
                                 \quad\text{于 }L^1.                 \tag{5}
$$
这里 $K/V$ 的所有固定阶矩一致有界，由固定 $q$ 带标签配分的矩母函数在参数 $1/V$ 处有界即可。

## 五　总副本数无须平滑

在 (4) 的右侧，对 $U<0$ 的贡献取绝对值，用 $e^{\beta|U|}$ 控制幂级数和，翻转一个子格，$M_X^{2q}$ 变为 $W_X^{2q}$，其均值趋零。对 $U\ge0$ 部分，含 $W_Y^{2p}$ 的项同样趋零。因为 $M_q$ 有正极限，这些误差一致于 $g$。剩下的项可按共同转动平均，得到
$$
   [M_X^{2q}M_Y^{2p}]_g
       =a_p\,\frac{(\theta)^{\uparrow p}}{(\theta+q)^{\uparrow p}}
                      [M_X^{2q}|M|^{2p}]_g ,
$$
上箭头为上升阶乘。这只是均匀球面方向按第一个分量的 $2q$ 次幂倾斜后，第二个分量的 $2p$ 次矩。由相同的正负能量分割和 $|M|\to m$，最后的 $|M|^{2p}$ 可换成 $m^{2p}$，一致绝对误差为 $o(1)$。由 $[M_X^{2q}]_g/M_q=\mathbb E_q g(K)$，(4)–(5) 给
$$
  \sup_{|g|\le1}\left|
     \mathbb E_q[g(K)(d-P/V)^p]
        -d^p\frac{(\theta)^{\uparrow p}}{(\theta+q)^{\uparrow p}}
                            \mathbb E_q g(K)\right|\to0 .              \tag{6}
$$
矩恰是 $d\,\operatorname{Beta}(\theta,q)$ 的矩。紧区间内多项式逼近并截断 $K/V$ 可得 (3)，因为超过任意固定 $\kappa+\epsilon$ 的部分对固定多项式也趋零。半直线指标用极限无原子夹逼。这包括任意随体积变化的有界总次数测试，甚至可任意区分奇偶。

## 六　删路温度响应的一项改进

设 $J$ 为有序紧逆温区间，固定 $q$。对固定有界连续 $f$ 或半直线指标，(3) 及条件期望的有界性给出
$$
 \boxed{\quad
    \int_J \frac{|\operatorname{Cov}_q(f(P/V),K)|^2}{V}
                     \frac{d\beta}{\beta}\longrightarrow0 .
     \quad}                                                          \tag{7}
$$
事实上 $d$ 在有序区连续，由[球面分类](../continuity/sphere.md)及方向选态。上述证明允许收敛温度列，故 $\operatorname{Var}_q(\mathbb E_q[f(P/V)\mid K])=o(1)$ 一致成立。再用 Cauchy 及 $\int_J\operatorname{Var}_q K\,d\beta/\beta\le3V\sup J$ 即得。

对[逐路径温度差](offset.md#四总响应的误差)特别可取 $q=1$。用 $\mathbf1_{\{\ell/V\ge\delta\}}$ 筛选，$0<\delta<\min_J d$，筛选后的删路净损失均值与未筛选的均值之差，温度均方根由 $O(\sqrt V)$ 改为 $o(\sqrt V)$。但若 $d$ 下降，从 $a$ 到 $b$ 的该差（以损失为正）的积分仍可有非零极限
$$
        \theta\log\frac{1-\delta/d_a}{1-\delta/d_b}.
$$
因为该差就是筛选概率的负对数导数，端点极限由 (2) 给出。故不能把 (3) 擅自乘上无界热读数来断言零响应。还须对单位量级的带符号余项给出控制。
