# 按直径分圈的两种长度阶估计

**原格推导，待复核。** 三维最近邻零场自由 XY，假设[临界标准柱曲率](../insertion/period.md)一致有界，$\beta_\chi/2\le b_R\le\beta_\chi$，格距 $1/R$，
$$
                       R m_{\rm ax}(b_R)\to\mu\in(0,\infty).
$$
在任一足够大的有限自由盒内展开[无向闭圈及计数](../../../ising-to-o-n/work/lee/circuit.md#单圈与全体)，每一圈独立公平定向。其沿格边的有向和具有无源 Fourier 净流的律，因任意指数测试在两边的矩母函数都等于各圈 $\cosh$ 的乘积再期望。可以给各圈另独立取第一或第二个实颜色。这个颜色与刚才的方向无关。归一的格边权使用实际逆温。

现在用宏观坐标 $x/(RL)$。按**宏观直径**是否至少为 $\delta>0$ 把圈分成长、短两类，最大范数即可。记
$$
      N_\delta=\sum_{\gamma\ {\rm 长}}[\gamma],\qquad
      B_\delta=\sum_{\gamma\ {\rm 短}}[\gamma],\qquad Y=N_\delta+B_\delta .
$$
$[\gamma]$ 读取宏观折线上的精确线积分。故 $Y(F)$ 具有 $X_R(F(\cdot/L))/L$ 的律。各项在有限图中是真正的整数折线流。不在这里假设圈本身存在去格距极限。

## 所有长圈共同占据的格子

给一只固定的宏观盒 $D$ 及一张步长 $0<r<\delta/100$ 的立方网格。记 $H_{\delta,r,D}$ 为所有长圈经过的、与 $D$ 相交的格子数，每格只计一次。存在 $c>0$，只依赖质量下界和柱界，使
$$
  \Pr\{H_{\delta,r,D}\ge k\}\le C_{D,r} e^{-c rL k},
                         \qquad k\ge1 .                              \tag{1}
$$
要求 $L$ 充分大（可依赖 $r$），$R$ 充分大，有限图包含 $D$ 的 $30r$ 宏观扩大。

先取一个格子。若有一条指定颜色的长圈经过，则该色的 FK 图中有从格子中心半径约 $r$ 到外半径约 $8r$ 的穿越。可把中心和两个半径作最近格点取整。确实按[实色路径补开](../../../ising-to-o-n/work/xy-cft/arm/cluster.md#把横向开路放进-fk-图)，积分回实颜色振幅，边上有该色正重数就开，否则独立按 $1-\exp(-J_{xy}|Y_xY_y|)$ 补开。全体实色配对的分布正是无向圈加独立颜色，每圈给二。这里 $Y_x$ 专指所选颜色的自旋坐标。格子边界可按闭胞处理，格边连续折线碰到该胞时至多多留一格余量。

给定八倍盒外所有该色绝对值和外部边的同色开闭，不给任何符号。由[外记录下的穿越比较 (2)](../../../ising-to-o-n/work/xy-cft/smoothing/mass.md#给定外表后仍有小穿越概率)的零场情形，条件穿越率至多为两端硬固定于该色的
$$
                     (Z_{++}-Z_{+-})/(Z_{++}+Z_{+-}).
$$
只用该页的有限图比较，不用其临界指数假设。这个比至多为相对角曲率的两倍，由两端实色配对的奇偶及其第一矩即知。把内端分成 $O((1+rL)^3)$ 个物理单位小盒，按[远标签估计 (3)](../insertion/threshold.md#壁上的远标签只付实际质量)及曲率分片，每份至少有 $c_0rL$ 物理间隙，至多付 $C(1+rL)^2 e^{-c_1rL}$。故每格条件穿越率至多 $e^{-c_2rL}$，与网外记录、格距无关。

若有 $k$ 格，至少半数由同一色见证，再按固定整数对三维格号取模，可留下至少 $c_3 k$ 个八倍盒两两互离的同色格。对每个预定的这种子表，逐格条件化得到乘积上界。只需对网内格子子集及两种颜色作有限并，得 (1)。没有要求由同一条圈触及的各格独立。

## 两类圈可读完全不同的测试

给实光滑紧支一形式 $G$，有 $\delta_*(G)>0$。在 $0<\delta<\delta_*(G)$ 时，对任意另一实光滑紧支 $F$，
$$
 \boxed{\quad
  \log\mathbb E e^{L N_\delta(F)+L B_\delta(G)}
          \le \log\mathbb E e^{L Y(F)}
              +\tfrac12\operatorname{Var}(L Y(G))+C_G/L .
       \quad}                                                       \tag{2}
$$
这是有限图不等式，常数统一于格距、盒及 $\delta$。尤其允许先固定 $\delta$，事后对所有 $F$ 使用同一式，$\delta_*$ 不读 $F$。$\delta_*(0)$ 可取无穷。

设 $w_\gamma=L[\gamma](G)$，以 $\nu_J$ 表当前边强度的圈计数测度。对任何进一步削弱的图 $J'\le J$，有
$$
       \int_{\gamma\ {\rm 短}} |w_\gamma|^4 e^{|w_\gamma|}\,d\nu_{J'}
                                      \le C_G/L .                    \tag{3}
$$
这是[直径分档 (3)–(4)](../insertion/maxwell.md#以直径局部减常数)的截断版。具体用物理直径 $d=1,2,4,\ldots$ 分档，第一档包括更小的圈。每档在 $O_G((L/d)^3)$ 只物理半径 $O(d)$ 的盒中减去各自中心的常值，并在更大盒中光滑截断，沿本圈读数不变。强度在该尺度的二阶差分范数至多 $C_G d/L$（格边额外除以 $R$）。按[单圈长程方差 (5)](../insertion/reach.md#一张慢变表的方差)，每盒本档的二次积分至多
$C_G d^6(d/L)^2 e^{-c d}$。对同一局部测试施加剂量
$$
                  \tau=2+c_1 L/d^{3/2}.
$$
所用图的[线性上盖](../insertion/linear.md)只要求重标剂量 $C_G(2d/L+c_1/\sqrt d)$ 小。先选 $c_1$ 再选 $\delta_*(G)$ 足够小，对本档 $d\le\delta L$ 可将全指数矩压到 $\exp(C+c d/2)$。由单圈 $\cosh-1$ 的积分至多为全指数矩，及
$x^6 e^{2|x|}\le C(\tau-2)^{-6}(\cosh(\tau x)-1)$，
对每盒用 Cauchy 得四次余项至多
$C_G(d/L)^4 d^{9/2}e^{-cd/4}$。求和得 (3)，不要求 $G$ 本身振幅小。

所以任一余图中
$$
 \int_{\gamma\ {\rm 短}}(\cosh w_\gamma-1)\,d\nu_{J'}
    \le \tfrac12\operatorname{Var}_{J}(L Y(G))+C_G/L=:b_G ,
$$
这里用真空方差的增边单调。给定无向圈，在所有短圈的 $\cosh w_\gamma$ 中展开 $1+(\cosh w_\gamma-1)$。对有序选择的 $k$ 条不同短圈，按[标记删除 (2)](../../../ising-to-o-n/work/lee/circuit.md#单圈与全体)逐次抽取，剩余图每次只削弱。最终剩余的长圈按 $F$ 读 $\cosh$，补全余图的全部圈只增，再按[纯虚偏移增边](../../../ising-to-o-n/work/lee/potential.md#纯虚偏移的单调性)不超过原图 $\mathbb E e^{L Y(F)}$。因此该阶至多是这一项乘 $b_G^k/k!$。求和即证 (2)。这里没有分别假定长圈或短圈的增压对边强单调。

## 任意剂量下无长圈的下盖

固定 $G$ 和 $\delta$ 如上，取定宏观盒 $D$，包含测试支撑并留正余量。以 $\mathcal E$ 表没有长圈触及 $D$。则
$$
       \log\mathbb E[\mathbf1_{\mathcal E}e^{L Y(G)}]
                 =\tfrac12\operatorname{Var}(L Y(G))+o(L).          \tag{4}
$$
$L$ 大时一致于足够大有限图和格距。上界在 (2) 取 $F=0$。下界由 (1) 有 $\Pr(\mathcal E^c)\le C_{\delta,D}e^{-c_\delta L}$。给定无向圈对方向平均，取条件 Jensen，右侧从下有
$$
        \log\Pr(\mathcal E)
          +\mathbb E\Big[\sum_{\gamma\ {\rm 短}}\log\cosh w_\gamma
                                      \ \Big|\ \mathcal E\Big] .
$$
用 $\log\cosh x\ge x^2/2-Cx^4$ 和 (3)。所有圈的 $S=\sum w_\gamma^2$ 有 $\mathbb E S=\operatorname{Var}(L Y(G))$，且 $\mathbb E S^2\le\mathbb E(LY(G))^4\le C_G L^2$，前一步为方向条件 Jensen，后一步以剂量 $L^{-1/2}$ 用线性上盖。在 $\mathcal E$ 上，$S$ 等于短圈的平方和，故去掉补集的损失为 $o(L)$。这证 (4)。
