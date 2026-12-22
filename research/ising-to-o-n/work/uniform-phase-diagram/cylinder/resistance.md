# 单层选向以后各个带内的电阻

沿用[单层场](pin.md)的有限长柱、$s<0<t$、$H=2^{4k}$ 和角表。令 $\zeta=2^{-k}$，取
$$
        \delta=2^{-j},\quad k\le j\le 2k,\qquad
        l=\lfloor\delta A\rfloor,\qquad
        B_\delta=\{i: |i_3|\le4l\},\quad
        R_\delta=\{i:l\le i_3<2l\}.
$$
第三坐标是整数层号。总是先固定 $k$ 送 $L\to\infty$，再送 $k\to\infty$。取 $k$ 充分大，涉及的带均严格在两端探针间。以下为研究推导，待复核。

## 结论

存在[输运式 (5)](pin.md#二单调事件的导数只付一次)允许的两种单调事件，其交记为 $G$，使
$$
 \begin{gathered}
      \limsup_L\mu(G^c)\le C e^{-c/\zeta},\qquad
      \operatorname{av}_{\Lambda_0}x,\ \operatorname{av}_{\Lambda_0}y
                           \ge c\quad\text{在 }G\text{ 上}.
                                                                    \tag{1}
 \end{gathered}
$$
可给每条无向边取正权 $D_e$，令 $p=1.01$。对 $B_\delta$ 或 $R_\delta$ 内边集 $E$，
$$
 \boxed{\begin{aligned}
      \sum_{e\in E}D_e^{-1}|\nabla_e f|^2
          &\le C\sum_{\operatorname{dist}(b,E)\le 10}
                            c_b|\nabla_b f|^2,\\
       \lim_{L\to\infty}
               \mu\!\left[\mathbf1_G
                     (\operatorname{av}_{e\in E}D_e^p-C)_+\right]&=0 .
 \end{aligned}}                                                       \tag{2}
$$
第一式对任意格点函数 $f$ 逐样本成立。常数可依赖有序点，不依赖 $k,j$。第二式以去掉超出定值部分后的期望表述，便于和任意相关的有界读数合用。

## 一　强场下选到的方向

写 $\mathbb P$ 表示实际加场自旋律。令 $\mathcal U$ 为在 $|i_3|\le6\zeta A$ 各层，两根坐标各自的整层平均都大于 $4d$，其中 $d>0$ 为只依赖 $m$ 的充分小常数。则
$$
                      \limsup_L\mathbb P(\mathcal U^c)
                                     \le C e^{-c/\zeta}.            \tag{3}
$$
确实，任一无场过程极限都支撑在半径 $m$ 的圆上，初角均匀。在有限层上加场只须在该极限上乘有界连续密度再归一。除去两端的场只改固定倍。零层的权为 $\exp(Hm e\cdot n(0))$，将方向留在对角线附近的代价由指数直接给出。共同旋转不变的事件在只加零层场时概率不变。由[层差的指数矩](chord.md#一时间尺度和二阶系数)，极限增量在两个时刻间有方差参数为常数乘时间差的次高斯尾。因此长 $12\zeta$ 的区间内振荡超过固定小常数的概率至多为 $C e^{-c/\zeta}$。例如在逐次二分的第 $a$ 级给每个增量留常数乘 $2^{-a/4}$ 的容差，对 $O(2^a)$ 个增量求和即可。选择正余量后由过程收敛给出 (3)。

下面用两种局部估计。第一种是对固定有界连续局部函数 $F$，令 $\nu_n$ 为沿 $n$ 的有序纯态。每个带内，按层读水平平移平均时，
$$
  \mathbb E_h\operatorname{av}_{r}
       \left|\operatorname{av}_{i_3=r} F_i-\nu_{\widehat S_r}(F)\right|
                          \longrightarrow0 .                        \tag{4}
$$
这里 $r$ 遍历相应整数层，$\widehat S_r$ 表示该层平均的单位方向，零值任取。无场下正是[每层的纯态替换](deletion.md#二每层的剩余平方)的论证，固定 $k$ 后改变测度只付固定常数。有限支撑的有界 Borel 函数也成立，对乘积先验作连续逼近即可，因有限窗相对密度有一致上界。对有一致更高矩的局部读数可先截断。$F$ 可同时用到多层。这里不需要各层之间独立。

第二种是以 $i$ 为中心的三维盒 $Q_R(i)$，$1\le R\le C_k\log A$。只考虑 $i$ 在 $B_\zeta$ 及其固定倍数以内且与 $|i_3|=6\zeta A$ 有宏观间距。对第一坐标有
$$
   \mathbb P\!\left(\mathcal U,\,
             \operatorname{av}_{Q_R(i)}S^1\le2d\right)
                        \le C\exp(2H-cR).                           \tag{5}
$$
第二坐标相同。在无场柱上用[周期高斯支配](../../continuity/scalar-variance/signal.md#边位移)的向量版本，对盒平均减去同一批层均值的平均使用。此差剔除了横向零频，负一次范数平方至多 $C/R$。具体地，时间频率积分给横向乘子 $C/|p|$，时间平均的乘子模至多一。横向 $|p|\le1/R$ 的非零频直接求和，其余用 Parseval，见[层均值比较](../../phase-diagram/layer.md#一层均值给上界)。无穷长柱由偶环面极限得到，再按有限柱的密度比和总场强给出 (5)。对每个固定 $R$，(4) 中角度满足 $m n_1\ge 3d$ 时，局部坏盒的纯态概率还有一致上界 $C e^{-cR}$，由[纯态指数矩 (4)](../../continuity/scalar-variance/projection.md#共享环境的两份符号)得出。这里去掉了 $e^{2H}$。

## 二　由邻近的强点控制单点

只写第一色。把第 $i$ 点振幅 $a_i$ 改成一再求该色符号均值，记为 $\widetilde M_i$。它对所有角度不增。并且
$$
            c_\beta\,\widetilde M_i\le M_i/a_i
                      \le C_\beta\,\widetilde M_i .                 \tag{6}
$$
确实，在删去 $i$ 后对 $D=h_i/\sqrt2+\beta\sum_{l\sim i}a_l\sigma_l$ 取均值，$M_i$ 是 $\sinh(a_iD)$ 与 $\cosh(a_iD)$ 两均值之比。$D$ 有统一界，$D$ 的奇次矩非负且至多为常数的相应次幂乘 $\mathbb E D$。后一项也可直接用非负场 Ising 的配对上界，或如下证明。展开奇数个符号的乘积，在带正鬼点的开簇图上要有至少一个插入点接鬼，故其期望至多为这些点的均值之和。常数场可当成鬼点本身。于是 $M_i/a_i$ 和 $\widetilde M_i$ 都与 $\mathbb E D$ 同阶。取 $L$ 充分大后 $h_i\le1$。

取固定数
$$
              p_0=2.96<p_1<p_2<3 .
$$
以下取整数 $r$ 充分大，$r\le C_0\log A$，$C_0$ 为固定的大常数。令 $Q=Q_{\lceil K r\rceil}(i)$，$K$ 稍后取定。存在只读 $2Q$ 内振幅的坏事件 $F_{i,r}$，使
$$
 \begin{split}
       \{\log(1/\widetilde M_i)>r\}
           &\subset F_{i,r}\ \cup\
                       \{\operatorname{av}_{Q}x<d\},\\
       \mathbb P(F_{i,r}),\quad
              \sup_n\nu_n(F_{i,r})&\le C e^{-p_2 r} .               \tag{7}
 \end{split}
$$
概率界在 $r$ 足够大、$L$ 足够大时统一，$K$ 选定后常数固定。说明如何从[冻结自由距离和六路平均](../../continuity/stem.md)得到这一局部版本。

写 $D_a(l,w)$ 为 $2Q$ 内第一色自由符号二点的负对数，$h_l^*=\log(1/x_l)$。由该文 (5)，
$$
           |h_l^*-h_w^*|\le D_a(l,w)+\log(1/a_l)+\log(1/a_w)
                            \quad(l,w\in Q).
$$
将右侧在所有有序点对上平均，超过任意固定 $\epsilon r$ 的概率至多 $e^{-P r}$，其中 $P$ 可任意预先指定。事实上若不然，取 $r\to\infty$ 的违例列，以该事件条件化。[指数代价论证 (6)](../../continuity/stem.md#二指数代价的事件不能产生体积阶的对数差)给出右侧平均除以 $r$ 依均值趋零。该证明只在大盒内部用 DLR 和一致单点密度，在这里 $2Q$ 嵌入圆柱且场强一致趋零。具体地，给同色不接触的固定局部更新作条件独立集中，代价 $e^{-c|Q|}$，条件化后仍得平移平均的局部极限为零场平移不变 Gibbs 态。对数振幅的尾由同一单点密度界去掉。固定步长时，只用 $2Q$ 以内含该步的小自由盒上界其代价。再扩大这个小盒，使用该文 (4) 的自由距离次线性，沿三段坐标路平均即得。这也适用于任意变化的 $\nu_n$。

从 $i$ 用该文[第三节](../../continuity/stem.md#三起点的六路平均)的六组路，半径 $\lfloor\eta r\rfloor$。记 $p_w$ 为随机选路使用非起点 $w$ 的概率，$\sup p_w\le1/6,\ \sum p_w\le3\eta r$，终点在六个各占 $Q$ 固定比例的子盒上均匀。由逐边下界和 (6)，
$$
      \log(1/\widetilde M_i)\le C+C_\beta\eta r+
                  2\sum_w p_w\log(1/a_w)
                     +\operatorname{Avg}_{l\ {\rm 终点}} h_l^* .
$$
对 $p_2<p_3<3$，求和项含因子二的 $p_3$ 指数矩至多为 $e^{C_{p_3}\eta r}$。若盒均值至少 $d$，则至少固定正比例点有 $x_l\ge d/2$。前述点对平均不超过 $\epsilon r$ 时，末项至多为 $C_d+C_{K,\eta,d}\epsilon r$。先选 $\eta$ 小再选 $\epsilon$ 小，取 $P>3$，以点对代价和六路对数代价的两个例外作 $F_{i,r}$，即有 (7)。所有试验都是有限振幅读数。

## 三　只在角表上截断

取 $K$ 大到 (5) 和相应纯态界中 $cK>p_2+2$。对每个 $B_\delta$ 同时考察其向外增厚二十层后的区域 $B^+_\delta$。固定足够大的 $r_0$，则除了上极限概率至多 $Ce^{-c/\zeta}$ 外，实际自旋满足 $\mathcal U$，且对每种颜色、每个带及 $r_0\le r\le C_0\log A$，在 $B^+_\delta$ 中
$$
 \operatorname{av}_i\left(\mathbf1_{F_{i,r}}+
          \mathbf1_{\{\operatorname{av}_{Q_{\lceil Kr\rceil}(i)}
                             S^1\le 2d\}}\right)\le e^{-p_1 r}.     \tag{8}
$$
第二色用 $S^2$。确实对固定 $k$ 和任意有限批 $r$，由 (4)、(7) 和纯态坏盒界，$\mathcal U$ 内违例的概率趋零。对从 $r_*$ 起的尾部，由 (5)、(7) 及 Markov 不等式，违例概率至多
$C(k+1)e^{2H}\sum_{r\ge r_*}e^{-(p_2-p_1)r}$。固定 $k$ 让 $r_*\to\infty$ 即可。这一步允许先取大的有限观测半径，不需控制纯态替换的收敛率。

在给定角表后，若上述好自旋事件的条件概率至少为 $1-\epsilon_0$，则 $\operatorname{av}_{\Lambda_0}x,\operatorname{av}_{\Lambda_0}y\ge d$，只需 $\epsilon_0$ 充分小。若某盒 $\operatorname{av}_{Q}x<d$，因 $|S^1|\le1$，给定角表后实际盒均值小于等于 $2d$ 的条件概率至少为 $d/(1+2d)$。取 $\epsilon_0$ 比该数的一半还小，在好自旋事件内仍至少有一半的这个下界。于是将 (8) 乘好事件指标后取条件均值，再用 (7)，对每个带、每种颜色都有
$$
       \operatorname{av}_{i\in B^+_\delta}
                  \mathbf1_{\{\log(1/\widetilde M_i)>r\}}
                                      \le C_d e^{-p_1 r}.
$$
取 $C_0$ 足够大，在最大的 $r$ 此界比点数的倒数小，因而没有更大值。对 $r$ 求和得到统一的 $p_0$ 阶逆矩平均界。

现定义 $G_-$ 为 $\operatorname{av}_{\Lambda_0}x\ge d$ 且每个 $B_\delta^+$ 上 $\widetilde M_i^{-p_0}$ 的平均至多为上述固定常数。$G_+$ 用第二色及其重置后的 $\widetilde N_i$ 定义。由铁磁 Ising 的单调性，两个事件有指定的相反单调性。前述条件概率未达 $1-\epsilon_0$ 的角表由 Markov 不等式至多损失固定倍的坏自旋概率，证明 (1)。特别不必对条件磁化本身求导。

## 四　六条绕路

沿用[并联绕路](../../continuity/stem.md#四邻边的并联绕路)，对每条边 $e$ 取六条给出的固定短路，令 $D_e$ 为一加以 $c$ 为电导时这些路中最小的串联电阻。第一式 (2) 来自沿路 Cauchy 和使用次数有界。若把 $c$ 换成 $c^0_{ij}=a_i^2 b_j^2+a_j^2 b_i^2$，记相应值为 $D_e^0$。由 (6)
$$
     D_e\le C D_e^0\max_{i\in U_e}\widetilde M_i^{-1}
                       \max_{i\in U_e}\widetilde N_i^{-1},
$$
其中 $U_e$ 是六条路的点集。上述并联估计只用单点密度，给出 $\Pr(D_e^0>r)\le Cr^{-7/2}$，因为每条路上各要一条两端都小振幅的边，合起来至少七个点。故 $\operatorname{av}_E(D_e^0)^{3.4}$ 超过固定常数的正部的期望趋零，由 (4) 和一致可积性得到。

在 $G$ 上，其余两因子的 $p_0$ 次方的平均均一致有界。因 $2/p_0+1/3.4<1/1.01$，对空间平均用 Hölder 得到 (2) 第二式。这里把两个单色条件分别截断，保留了角度分部积分所需的单调性，见[单调截断 (4)](pin.md#二单调事件的导数只付一次)。
