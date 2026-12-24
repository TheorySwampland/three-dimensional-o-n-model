# 磁布朗报告只读长度时保留全部宽纪录的相对质量

**研究推导，待复核。** 三维最近邻铁磁单位球面，任意固定整数 $N\ge2$，取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$。本页使用[二荷盒平均的一次阶数估计](moment.md)，不需磁场 Wick、振幅 FKG 或时间上指数严格小于二。与[稀疏泊松报告](likelihood.md)相比，改读各点磁布朗报告向量的长度。保留指定臂不接场腿的解释，代价是没有读出报告方向。

## 试验与结论

置 $m_s=s^3 b_s$，$b_s^2=\langle z_0^2\bar z_{s e_1}^2\rangle$。大参数 $R$，固定 $\epsilon>0$。在至多 $C\log R$ 个预定盒上分别给一份非负剂量。每盒可平移，半径 $S$ 在 $[R^\epsilon,R]$ 内，逐点剂量至多 $C/m_S$。允许重叠。只要求
$$
              m_l\le C m_S \qquad(1\le l\le S).                    \tag{1}
$$
例如任何指数 $\rho<3$ 的宽二荷纪录都可用。原无限体积的 $b_s$ 用来选取剂量。试验可在充分大的偶周期图完成，也可在原极限态读报告。

分自旋为 $A,B$ 两块，维数 $d,N-d$，$1\le d<N$，$a_i=|s_i^A|^2$。取确定非减连续时钟 $V_i(t)$，$0\le t\le1$，从零到上述逐点合计剂量 $v_i$。给定真自旋后分别取独立标准 $d$ 维布朗运动 $W_i$，在每个报告点观察
$$
          |H_i(t)|,\qquad H_i(t)=2V_i(t)s_i^A+W_i(2V_i(t)).
$$
记 $\mathbb E_t$ 为给定截至 $t$ 全部长度报告的条件均值。给定振幅以后这些报告与自旋方向独立。允许额外随机性，但给定自旋后与布朗噪声独立。

对任一预定读数 $F$，假定 $\mathbb E F=1,\ 0\le F\le R^{C_0}$。则有固定 $\gamma>0$，对任意 $M>0$，
$$
       \boxed{\quad
      \Pr\{\sup_t|\mathbb E_t F-1|>R^{-\gamma}\}
                           \lesssim_M R^{-M}.
            \quad}                                                  \tag{2}
$$
常数可依赖 $C_0$ 及上述几何常数。可同时用于任意预定的多项式多份试验和读数，再以固定幂代价筛选。几何或 $F$ 可在格距之间变化。本页不把上确界取到看到报告以后才指定的任意读数上。

## 一盒上可用的高矩

对任一盒 $D$ 和任意确定实权 $|c_i|\le1$，记 $q_i=a_i-d/N$。则对所有整数 $h\ge1$，
$$
        \boxed{\qquad
             \left\|\sum_{i\in D} c_i q_i\right\|_{2h}
                       \lesssim h S^{3/2} m_S^{1/4}.
               \qquad}                                              \tag{3}
$$
事实上[二荷盒平均 (3)](moment.md#三维端点)的 $B(s)$ 在 $1\le s\le 2S$ 时至多为 $C\min(s^{-1},m_S/s^3)$。前者由 $b_l\lesssim g_l\lesssim 1/l$，后者由 (1)，大于 $S$ 时再用轴值不增。故
$$
            L_S\lesssim 1+\sum_{s\le 2S,\ s\ {\rm 二进}}
                               \min(s,m_S/s)
                       \lesssim \sqrt{m_S}.
$$
任意符号权用角度正展开先取模，逐项放大到整个盒常数一。按无迹二次型分解为有限个二轴平方差，便得 (3)。在周期图上只须先保证[反端核 $h_\nu$](moment.md#用同一反源盖住全部反端)满足上述上界的固定倍数，随后可在同一图上用全部 $h$。

## 与各点独立的参考报告比较

各点真自旋先验独立取 Haar，报告通道不变，所得整份报告律记为 $\mathbb P_0$。真自旋按临界态且先按 $F$ 倾斜时，报告相对 $\mathbb P_0$ 的密度记为 $\Lambda_F$。取 $F=1$ 给未倾斜的真空报告密度 $\Lambda_1$。

设 $\Phi_d(t)$ 为单位 $d$ 维球面第一坐标的实指数矩。对于 $v_i>0$，写 $y_i=|H_i(1)|/\sqrt{2v_i}$。在给定 $a_i$ 后，终端报告相对标准 $d$ 维高斯长度律 $\nu_d$ 的密度为
$$
    g_v(a,y)=e^{-v a}\Phi_d(\sqrt{2va}\,y),\qquad v=v_i.
$$
这也是整段长度报告相对无信号长度过程的密度。确实在完整向量报告上漂移的似然为 $\exp(s_i^A\cdot H_i(1)-v_i a_i)$。无信号时给定全部长度后，末方向仍均匀，取条件平均即得。令
$$
    \bar g_v(y)=\mathbb E_{\rm Haar}g_v(a,y),\qquad
    r_v(a,y)=g_v(a,y)/\bar g_v(y).
$$
删去 $v_i=0$ 的点，则
$$
                 \Lambda_F=\mathbb E\Big[F\prod_i r_{v_i}(a_i,y_i)\Big],
                                                                    \tag{4}
$$
右侧在原输入上取期望。下面证明对某个 $\eta>0$、任意固定偶数 $k\ge2$，
$$
             \mathbb E_0|\Lambda_F-1|^k
                             \lesssim_{k,C_0} R^{-\eta k}.         \tag{5}
$$

### 单点的副本项

取 $k$ 份独立输入，振幅记为 $a^j$。对于 $J\subset\{1,\ldots,k\}$，置
$$
    B_J(v)=\int\prod_{j\in J}r_v(a^j,y)\,\bar g_v(y)\,d\nu_d(y),
    \qquad
    P_I(v)=\sum_{J\subset I}(-1)^{|I|-|J|}\log B_J(v).
$$
这里集合求和包含全集。$\log B_J=\sum_{I\subset J}P_I$，空集和单元集的 $P_I$ 都为零。所有单点量可在 $v\ge0$ 的固定小区间作任意固定阶的 Taylor 展开，余项对振幅一致。确实 $\bar g_v\ge e^{-v}$，$\Phi_d$ 偶，$g_v$ 的各固定阶 $v$ 导数在此区间由 $C_h(1+y^{2h}) e^{C y}$ 上控，按指数级数逐项求导即可。有限乘积仍可积。$B_J(0)=1$，取对数无碍。

由
$$
             r_v(a,y)=1+v(a-d/N)(y^2/d-1)+O_y(v^2)
$$
及 $\int (r_v(a,y)-1)\bar g_v(y)\,d\nu_d(y)=0$，得到下述三点。

* $P_I$ 的 $v$ 次数至少为 $|I|$。事实上 $B_J-1$ 可按使用了哪些 $r_v-1$ 展开，每个集合的最低次数至少为集合大小。取对数后，每项涉及的指标的并集大小仍不超过次数。对 $I$ 作交替和时，只留下并集正好是 $I$ 的项。
* $|I|=2$ 时，二次和三次项的每一项都含某一份 $q^j=a^j-d/N$ 作一次因子，其余因子有界且不读这份振幅。因为两份 $r_v-1$ 中至少一份只用一次系数，$\log B_I$ 与 $B_I-1$ 从四次才开始不同。
* $|I|=3$ 时三次项是常数乘 $\prod_{j\in I}q^j$。

### 将每一种副本项在空间求和

记
$$
                P_I^{\rm tot}=\sum_i P_I(v_i;a_i^j,\ j\in I).
$$
先用未倾斜的独立输入。对某个固定 $\eta_0>0$，任意 $|I|\ge2$ 及所有整数 $h\ge1$，
$$
             \|P_I^{\rm tot}\|_{2h}
                  \le C_k h\,R^{-\eta_0 |I|}.                     \tag{6}
$$
把报告点逐个分给覆盖它的各盒中 $m_S$ 最小的一盒。于该盒 $v_i\lesssim (\log R)/m_S$。若 $|I|=2,3$，对次数 $l=2,3$ 的各项，固定除一份一次因子外的其它输入。按 (3) 它在这一盒的 $2h$ 阶范数至多
$$
         C_k h\,(\log R)^l S^{3/2} m_S^{1/4-l}.
$$
由[二荷逐点下界](../twoplane/current.md)，$m_S\ge S^{1-o(1)}$，所以 $l=2$ 已有 $S^{-1/4+o(1)}$，$l=3$ 有 $S^{-5/4+o(1)}$，此处对数用 $S\ge R^\epsilon$ 吸收。其余项直接取上确界，代价至多
$$
                C_k S^3\big(C\log R/m_S\big)^{\max(4,|I|)} .
$$
求和所有盒即得 (6)，例如可取 $\eta_0=\epsilon/64$，每个 $k$ 先固定。

对任意固定 $b<\infty$，由 (6) 的阶数只付一次 $h$，展开指数即有 $\mathbb E e^{b |P_I^{\rm tot}|}\lesssim_{k,b}1$，要求 $R$ 充分大。于是对每个固定 $l\ge1$，
$$
              \|e^{P_I^{\rm tot}}-1\|_l
                        \lesssim_{k,l} R^{-\eta_0 |I|}             \tag{7}
$$
仍在未倾斜独立输入下成立。

### 只留覆盖全部副本的项

对 (4) 的中心化 $k$ 次幂，在 $\mathbb P_0$ 下先按报告点独立积分，得
$$
 \begin{aligned}
   \mathbb E_0(\Lambda_F-1)^k
     &=\mathbb E\left[\prod_{j=1}^k F_j
          \sum_{J\subset[k]}(-1)^{k-|J|}
                         e^{\sum_{I\subset J}P_I^{\rm tot}}\right]\\
     &=\mathbb E\left[\prod_{j=1}^k F_j
        \sum_{\mathcal A:\,\cup_{I\in\mathcal A}I=[k]}
                         \prod_{I\in\mathcal A}(e^{P_I^{\rm tot}}-1)\right].
 \end{aligned}
$$
第二行的 $\mathcal A$ 只取大小至少二的子集构成的集合族。第一行中不在 $J$ 的那些 $F_j$ 独立且均值一。第二行把每个指数乘积按 $1+(e^P-1)$ 展开，交替求和消去所有未覆盖的族。

每一族的乘积由 (7) 和 Hölder 在任意固定 $l$ 阶上至多 $C_{k,l} R^{-\eta_0 k}$。再用 $\prod F_j$ 的 $l/(l-1)$ 阶范数至多 $R^{C_0 k/l}$，取 $l$ 足够大。族数只依赖 $k$，遂得 (5)，可取 $\eta=\eta_0/2$。

## 回到全部时刻

各时刻相对 $\mathbb P_0$ 的密度 $\Lambda_F(t),\Lambda_1(t)$ 是终端密度的条件均值鞅。由 (5) 和任意固定高阶 Doob，两者在全部时刻都与一相差至多 $R^{-\eta/2}$，除 $\mathbb P_0$ 概率 $O_M(R^{-M})$ 外。由 $\|\Lambda_1\|_2$ 有界及 Cauchy 也可在真空律得到同样的任意负幂尾。因为 $\mathbb E_t F=\Lambda_F(t)/\Lambda_1(t)$，略降指数得到 (2)。

这个比较还给出整份长度报告律与逐点独立 Haar 参考报告律的全变差为 $O(R^{-\eta})$，在上述任意预定的多项式倾斜下仍成立。若改为保留真实向量报告，单点密度从 $v^{1/2}$ 阶就开始变化，本页的幂次估计不再适用。
