# 只计共同常规时间的全序列与真实终点

**研究推导，待复核。** 采用[终点前的常规时间](lastclock.md#结论)的全部假设和 $T,X,B,E,H,w,P$。三维零场最近邻三、四分量球面、偶周期磁化率端点同温周期热力学极限，W、宽二荷纪录、有向外幂及有效尺度。只在极限中用 $E$。以下把 (1) 传到格点历史上的预报，再给出 $E$ 上任意多次有序访问的公式。

## 预报与终止

在所有二进网格报告上保留可数族有界资料，允许包括给定终窗测试的预报。令 $\mathcal F_a$ 包含不晚于网格点 $a$ 的这些报告和已过的时间位置、此前各标记的已过部分、格点上是否已结束的极限位。只需用可数个测试记录。令 $\mathcal P$ 为由
$$
                    A\times(d,e],\qquad A\in\mathcal F_d
$$
生成的可预测集族，$d,e$ 为二进网格点。所有读数在结束后可补零。则 $X_t$ 和 $\mathbf1_E(t)$ 在 $\mathbb E\mathbf1_{\{0<t<T\}}dt$ 下有 $\mathcal P$ 可测版本，由已过部分的左侧微分及可数交即得。对任意有界 $\mathcal P$ 可测过程 $J_t$、有界可测空间函数 $\psi$，
$$
 \boxed{\quad
    \mathbb E\int_E J_t\psi(B)\,dt
       =\mathbb E\int_E J_t P\psi(X_t)\,dt
       =\mathbb E[\mathbf1_H J_T P\psi(B)] .
       \quad}                                                       \tag{1}
$$
中间使用 $dt$ 版本，在 $J_T$ 处取原可预测函数。确实对上述矩形先用[补偿式 (1)](lastclock.md#结论)，分别取终点测试 $\psi$、位置测试 $P\psi$。$P$ 是概率核，$P\psi$ 连续于 $D$，由局部一次平移连续性。时间边界按 $\mathbf1_H$ 计无原子，由补偿式在常空间测试上即得。单调类给出 (1)；取 $\psi=1$ 说明 $J_T$ 在 $H$ 上不受前述版本选择的影响。

记 $V(t)=\int_{E\cap(0,t)}du$，$V=V(T)$。则
$$
       \lim_{h\downarrow0}
          \frac{V(T)-V((T-h)_+)}h=\mathbf1_H
               \quad\text{几乎处处}.                               \tag{2}
$$
事实上 $V(t)$ 连续可预测，左侧微分等于一的事件是关于 $(\omega,t)$ 的可预测集，在 $E$ 的几乎每一时刻成立。用 (1) 取 $\psi=1$ 即到达 $H$ 上的终点。在 $H^c$ 上 $E$ 与 $T$ 本来就有正间隙。这说明只看已过的共同常规时间就足以从左侧识别终点的两类。

## 格点真实预报的绝对误差

在格点上仍按 $w$ 增加的钟读取真实桥。写 $T_s$ 为该钟全长，$I^s_t$ 为已除以 $s$ 的位置，$B_s$ 为终点。令
$$
             N_t^s=\mathbb E_t^s\psi(B_s)
$$
为给出当前全部微观资料的预报，结束后用实际值延伸。这里 $\psi$ 先取连续有界函数。在各网格报告同时保留 $N^s_a$，极限记作 $N_a$。格点在时刻 $t$ 的一次停留中途也不预读其剩余长度。走不到的钟点用整路报告。

对网格宽 $h=2^{-n}$，令 $a_h(t)$ 为严格在 $t$ 左边的最近网格点。在 $a_h(t)$ 的原始报告上看当前格点的标签 $\theta^{a_h(t)}$，令
$$
       e_{s,h,\epsilon}(t)
            =\mathbf1_{\{\theta^{a_h(t)}_{s I^s_t}>\epsilon\}} .
$$
按先 $s\to\infty$、再沿共同无原子截点 $\epsilon\downarrow0$、最后 $h\downarrow0$ 的次序，在所定共同子列上有
$$
 \boxed{\begin{aligned}
    &\mathbb E\int_0^{T_s}e_{s,h,\epsilon}(t)
                          |N_t^s-P\psi(I^s_t)|\,dt\longrightarrow0,\\
    &\mathbb E\int_0^{T_s}(1-e_{s,h,\epsilon}(t))\,dt
                                      \longrightarrow\Pr(H^c).
 \end{aligned}}                                                     \tag{3}
$$
第一行可按上极限读。尤其可作足够慢的对角选择，在格点用一份真实前缀筛选同时得到任意给定可数族连续终窗的结论。对有界历史筛选不用另加复杂度费用。

确实格点上 $N_t^s$ 是有界鞅，故
$$
 \mathbb E\int_0^{T_s}|N_t^s-N^s_{a_h(t)}|^2\,dt
                      \le h\|\psi\|_\infty^2 .
$$
每格放开活路限制后用两端的二次矩之差，累加望远镜即可。代入网格预报，固定 $h$ 后前两步取限得到
$$
           \mathbb E\int_0^T r_{a_h(t)}(t)
                     |N_{a_h(t)}-P\psi(X_t)|\,dt .
$$
用紧子盒穷竭处理空间边界，网格点没有时间质量，大时间截断用总时间矩。$r_a$ 是[标签密度](lastclock.md#共同标记和单调性)。对 $d\le a$ 的各份有界格点报告作联合测试，取限可知 $N_a$ 在 $a<T$ 时仍为 $\psi(B)$ 给定 $\mathcal F_a$ 的条件均值。这里若 $T=a$ 上实际是否走完出现歧义，可直接用下述带时间的版本。网格上保留格点报告的全部极限量，包括是否已结束的极限位，不以 $T=a$ 另判。由有限图的报告测试和单调类，$N_a$ 在整个样本上是此报告族的条件均值。

因此当 $a_h(t)\uparrow t$ 时，$N_{a_h(t)}$ 在有限时间截断内对 $\mathbb E\,dt$ 趋于 $\psi(B)$ 在 $\mathcal P$ 上的条件均值。具体地，按网格把每一格乘到左端的报告族，得到递增的子族并生成 $\mathcal P$。而 $r_{a_h(t)}(t)$ 在活路上递减到 $\mathbf1_E(t)$，由 (1) 得所示积分趋零。第二行只取标签测度的质量再用[共同上界 (2)](lastclock.md#结论)。同一证明还表明，若上述逐次极限中略去的平均长度趋零，就得到未筛选的终窗预报和[一访绝对连续性](../frame/column.md#尚未消去的量)。

## 缺失项都以坏终点计费

对有界非负测试 $\phi_1,\ldots,\phi_n,\psi$，置
$$
    g_{n+1}=\psi,\quad g_i=\phi_i P g_{i+1},\qquad
    Z_k(t)=\int_{\substack{t_1<\cdots<t_k<t\\t_i\in E}}
                        \prod_{i=1}^k\phi_i(X_{t_i})\,d\mathbf t,
             \qquad Z_0=1 .
$$
连续的累计量 $Z_k$ 都是可预测的。逐次取 (1) 得
$$
  \boxed{\quad
   \mathbb E[Z_n(T)\psi(B)]
      +\sum_{k=0}^{n-1}\mathbb E[\mathbf1_{H^c}Z_k(T)g_{k+1}(B)]
                   =\mathbb E g_1(B) .
       \quad}                                                       \tag{4}
$$
事实上用 $J_t=Z_{j-1}(t)\phi_j(X_t)$ 时，(1) 的末端须取 $\phi_j(B)$。可先在网格矩形上直接用原补偿式，保留位置乘子，再以单调类延伸 $Z_{j-1}$，于是得到
$\mathbb E Z_j(T)g_{j+1}(B)=\mathbb E\mathbf1_H Z_{j-1}(T)g_j(B)$。
也可将 (1) 中的 $J$ 只取 $Z_{j-1}$，保留补偿式本来就有的两处空间乘子。截断由总时间矩去掉。递推便得 (4)。

右端正是[全部指定次序 (7)](../frame/column.md#尚未消去的量)乘 $w$ 以后的参考值，因为 $B$ 的密度是 $hf$。所以只读 $E$ 时所有阶、每一种次序均由参考测度支配。$H^c$ 上的缺失项仍保留常规前段及真实终点，不涉及最后一段的未知路径。特别，任意固定阶在有界测试上的误差至多 $C_n\Pr(H^c)^{1/2}$ 乘各测试的最大模之积。把 $E$ 换回全时间也有同阶误差，因多出部分至多为固定倍的 $T^{n-1}(T-V)$，用 $0\le T-V\le T$、$\mathbb E(T-V)=\Pr(H^c)$ 和高矩即可。

## 一种指数读数

由 (1) 令 $J_t$ 为 $V(t)$ 的有界函数，有
$$
         \Pr\{H,V\in du\}=\Pr\{V>u\}\,du,\qquad
         \Pr\{V>u\}
             =e^{-u}\left(1-\mathbb E[e^V;\ H^c,V\le u]\right)
                    \quad(u\ge0).                                  \tag{5}
$$
第二式是在尾分布的测度导数上乘 $e^u$，零处的坏终点原子也计入。特别 $\mathbb E[e^V;H^c]\le1$。

再令 $v$ 是有界非负空间函数，$V_v(t)=\int_{E\cap(0,t)}v(X_u)\,du$，$V_v=V_v(T)$。用 $e^{-V_v(t)}v(X_t)$ 作前段读数，如 (4) 在末端保留 $v(B)$。对任意有界 $\psi$ 得
$$
       \boxed{\quad
       \mathbb E[e^{-V_v}(\psi+vP\psi)(B)]
           =\mathbb E\psi(B)+
                      \mathbb E[\mathbf1_{H^c} e^{-V_v}(vP\psi)(B)] .
               \quad}                                              \tag{6}
$$
这一步只用有界函数的积分，不要求正指数矩在大剂量下存在。
