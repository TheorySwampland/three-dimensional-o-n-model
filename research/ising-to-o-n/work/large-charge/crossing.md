# 两种化学势的交界与净荷的跨层协方差

取三维临界最近邻 XY。沿用[单层相对熵](interface.md)的真实时间边中点传递算子
$$
 B_v=e^{vQ_{\rm rot}/2} B_0 e^{vQ_{\rm rot}/2},\qquad
 B_0=D^{1/2} e^{U+hX}D^{1/2},\qquad B_v b_v=\lambda_v b_v .
$$
$D$ 为时间卷积，$U$ 为横层内部能量，$X$ 为该层余弦之和，$Q_{\rm rot}$ 为总荷。各算子都使用同一齐次场 $h>0$。横截面暂取 $N$ 点的方环面，时间自由，先让两端送至无穷，再增大截面。$b_v$ 为 Fourier 坐标正的单位首向量，$C(a,b)=\langle b_a,b_b\rangle$，$D_N(v)=N^{-1}\log(\lambda_v/\lambda_0)$。时间边中点按整数编号，$q_i$ 为该割面的净荷。用 $\mathbb E_{a,b}$ 表示左半无限柱使用 $B_a$、右半无限柱使用 $B_b$ 的夹层期望，两侧共用第零割面。该割面的偏移即 $(a+b)/2$，整层 Fourier 状态 $n$ 的概率为 $b_a(n)b_b(n)/C(a,b)$。

## 结论

在 $\beta=\beta_\chi$ 取[化学势纪录](characteristic.md)
$$
 \mu\downarrow0,\qquad G=g(\mu),\qquad T=G/\mu^3\to\infty,
 \qquad g(z\mu)\le z^3G\quad(1\le z\le 1/\mu).
$$
取 $h M(h)=G$，$Q(h)^2=\rho(h)^3/G$，其中 $M$ 和 $\rho$ 为全格实正场磁化和[正场刚度](../lee/stiffness.md)。记
$$
 H=1+\log_+(T/Q(h)),\qquad A=NG/\mu .
$$
有只依赖模型的 $C_*,c_*,c>0$。当 $\mu$ 充分小、$H\ge C_*$、横截面充分大时，对全部 $\mu\le v\le 2\mu$，置 $m=\lfloor c_*H/\mu\rfloor$，有
$$
 \boxed{\quad C(0,v)\le e^{-c A H},\qquad
 \max_{0\le k\le m}
 \left\langle \frac{B_v^k b_0}{\|B_v^k b_0\|}, b_v\right\rangle
     \le e^{-c A H} .\quad}                                             \tag{1}
$$
同一时间窗内，$u_k=B_v^k b_0/\|B_v^k b_0\|$ 的净荷满足
$$
 0\le\langle u_k,Q_{\rm rot}u_k\rangle\le C A e^{-c H},
 \qquad
 \langle b_v,Q_{\rm rot} b_v\rangle\ge A/2.                              \tag{2}
$$
只需 $T/Q(h)$ 充分大，上页由单层两尾得到的 $\log\log T$ 重叠指数在 $Q(h)$ 有界时提高为 $\log T$，且不必删掉一部分 $v$。

另外对每个上述 $v$，存在 $0\le a<b\le v$ 满足
$$
 \boxed{\qquad
 \sum_{r,s>m}\operatorname{Cov}_{a,b}(q_{-r},q_s)
         \ge c\, A H/\mu^2 .
 \qquad}                                                               \tag{3}
$$
两个读数都在距交界至少 $m$ 步以外。该式是对一对混合偏移的结论，没有把两侧都改为齐次偏移。

## 割面净荷的实根怎样随另一层偏移移动

先取有限自由时间图，沿时间方向的实偏移可任意。另给一个割面 $j$ 增加偏移 $\tau\ge0$，即用 $e^{\tau q_j}$ 加权，观察割面 $i$ 的净荷。写其均值、方差为 $m_i(\tau),V_i(\tau)$。有
$$
 \begin{aligned}
 0\le\operatorname{Cov}(q_i,q_j)&\le \min\{V_i,V_j\},\\
 e^{-\tau}V_i(0)\le V_i(\tau)&\le e^\tau V_i(0),\\
 0\le m_i(\tau)-m_i(0)&\le (e^\tau-1)V_i(0).
 \end{aligned}                                                         \tag{4}
$$
后两式也适用于同时给若干割面增加非负偏移，总增量为 $\tau$。特别地，方差很小的齐次态需要足够大的累计偏移才能明显改变另一层的均荷。

给出实根证明。按[单层生成多项式](interface.md)，有限图可用非负系数齐次实稳定多项式 $P$ 逼近。每个正源变量保留，每个负源变量取倒数再清分母，齐次性来自正负总次数相等。把某组格点对应的变量同时乘 $s$，所读出的总次数减去固定整数就是该组的有符号源量。守恒使 $q_i$ 等于左侧所有源的有符号总量，必要时一开始就交换正负约定。各时间边原有的偏移只改变有向耦合的正系数。

先设 $j\le i$，相应变量集 $J\subset I$。在一组正实点 $x$ 上，将 $J$ 内的 $x_\ell$ 再乘 $e^\tau$，记结果为 $y$。求 $q_i$ 的母函数就是对
$$
 R_\tau(s)=P\big((s y_\ell)_{\ell\in I},(y_\ell)_{\ell\notin I}\big)
$$
除以 $R_\tau(1)$ 并作固定整数平移。略去零根后，其余根写为 $-r_\alpha$，$r_\alpha>0$，对应独立 Bernoulli 参数 $p_\alpha=1/(1+r_\alpha)$。按大小排列，在 $\tau$ 增加 $t\ge0$ 时，每一根满足
$$
 0\le \log\frac{r_\alpha(\tau)}{r_\alpha(\tau+t)}\le t.                 \tag{5}
$$

事实上，对 $\ell\in I$，在定义 $R_\tau$ 的同一点上，实有理函数 $y_\ell\partial_\ell P/P$ 把上半平面映到闭下半平面。这是因为暂把其余固定实正坐标也移到上半平面，对第 $\ell$ 个坐标分解成根，其对数导数的虚部非正，再取边界极限。故它在每个实极点至多有一阶极点，留数非负。对 $\ell\in I$ 求和恰为 $R_\tau'/R_\tau$，所以在某个重数 $d$ 的根处，限于 $J$ 求和的留数 $\gamma$ 介于 $0$ 和 $d$ 之间。另一方面
$$
 \partial_\tau\log R_\tau(s)
   =s\sum_{\ell\in J} y_\ell\partial_\ell P/P .
$$
在重数不变的区间内于 $s=-r_\alpha$ 比较留数，得到 $d\,r_\alpha'=-r_\alpha\gamma$，即 (5) 的微分式。这里可以在有理函数域 $\mathbb R(e^\tau)$ 上按重数作无平方因子分解。各因子的判别式、首项、两两结式和分母只需排除有限个参数，余下各区间根的重数不变。$R_\tau$ 的最高、最低非零次数由正系数保证恒定，故按序连续延拓即得全区间的 (5)。

若 $j>i$，同时将两割面反向读成右侧源量，则得到子集关系和偏移 $-\tau$。应用 (5) 的反向式，再把 Bernoulli 变量换成其补变量即可。每一项的均值导数介于零和 $p_\alpha(1-p_\alpha)$ 之间，方差的对数导数绝对值至多一。相加、积分给出 (4)，首行的另一个上界由交换 $i,j$ 得到。多次增量逐次用方差界，均值增量的上界按指数差望远镜求和。由有限图上一致指数矩去截断。固定截面后送两端到无穷，任意有限组偏移和二阶矩仍收敛，由时间卷积 Fourier 系数的阶乘尾及首投影收敛即得。因此 (4) 对两半无限柱也成立。由首行及有限图比较后取极限，在任意取值于 $[0,v]$ 的两段偏移下，各割面均值都在零和 $\bar q_v=\langle b_v,Q_{\rm rot}b_v\rangle$ 之间。

## 交界荷与压强割线

写 $Z(s)=\langle b_0,e^{sQ_{\rm rot}} b_v\rangle$，$f(s)=\log Z(s)$，$\delta=v/2$。由 $B_v=e^{\delta Q_{\rm rot}}B_0e^{\delta Q_{\rm rot}}$ 和两首向量方程，有
$$
 \lambda_v Z(-\delta)=\lambda_0 Z(\delta),\qquad
 \frac{f(\delta)-f(-\delta)}{2\delta}=\frac{ND_N(v)}v.                   \tag{6}
$$
特别地，交界上额外加某个 $s\in[-\delta,\delta]$ 后的平均净荷恰为压强割线。所有指数矩有限，(6) 中的乘积也可在 Fourier 坐标逐项计算。

按[单层相对熵 (3)–(5)](interface.md)及其中的纪录压强比较，充分大截面上有
$$
 \sigma_0^2=\operatorname{Var}_{0,0}q_0\le C A e^{-(H-1)/3},\qquad
 G/2\le D_N(v)\le C G,\qquad A/2\le\bar q_v\le C A .
$$
$f$ 凸且 $f(\delta)\ge f(-\delta)$，故 $f(\delta)\ge f(0)$。对 $s\ge\delta$，由 (6) 和 Cauchy 不等式，
$$
 \log C(0,v)+(s-\delta)\frac{ND_N(v)}v
 \le f(s)
 \le \tfrac12\log\mathbb E_{0,0} e^{2s q_0}
 \le \tfrac12 \sigma_0^2(e^{2s}-1-2s).
$$
取 $s=H/12$，即得 (1) 第一式。这里仅用无偏移一侧的尾界。

在 $\langle b_0,B_v^{2k} b_0\rangle$ 中，相对 $B_0$ 增加的各割面偏移共计 $2kv$。原态均荷为零，Jensen 给 $\|B_v^k b_0\|\ge\lambda_0^k$。故
$$
 \langle u_k,b_v\rangle\le e^{kND_N(v)}C(0,v).
$$
中心割面的均荷由 (4) 至多 $\sigma_0^2(e^{2kv}-1)$。取 $c_*$ 充分小即得 (1) 余式和 (2)。

## 两侧同时远离交界

令 $w_0=1/2$，$w_r=1$ 对 $r\ge1$。有恒等式
$$
 \partial_a\partial_b \log C(a,b)
   =\sum_{r,s\ge0} w_r w_s\operatorname{Cov}_{a,b}(q_{-r},q_s).
                                                                         \tag{7}
$$
取有限长夹层 $\langle l,B_a^n B_b^n l\rangle$，$l$ 用 Fourier 零向量处的单位坐标向量。先除以 $\lambda_a^n\lambda_b^n$，取对数后求混合导数。每一侧的微分均读出这半柱上的净荷总量，交界和远端各半权，远端读数为零。首投影极限中两个端因子各仅依赖一个参数，不贡献混合导数。为说明求和极限，固定 $N,h$，在 $[0,v]$ 上归一化核幂与首投影的差一致为 $O_{N,h,v}(e^{-\kappa n})$，某个 $\kappa>0$，由正紧核的单重首值及紧参数区间得到，导数极限也由局部解析谱分离得到。在两插入间较长的一半上用首投影替代，中间矩阵成为秩一，协方差分子的二阶行列式相消。紧邻插入处保留一层时间卷积以控制无界的总荷，归一化分母由首向量正性一致有下界，故协方差有 $O_{N,h,v}(e^{-\kappa\max\{r,s\}})$ 的可和界，调整常数即可。由同样论证
$$
 \sum_{s\ge0} w_s\operatorname{Cov}_{a,b}(q_{-r},q_s)
      =\partial_b\mathbb E_{a,b} q_{-r}
$$
以及左右交换的式子。

由 (4)，(7) 每项非负。对 $[0,v]^2$ 积分，因 $C(a,a)=1$，右端总积分恰为 $-2\log C(0,v)\ge 2c A H$。其中 $0\le r\le m$ 的积分至多
$$
 \sum_{r=0}^m w_r\int_0^v
     (\mathbb E_{a,v}q_{-r}-\mathbb E_{a,0}q_{-r})\,da
 \le (m+1)v\bar q_v .
$$
$s\le m$ 的部分同理。再缩小 $c_*$，余下积分至少 $c A H$，除以 $v^2$ 并用交换对称性即得 (3)。

上述推导没有用无限截面的一致谱隙。它把假想纪录下的单层相对熵代价转为跨过长时间段的协方差下界。尚缺少对混合偏移本身的协方差上界，尤其不能直接套用零偏移下的 $\rho(h)$。
