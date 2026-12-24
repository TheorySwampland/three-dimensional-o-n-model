# 多项式小的历史与固定倍率的前方磁窗

**研究推导，待复核。** [远半空间比较](half.md)若逐窗支付稀薄筛选的总费用，需要幂次尺度间隙。本页把代价分到不同尺度。在三维最近邻球面模型、任意固定 $N\ge3$、[偶周期端点](../../continuity/endpoint.md) $\beta_*$ 和 W 下，**同一张**留侧余图在相距大固定倍率的另一侧，几乎全部所选尺度的磁矩仍为高斯值。即使筛选质量低到 $R^{-C}$，也能把失败概率压成任意负幂。这里的例外数量按二进指标计，倍率随容许的例外比例指定。

## 小相关与小亏损的联合使用

先在[小相关磁窗](array.md)的有限图上工作。取 $k$ 个非负窗 $f_i$，$X_i=\sqrt2s^1(f_i)$，$z_i=(s^1+\mathrm i s^2)(f_i)$，$G_{ij}=\langle X_iX_j\rangle$，$G_{ii}=1$。记
$$
       \delta=\max_i\sum_{j\ne i}\sqrt{G_{ij}},
       \qquad d_i=1-\tfrac13\langle X_i^4\rangle,\qquad
       \epsilon=\delta+\max_i\sqrt{d_i}.
$$
对任意预定 $M>1$，只要 $\epsilon\le c(M)$，有
$$
   \boxed{\qquad
        \sup_{\max |t_i|\le M}
        \left|\left\langle e^{\sum_i t_i X_i}\right\rangle
                      e^{-\sum_i t_i^2/2}\right|\le e^k ,
          \qquad t_i\in\mathbb C .
         \qquad}                                                   \tag{1}
$$
门槛与 $k$ 无关。这里和下文允许任意子表，(1) 的右边用子表的长度。

沿用 $P(p;q)=\langle\exp(\sum p_i z_i+\sum q_i\bar z_i)\rangle$ 和 $K_{ij}=-\partial_{p_i}\partial_{p_j}\log P$。在 $p=0$、$0\le q_i\le1$ 有有用的逐项界
$$
          \sqrt{K_{ij}}\le\sum_l q_l\sqrt{G_{il}G_{jl}} .         \tag{2}
$$
确实用[四标签交换](../../large-charge/labelexchange.md#三角不等式)在每个 $l,m$ 给出
$$
     \langle z_i z_j\bar z_l\bar z_m\rangle
         \ \ge\ \big(\sqrt{G_{il}G_{jm}}-\sqrt{G_{im}G_{jl}}\big)^2 .
$$
涂抹窗可用各权积下的二范数。乘 $q_lq_m/2$ 后求和代回 $K$ 即得。故 $\sqrt K$ 的非对角行和至多 $2\delta+\delta^2$，平方根仍逐项取。对角则用
$$
               K_{ii}\le(q_i+\delta^2)^2-(1-d_i)q_i^2 ,
$$
由 $\langle |z_i|^4\rangle/2=1-d_i$。所以初始最大行和至多 $C\epsilon$。

对 $h\in[0,1]^k$，$q=h/\sqrt2$，用[三阶界与积分比较 (4)–(5)](array.md#实稳定多项式的一项微分界)，沿 $P(-u q;q)$ 的首个正零点至少 $c/\epsilon$。由[单窗负根乘积](../traceaxis/tilt.md#与普通源相同的交错)，$P(uq;q)$ 的各负根绝对值倒数 $\lambda_j$ 满足
$$
           \max_j\lambda_j\le C\epsilon,\qquad
           \sum_j\lambda_j^2=\sum_{i,l}q_i q_l K_{il}
                                         \le C k\epsilon^2 .
$$
因此 $\log\langle e^{z\sum h_i X_i}\rangle=\log P(z^2q;q)$ 的 $2m$ 次系数绝对值至多 $k(C\epsilon)^m$，$m\ge2$，二次系数与 $\sum_i h_i^2/2$ 之差至多 $C k\delta^2$。由[齐次多项式延拓](array.md#从一条实线到复多盘)，将 $h$ 改成复单位多盘的任一向量，只损失 $C^{2m}$。取 $c(M)$ 充分小以后在 $|z|\le M$ 求和得 (1)。这一步可得右边 $e^{o_M(1)k}$，其中小量在 $\epsilon\to0$ 时取。

## 中心化特征函数的乘积

给定 $T<\infty$ 和 $0<\eta<1$。对每个 $i$ 取 $|u_i|\le T$，记
$$
           D_i=\cos(u_i X_i)-e^{-u_i^2/2}.
$$
只需 $\epsilon\le c(T,\eta)$，则
$$
                   \left|\left\langle\prod_i D_i
                                      \right\rangle\right|\le\eta^k .
                                                                    \tag{3}
$$
先把每个余弦换成指数 $e^{\pm\mathrm i u_i X_i}$，最后平均符号。对 (1) 的归一化整函数依次作用第 $i$ 个变量的取值差
$$
              e^{-u_i^2/2}(\operatorname{ev}_{\pm\mathrm i u_i}
                                            -\operatorname{ev}_0).
$$
这正好给所需乘积。在半径 $M>2T$ 的盘上，每次操作的范数至多 $2T/M$，逐变量取 Cauchy 级数即可。取 $M\ge 2e T/\eta$，再按 (1) 取门槛。特别这里不以单项绝对误差去估随 $k$ 指数增长的项数。

## 固定镜面的一批任意子表

设 $R=2^n$。在[留侧路径](half.md#改动一侧的完整路径)的记号下，$\Pi$ 是固定有限条实际桥的联合测度，$E$ 是所读路径全留在一张面的一边，$a$ 是扣完它们的平方半径。所有磁窗都在开对侧。除了原窗表，还把镜像窗加到表中，要求加倍后的 $\epsilon$ 满足 (3) 的门槛。对每个子表 $J$，
$$
       \boxed{\quad
        \int_E\left|\left\langle\prod_{i\in J}D_i
                                    \right\rangle_a\right|d\Pi
                         \le C_N \eta^{|J|} .
           \quad}                                                   \tag{4}
$$
常数允许依赖所读桥数。给定已读路径，以原图未动侧真自旋关于镜面的条件期望表示余图物理读数，再将绝对值放进镜面平均。由[条件密度的反射平方界](half.md#改动一侧的完整路径)及 Cauchy，只须控制这份条件期望在原图镜面边缘下的二阶范数。其平方正是 $J$ 和它的镜像两份实乘积的原图平均，由 (3) 至多为 $\eta^{2|J|}$。在有限偶周期图同时用两张镜面，然后取热力学极限。

## 如何排除很多异常单窗

给定 $k\le n+1$，$\epsilon_0,\theta>0$，$m>0$ 固定。只须令加倍表的 $\epsilon\le c(T,\epsilon_0,\theta,m)$，便有
$$
   \Pi\left\{ E,\ \#\{i:|\langle D_i\rangle_a|>\epsilon_0\}
                                \ge\theta n\right\}\le C R^{-m}.
                                                                    \tag{5}
$$
没有假定给定 $a$ 时任意两窗独立。设存在这样的子表 $I$，给每项选定符号 $\sigma_i$，使得 $\sigma_i\langle D_i\rangle_a>\epsilon_0$。取 $t>0$ 充分小固定。因 $|D_i|\le2$，逐项用 $\log(1+t\sigma_iD_i)\ge t\sigma_iD_i-Ct^2$，再用 Jensen，得到
$$
       \left\langle\prod_{i\in I}(1+t\sigma_i D_i)
                               \right\rangle_a\ge e^{c_{\epsilon_0}\theta n}.
$$
把左边展开。所有 $|J|\le\gamma n$ 的部分，绝对值和至多 $\sum_{j\le\gamma n}\binom{n+1}j(2t)^j$，$\gamma>0$ 足够小时至多为上式右端的平方根。于是
$$
       \sum_{\substack{J\subset\{1,\ldots,k\}\\ |J|>\gamma n}}
               t^{|J|}\left|\left\langle\prod_{i\in J}D_i
                                      \right\rangle_a\right|\ge 1
$$
于所有充分大的 $n$。此式已与 $I,\sigma_i$ 无关。在 $E$ 上积分，用 (4) 控制为 $C\,2^{n+1}\eta^{\gamma n}$，先按 $m$ 取 $\eta$ 足够小即可。

## 在远半空间的实际几何

取 $\beta_*$ 和 W，在[两侧标记实验](two.md#格点实验)中设切口为 $b$，读一个或两个前缀，支持都在 $x_1\le b_1$。每个二进 $s\le R$ 最多用一枚预定的非负磁窗 $f_{s,b}$，支在 $b+A s e_1+Q_s$ 内，$A\ge4$ 为大整数，按初始普通方差归一。要求单窗第四亏损随 $s\to\infty$ 一致趋零，例如取固定光滑正窗的平移和尺度变换。给定任意 $\theta,\tau>0$ 及固定磁阶 $d\ge1$。取 $A$ 充分大，只使用充分大的 $s$。则在任何总质量至少 $R^{-C_0}$ 的 $[0,1]$ 筛选的归一化律下，除概率 $O(R^{-m})$ 外有
$$
       \boxed{\quad
       \#\{s:|\langle X_{f_{s,b}}^d\rangle_a
                         -\mathbb E Z^d|>\tau\}<\theta n,
                         \qquad Z\sim N(0,1).
          \quad}                                                    \tag{6}
$$
$m$ 可预定为任意常数，$A$ 允许依赖于它及 $C_0$。这里 $a$ 对全部 $s$ 必须是同一张余图。可如[看完再选](half.md#任意选择前缀和探针)，同时考虑多项式多个窗表、切口和到达位置，并允许看完全部路径以后选出所读的留侧前缀。镜面可取 $x_1=b_1+1$。若将实验换成任一总权一的普通桥或其固定有限张表，条件和结论相同。给定 $n$ 后取充分大的偶周期图。

确实对原表和镜像表中任两枚不同的窗，设尺度 $s\le S$。距离至少 $c AS$，由[窗总权与轴值比较](half.md#稀疏性)有
$$
        G(f_{s,b},f_{S,b})\lesssim\frac{g_{\lfloor c AS\rfloor}}
                                      {\sqrt{g_s g_S}}
                                \lesssim A^{-1}\sqrt{s/S}.
$$
这里左边也包括替换成镜像窗的情形。故加倍表上 $\delta\lesssim A^{-1/2}$。于是可按 (5) 取足够大的 $A$，再取足够大的尺度下界，既有第四亏损和非对角行和所需的小量，又能在对前缀、切口求和及除以总质量后保留所需的负幂。

只须说明由有限个特征函数频率判定窗矩是否异常。给定 $d,\tau$，对任一零场球面图及非负窗 $f$，如果 $|\langle X_f^d\rangle-\mathbb E Z^d|>\tau$，则存在有限频率表 $u_1,\ldots,u_j$ 中至少一个，满足
$$
           |\langle\cos(u_i X_f)\rangle-e^{-u_i^2/2}|>\epsilon_0 .
$$
频率和 $\epsilon_0>0$ 与图及窗无关。为排除方差无界，用 $N\ge3$ 时单位球第一坐标的特征函数在无穷远趋零。按总向量长度条件化，球谐平均给出这一特征函数。另一方面 $\langle X_f^4\rangle\le3\langle X_f^2\rangle^2$，故当方差很大时，有固定正概率总向量长度也很大。这样固定足够小的一个非零频率就能排除所有过大方差，因为标准高斯的该值可任意接近一。在有界方差的图上，单窗高斯上界给所有固定阶的一致可积性，故用对角取极限和特征函数唯一性即得有限频率表。对每个频率用 (5)，容许的例外数量先除以表长，便得 (6)。

若只考虑一边确实未进前方的部分，条件留侧可从几何上保证。例如对开桥，从 $w$ 端读取到任一层首越的入步，已读部分满足留侧条件。对该同一前缀，(6) 允许看到几乎所有更大尺度的前方磁窗。还不能从中把每个 $s$ 各自的第一次入盒前缀同时当作同一张余图。
