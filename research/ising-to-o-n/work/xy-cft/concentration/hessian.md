# 任意偶读数的二阶导数比较

**研究推导，待复核。** 取任意有限零场铁磁 XY 图，写自旋为 $(X_i,Y_i)$。下面把任意两个整体反号偶的光滑函数的协方差控制在荷二的四腿函数内。用到[两种符号的条件分解及振幅正关联](../../embedding/gram.md)和簇上二次差分。维数、度数和报告剂量均无限制。这给出[弱剂量局部读数](white.md)的普通二端部分在强剂量下的替代估计。

## 定理

记 $t_i,w_i\ge0$，$X_t=\sum_i t_iX_i$，其余类似，$D_t=X_t^2-Y_t^2$。在自旋坐标所在实立方体上，设实函数 $H,F$ 关于整体反号为偶，二次连续可微，且对任意 $a,b=1,2$，
$$
             |\partial_{ia}\partial_{jb}H|\le t_i t_j,\qquad
             |\partial_{ia}\partial_{jb}F|\le w_i w_j.
$$
则
$$
 \boxed{\qquad
   |\operatorname{Cov}(H,F)|\le\tfrac12 E[D_t D_w].
 \qquad}                                                            \tag{1}
$$
若一端对两条坐标反射各自为偶，系数可取 $1/4$。若 $H$ 只读第一坐标，则
$$
 \boxed{\qquad
   |\operatorname{Cov}(H(X),F(X,Y))|
           \le \tfrac14 E[X_t^2(X_w^2-Y_w^2)]
           =\tfrac18 E[D_tD_w].
 \qquad}                                                            \tag{2}
$$
后一情形对 $F$ 只需两种同色二阶偏导界。两类式子均允许支撑重叠。由共同内部旋转及[异号配对](../../sector/matching.md)，
$$
     E[D_tD_w]=\tfrac12 E[(X_t+\mathrm iY_t)^2(X_w-\mathrm iY_w)^2]
                    \le \left(\sum_{ij}t_iw_j E[s_i\cdot s_j]\right)^2. \tag{3}
$$
两条配对都必须跨端。

## 给定振幅及簇

给定 $r_i=|X_i|$，写 $u_i=\sqrt{1-r_i^2}$。两色符号为独立零场 Ising，耦合分别为 $J_{ij}r_i r_j$、$J_{ij}u_i u_j$。独立作各自的 FK 展开，记两张开放边集为 $A,B$。令 $\mathcal C=(r,A,B)$，按 $r,A$ 增、$B$ 减的序。这个联合律正关联。确实振幅的边缘密度是相对乘积先验的两个 Ising 配分函数之积，其不同坐标对数混合导数非负，由 Griffiths 第一、第二不等式得到，第二种坐标同时反向。于是振幅满足 FKG 格条件。给定振幅后两张 FK 图独立、分别正关联，随各自耦合递增。对两个递增函数先取条件协方差，再对随 $r$ 递增的两个条件均值用正关联即可。

给定 $\mathcal C$ 后，每簇独有一个公平符号，全部相互独立。对第一色簇 $C$ 置 $t_C=\sum_{i\in C}t_i r_i$，第二色簇则用 $u_i$，$w_C$ 类似。记
$$
  Q_1(t)=E[X_t^2\mid\mathcal C]=\sum_{C\text{ 第一色}}t_C^2,
  \qquad Q_2(t)=E[Y_t^2\mid\mathcal C]=\sum_{C\text{ 第二色}}t_C^2,
  \qquad \bar H=E[H\mid\mathcal C].
$$
则两函数
$$
        \tfrac12\big(Q_1(t)-Q_2(t)\big)\ \pm\ \bar H                 \tag{4}
$$
均递增。若 $H$ 只读第一色，可直接略去 $Q_2(t)$。

先固定簇与第二色振幅，在扩大第一色 $r_i$ 时，若 $i\in C$，则 $\partial_{r_i}\bar H=E[\sigma_C\partial_{i1}H\mid\mathcal C]$，$\sigma_C$ 为簇的符号。把它的两个取值相减，沿该簇全部自旋在第一坐标的直线插值，用二阶偏导界，得绝对值至多 $t_i t_C=\partial_{r_i} Q_1(t)/2$。第二色减小的项同理。这里允许临时把两色的振幅看成独立变量，导数界正是在整个实立方体上给出的。

再固定振幅。合并第一色的两簇 $C,D$ 时，均值变化为其原来四种等概符号下的混合差
$$
       \tfrac14(H_{++}-H_{+-}-H_{-+}+H_{--})
$$
对其余符号的平均。沿两簇插值，绝对值至多 $t_C t_D$，恰为 $Q_1(t)/2$ 的增量。第二色把合并倒过来。由此得 (4)。

对 $F$ 同理。令 $R(t)=Q_1(t)-Q_2(t)$，只读一色时改用 $Q_1(t)$。由 (4) 和正关联，相同符号组合及相反符号组合分别相加，得到
$$
         |\operatorname{Cov}(\bar H,\bar F)|
                     \le \tfrac14\operatorname{Cov}(R(t),R(w)).      \tag{5}
$$

## 簇符号上的混合差

给定 $\mathcal C$，写 $H=\sum_S h_S\prod_{C\in S}\sigma_C$ 为独立簇符号的 Walsh 展开，$F$ 的系数记为 $f_S$。奇数阶为零。对任意两不同簇，按上面的混合差再用 Parseval，
$$
       \sum_{S\supset\{C,D\}}|h_S|^2\le t_C^2t_D^2 .
$$
每个非空偶阶系数至少含一对簇。故
$$
  |\operatorname{Cov}(H,F\mid\mathcal C)|
      \le\sum_{C<D} t_C t_D w_C w_D.                                 \tag{6}
$$
若一端分别对两轴反射为偶，则共同有贡献的系数在两色上各含偶数个簇，每个非空系数至少含一对同色簇，只须把 (6) 限制在同色对。若 $H$ 只读第一色，还只须第一色簇对。

同色和恰为 $\operatorname{Cov}(D_t,D_w\mid\mathcal C)/4$。这是因为第一色的符号二次型在 $\{C,D\}$ 上系数为 $2t_Ct_D$，第二色则多一个负号，两端相乘后又为正。只取第一色时对应 $\operatorname{Cov}(X_t^2,D_w\mid\mathcal C)/4$。混色和恰为 $E[X_tY_t X_wY_w\mid\mathcal C]$，平均后由共同旋转 $\pi/4$ 等于 $E[D_tD_w]/4$。合并 (5) 与 (6)，用全协方差公式，证得 (1) 及两项改进。

## 分块报告的剂量

令 $L=\sum_{i,a} a_{ia} s_i^a$ 表示任意多个线性报告的向量，即 $a_{ia}$ 为实向量系数并对 $i,a$ 求和。若 $H$ 是绝对值不超过一的偶读数在 $L+Z$ 上对独立标准高斯 $Z$ 的平均，则由高斯密度的二阶导数
$$
          |\partial_{ia}\partial_{jb} H|
                 \le \sqrt{2}\, |a_{ia}|\,|a_{jb}|.
$$
所以 $t_i=2^{1/4}\max_a |a_{ia}|$ 即可。维数及剂量不受小量限制。若报告有限维、各坐标是有界紧支磁窗，则沿格距极限以它们的欧氏范数上盖逐点系数，(3) 用真实二点传递。允许报告无独立高斯，只要所取读数本身满足同阶导数界。

例如在协方差 $\delta_{ab}|x-y|^{-q}$ 的标度极限内，$q=2\Delta<3$，取 $d=1+|z|_\infty$，$s\le d/32$，在 $Q_s(z)$ 内读至多 $C M^3$ 个带噪小格，每格半径 $s/M$，覆盖重数有界，每格有固定多个窗，物理测试绝对值至多 $C(s/M)^{\Delta-3}$。探针取固定有界紧支磁余弦 $F$。高斯剂量任意固定，则任意有界偶报告 $H$ 对探针满足
$$
       |\operatorname{Cov}(H,F)|
             \le C_F \|H\|_\infty M^{6-2\Delta}
                                 d^{-q}(s/d)^q .                    \tag{7}
$$
确实 $t(x)$ 在此盒至多是 $C (s/M)^{\Delta-3}$，而 $\int w(y)|x-y|^{-q}\,dy\le C_F d^{-q}$。取平方得到 (7)。尚未在此估计中给空间镜奇的一阶增益，也未处理每格无限维白噪声在强剂量下的导数费用。
