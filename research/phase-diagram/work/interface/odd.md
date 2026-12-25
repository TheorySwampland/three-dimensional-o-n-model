# 热响应控制任意固定组副本的奇数定向矩

**研究推导，待复核。** 在一份有源和一份真空的普通 XY 图中，给定合并后的无向边表，等概率选择净流出为一对点荷的定向。以下控制任意奇数个指定副本的条件定向矩平方，允许位于互相很远的不同边。该估计也能控制把给定几条底边上的全部方向同时反转引起的条件总变差。相比[同时反号开关](../erosion/group.md)，这里有对数损失，而且不在已有其它开关的图上作比较。

## 任意一个由若干步产生的荷

有限连通图，零场 XY，边强 $J_e$ 在正紧区间中，$p=x-y$。若边有指定方向，也用 $e$ 表示相应头尾点荷，取净流出约定。写 $c_h$ 为归一整数角荷矩，
$$
      D(h)=\frac{c_{p+h}+c_{p-h}}{2c_p}-c_h,
                \qquad Q_e=J_e D(e).
$$
这时 $D(h)\ge0$，而 $Q_e=J_e\partial_{J_e}\log c_p$。取任意 $k\ge1$ 条有向边 $e_1,\ldots,e_k$，可重复，方向任意。对 $L\ge C_0 k\log(2+k)$ 有
$$
   \boxed{\qquad
      D\left(\sum_{j=1}^k e_j\right)
          \le (C L)^{k-1}
                 \left[C\sum_{j=1}^k Q_{e_j}+e^{-L}\right].
      \qquad}                                                       \tag{1}
$$
$C,C_0$ 只依赖给定边强区间。固定 $k$ 时，若 $u=\sum_j Q_{e_j}\le1$，上界可写为 $C_k u(1+\log(1/u))^{k-1}$，在零处取连续值。

## 角荷差分

把[单边严格性的角差分证明](../../../ising-to-o-n/work/ising-ii/prism/strict.md#邻边的定量比较)用于热响应。以 $n$ 记全部边的无向重数。记
$$
   w_n=\prod_e(2J_e)^{n_e}/n_e!,\qquad
   \mathcal I(F)_n=
       \sqrt{\frac{w_n}{Z^2 c_p}}\int
            e^{-\mathrm i p\cdot\theta}F(\theta)
                        \prod_e\cos^{n_e}(e\cdot\theta)\,d\theta ,
        \qquad v_h=\mathcal I(\sin(h\cdot\theta)).
$$
$Z$ 为原图配分，角积分用乘积 Haar 概率。用两列定向的平方恒等式，
$$
    2\|v_h\|^2=D(h),\qquad
    2\langle v_h,v_{h+2f}\rangle
                  =c_f D(h+f)-c_{h+f}D(f) .                         \tag{2}
$$
事实上每个正弦给散度 $p+h,p-h$ 的定向数之差除以 $2\mathrm i$，另有每个重数副本一个 $1/2$。将两列合回物理流时，两份的散度为和与差的一半，这给出 (2) 的四项。因而对任意真键 $f$，
$$
     c_f D(h+f)
        \le D(f)+\sqrt{D(h)D(h+2f)} .
$$
$c_f$ 由单键图给出统一正常数下界。

若 $h$ 为上述前 $j$ 个单位荷之和，$j<k$，由
$\sin(h+2f)=2\cos f\sin(h+f)-\sin h$
及 $n_f$ 的重编号，
$$
     D(h+2f)\le C D(h)+C\sum_n n_f |(v_{h+f})_n|^2 .
$$
这个和在 $n_f\le M$ 上至多为 $M D(h+f)/2$。其余部分可用
$$
         \sum_n 2^{n_f}|(v_{h+f})_n|^2
                      \le \exp(C k\log(2+k)) .                     \tag{3}
$$
确实把这条键加倍，配分比有界，$c_p$ 的变化倍数也有界。改图中 $c_{p\pm(h+f)}/c_p$ 只需沿至多 $k$ 次一步移荷来比较，每步上界 $1+C(k+1)$ 来自[有界荷的移点比值 (3)](../../../ising-to-o-n/work/ising-ii/remote.md#有界电荷的移点比值)。同一估计用于 $c_p$ 对键强的对数导数即可得加倍时的倍数界。应用 (2) 于新图后即得 (3)。

取 $M=C_1 L$，固定充分大的 $C_1$，将尾部压到 $e^{-2L}$。在 Cauchy 上界中对 $\sqrt{C M D(h) D(h+f)}$ 作平方放缩，含 $D(h+f)$ 的一项由左边吸收。于是
$$
          D(h+f)\le C D(f)+C L D(h)+e^{-L}.
$$
从单边开始，逐步取 $f=e_{j+1}$，即证 (1)。

## 选择奇数个副本

按[两列定向](insert.md#记号和接长因子)取无向重数 $n$，给定后对第一列的方向取均匀分布，条件期望记 $[\cdot]_n$。副本 $a$ 在其底边书写方向上的符号为 $\sigma_a$。对奇数 $k$，仍选不必相邻且可重复的 $k$ 条底边 $e_1,\ldots,e_k$。让 $a_j$ 遍历第 $j$ 条边上的副本，但所选编号必须互异。则
$$
   \boxed{\qquad
    \mathbb E\sum_{a_1,\ldots,a_k}^{\ne}
          [\sigma_{a_1}\cdots\sigma_{a_k}]_n^2
      \le C^k (C L)^{k-1}
                 \left[\sum_{j=1}^k Q_{e_j}+e^{-L}\right].
          \qquad}                                                  \tag{4}
$$
事实上定向和中把一个指定位置的余弦换为 $\mathrm i\sin$，就插入了对应的方向符号。将指定的副本从各个 $n_e$ 中扣掉，求和的降阶乘消去该处的权重分母。于是左边等于
$$
      \left(\prod_{j=1}^k 2J_{e_j}\right)
           \left\|\mathcal I\left(\prod_{j=1}^k
                     \sin(e_j\cdot\theta)\right)\right\|^2 .
$$
若某张重数表没有允许的定向，插入符号的定向和也为零。奇数个正弦的乘积是 $\sin(\sum_j \epsilon_j e_j\cdot\theta)$ 的实线性组合，$\epsilon_j=\pm1$，系数绝对值和至多一。用 (2)、(1) 和三角不等式即得。

## 反转一个小组的全部方向

令 $B$ 是 $k$ 条不同的底边。记 $P_n^B$ 为给定 $n$ 后，在 $B$ 的全部编号副本上的条件方向分布。其同时反向的像记为 $\check P_n^B$。对任意整数 $M\ge C_2 k$，有
$$
 \begin{aligned}
  \mathbb E\|P_n^B-\check P_n^B\|_{\rm TV}^2
       \le{}&\exp\{C M+C k\log(2+L)\}
                   \left(\sum_{e\in B}Q_e+e^{-L}\right)\\
           &+ (C k/M)^M .
 \end{aligned}                                                       \tag{5}
$$
这里 $L$ 满足 (1) 的前提。特别 $k$ 固定、$u=\sum_{e\in B}Q_e\downarrow0$ 时，右端可取 $u^{1-o(1)}$。取 $L=2\log(1/u)$，$M=\lceil C_3 L/\log(2+L)\rceil$ 即可。若 $u\le R^{-c}$，$c>0$ 固定，$k\le\log^{1-\epsilon}R$，则以 $R^{-c}$ 替换该选法中的 $u$，并增大 $C_3$ 使其依赖于 $\epsilon$，仍有上界 $R^{-c+o(1)}$。

证明先限制 $\sum_{e\in B}n_e\le M$。对给定 $n$ 上的公平符号乘积测度作 Walsh 展开，用 Cauchy 得
$$
      \|P_n^B-\check P_n^B\|_{\rm TV}^2\le
        \sum_{S:\,|S|\text{ 为奇数}}
                  [\prod_{a\in S}\sigma_a]_n^2 .
$$
对给定的子集将每条边上指定的数目写为 $2l_e+\delta_e$，$\delta_e\in\{0,1\}$。与上节不同，这里保留原 $n_e$ 的阶乘。在角积分中，$B$ 上已经把这些指定副本改为正弦。以
$$
   \sin^{2l_e+\delta_e} u
       =\sin^{\delta_e}u\,(1-\cos^2u)^{l_e}
$$
展开。由三角不等式或加权 Cauchy，每个平方最多付出 $4^M$ 倍，之后只需估计每边上 $n'_e\le n_e$ 次余弦及一项固定插入 $\prod_{e:\delta_e=1}\sin(e\cdot\theta)$ 的平方。阶乘权比 $w_n/w_{n'}$ 至多 $e^{C k}$，因为 $d$ 次幂的差可用 $(2J_e)^d/d!$ 支配。$B$ 上 $n$ 的可能表数至多 $2^{M+k}$，每张表的子集数至多 $2^M$。对每种展开项，放开余弦幂的限制，用上节的范数估计，最多只有 $k$ 个插入。便得 (5) 第一行。最后把 $B$ 上的所有耦合乘上 $t\ge1$，两份流总箭数的 $t$ 阶生成函数至多 $e^{C k t}$，仍用 (3) 的真空及单源比较。对总数超过 $M$ 的部分用 $t=M/(C k)$ 即得第二行。

## 读完一列的路以后

在[开迹的子集律](ribbon.md#子集律)中读完一列的完整路及时间。把它上面连续 $k$ 步中的第二列方向按路的顺序写成一串 $k$ 个符号。对于每个起始位置 $s$，用 $\delta_s$ 表示这串符号的条件律与其全部反向后的总变差距离。则对 $k\ge1$ 固定，或 $k\le\log^{1/4}R$，在[假设中间温带](ribbon.md#步上的条件均值)的同一几何下，对几乎每个逆温度沿二进 $R\to\infty$，
$$
             \boxed{\quad \mathbb E\sum_s \delta_s^2\le R^{o(1)} .
                       \quad}                                       \tag{6}
$$
事实上先只保留一串所在的底边都有 $n_e\le M$ 的情形，取 $L=C_4\log R$，$M=\lceil C_5\log R/\log\log R\rceil$，$C_4,C_5$ 固定充分大。对给定底边序列，$k$ 步的符号子集只有 $2^k$ 种，任一奇数大小的子集可用 (4)，未选的步有至多 $M^k$ 个副本选择。从给定总表、第一列和时间再只保留路与时间，对每个 Walsh 系数用条件 Jensen，右边用 (4) 之前已可丢掉该串需要在路上出现的限制。每条指定底边至多参与 $2k6^k$ 个连续底边序列。故总和的上界为 $R^{o(1)}\sum_e Q_e$ 加可忽略尾项，后者在边数为 $R$ 的固定幂的盒中取。若某步遇上 $n_e>M$，这样的串数至多 $k\sum_e n_e\mathbf1_{n_e>M}$，Walsh 求和最多再付 $2^k$，仍用箭数阶乘尾。可取盒半径 $R^2$，见[选中的面](../fidelity/front.md#选中的面)。最后用该温带上的积分及二进可和性得 (6)。如果让所有盒任意快地增大，则上面按全图边数支付的尾项不再足够，(6) 这里只对所选的多项式大小盒而言。
