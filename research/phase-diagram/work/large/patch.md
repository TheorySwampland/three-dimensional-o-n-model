# 拼合小盒上的平均方程

研究推导，待复核。固定 $|\beta-NG_0|\le C_0$。本页使用[小盒方程](cell.md)的全部记号。目标是估计一个实际 Gram 阵 $C_{ij}=s_i\cdot s_j$，允许观察区域的体积超过分量数。在小区域上取给定其外的平均，在两指标的空间中光滑拼合。误差需要按光滑测试计算，直接逐项相加会损失幂次。应用见[超过立方根的尺度](limit.md)。

## 同时使用的小区域

在任意直径不超过 $N^2$ 的观察盒中，考察能放入的一个半径 $10\ell$ 小盒以及两个这样小盒的并（均为格点中心），记为 $A$。外部可任意固定。用上标 $A$ 表示在实际样本上条件于 $A$ 外的量。置
$$
          L=\log(2N),\quad \epsilon=L^2/\sqrt N,\quad
          \delta=L^2/N,\qquad M_N=\sqrt N/L^4 .
$$
在下述事件上工作。对每个 $A$，以及深点中的任意两格点立方体 $I,J$，边长分别为 $t,u\le\ell$，要求
$$
      \left|\frac1{|I| |J|}\sum_{i\in I,j\in J}(C_{ij}-g^A_{ij})\right|
                       \le C\epsilon (tu)^{-1/2}.                    \tag{1}
$$
允许一边或两边长为一。深度可取 $\ell/4$。此事件的补概率至多 $C e^{-c L^2}$。事实上对两立方体内的概率权，由[小盒二点界](cell.md#结论)相应的 $g_{ff}$ 至多为 $C/t,C/u$。用[线性读数 (2)](cell.md#线性读数在小区域内的矩)的指数尾及多项式次并集界。以下省去表示格点范围的取整。

给出使用 (1) 的两个细节。

* 在一对边长 $t,u$ 的立方体上取权 $f_{ij}$，自身及两边的差分、混合差分分别至多为 $B,B/t,B/u,B/(tu)$，则对 (1) 左边插入 $f$ 后右边多乘 $C B$。可先取两边为二次幂，在各指标分别按二进子立方体作逐级平均差分解，最粗级保留常量。尺度 $a,d$ 的一项是各小格上的常数，由混合差分界至多为 $C B(a/t)(d/u)$，故按 (1) 求和即得。只在一个指标作平均也成立。下文对半径 $t$ 的支撑及该尺度光滑权，取覆盖的可比二进立方体使用，取支撑稍大的深点区；若 $t>\ell$ 则分成边长可比于 $\ell$ 的立方体。
* 设 $s=\max(\langle i-z\rangle,\langle j-z\rangle)$，$u=\langle i-j\rangle$，下文也用同一字母表示对应的二进尺度。对[紧支撑测试](../../../ising-to-o-n/work/phase-diagram/diagonal.md#三修正截断造成的系数误差) $T=T^{z,r}$，有
  $$
        |\nabla^k T_{ij}|\le C_k s^{-4}u^{-1-k}\qquad(0\le k\le2) . \tag{2}
  $$
  $\nabla$ 可取任一指标。原文证明对二阶同样适用，在远离卷积原点的部分只需用 $\sum_a|\nabla^k H_6(i-a,j-a)|\le C_k u^{-1-k}$，在近原点部分用偶性减去一次 Taylor 项。修正项由原文 (6) 在二阶内为 $O(r^{-5-k})$。同一层的总点对数至多 $C s^3 u^3$。在用 (1) 时可用光滑二进截断选择这两尺度，截断的 $j$ 阶差分至多 $C_j u^{-j}$，再以尺度 $\min(u,\ell)$ 的一小固定倍分格，保持上述个数上界。对任意两指标位置，允许只作一个指标的分格。

## 同一处的不同条件能量

在事件 (1) 上，若 $z$ 距 $A$ 及 $B$ 的外部均至少 $2\ell$，则
$$
                            |D^A_z-D^B_z|\le C\delta.                 \tag{3}
$$
对 $Q_\ell(z)$ 中的两指标取 $w=g^A-g^B$，$d_i=D_i^A-D_i^B$。由[小盒方程](cell.md#结论)，
$$
  G_0\mathcal L_i w_{ij}=-d_iG(i-j)-d_i(g^A_{ij}-G(i-j))
                   -D^B_i w_{ij}+O(1/(N\langle i-j\rangle)).
$$
在内部点 $x$ 处取半径 $r$ 不超过到盒外距离一小固定倍的 $T^{x,r}$。$d_i$ 的第二项费用至多 $C(r/\ell)\sup_{Q_r(x)}|d|$。末项用 (2) 得 $C L/N$。$D_i^B$ 只依赖第一指标，大小至多 $C/\ell^2$。按 (1) 在第二指标取平均，费用至多
$$
       C\epsilon \ell^{-2}\sum_{s\lesssim r}s^{-1}
                       \sum_{u\lesssim s}u^{3/2}
                  \le C\epsilon\sqrt r/\ell^2 .
$$
这里及下文含 $s,u$ 的尺度和均为二进和。

左端分部后可用 $C\epsilon/r^{3/2}$ 控制。说明比[原分部界](../../../ising-to-o-n/work/phase-diagram/diagonal.md#三修正截断造成的系数误差)多出的 $r^{-1/2}$。原文修正项分部后每项至多 $C r^{-7}$，关于第二指标在尺度 $r$ 光滑，故按 (1) 即有此界。主项用对称性将算子改成两指标 Laplace 之和的一半，两阶差分都在未截断核上时只剩零对角读数。其余项限于 $s\asymp r$，每项及在第二指标作一次差分后的上界分别为 $C r^{-5}u^{-2}, C r^{-5}u^{-3}$，这是 (2) 同一证明中的未截断核估计。按 (1) 求和至多
$C\epsilon r^{-2}\sum_{u\lesssim r}u^{1/2}\le C\epsilon/r^{3/2}$。

故在 $Q_\ell(z)$ 内以到盒外距离的 $3/2$ 次幂作权，最大点取 $r$ 为此距离的小固定倍，吸收含 $d$ 的误差。距离有界时用 $|d|\le C\ell^{-2}\le C\epsilon$。在中心即得
$|d_z|\le C(\epsilon\ell^{-3/2}+L/N)\le C\delta$。

## 两个指标的光滑分割

在观察盒内深于 $20\ell$ 处取每一点自身为心的单个小盒的 $D_i$ 作为固定参照。在一个点集 $V$ 上设
$$
          |C_{ij}-G(i-j)|\le H\quad(i,j\in V),\qquad
                               H\ge\epsilon .                        \tag{4}
$$
点集可为两个相距很远的盒的并。取光滑非负单位分割 $\xi_a(i)$，支撑在 $Q_{3\ell}(a)$，重叠有界，$k$ 阶差分为 $O_k(\ell^{-k})$。例如在 $\ell$ 格网上放平滑截断后除以其和。在需对指定点 $z$ 提取对角时，可乘 $1-\chi$ 并另添中心 $z$ 的项 $\chi$，使得 $Q_{\ell/2}(z)$ 内只用中心 $z$ 的一项。所有小盒仍在允许族内。以 $A(a,b)$ 记两中心对应小盒的并，缩写 $g^{ab}=g^{A(a,b)}$。令
$$
       \widetilde g_{ij}=\sum_{a,b}\xi_a(i)\xi_b(j)g^{ab}_{ij},
       \qquad w_{ij}=\widetilde g_{ij}-G(i-j).
$$
此处 $b$ 作中心下标。$w$ 对称，零对角，且 $|w-(C-G)|\le C\epsilon$。取差分时各自变量只移动一格，始终在相应深点区。在 $V$ 的内点，
$$
 G_0\mathcal L_i w_{ij}
      =-D_i\widetilde g_{ij}+P_{ij}+A_{ij}
                       +\sum_{i'\sim i} B_{ii',j},                    \tag{5}
$$
其中
$$
 \begin{aligned}
 |P_{ij}|&\le C\delta(\langle i-j\rangle^{-1}+H),\\
 A_{ij}&=-G_0\sum_{a,b}(\mathcal L\xi_a)(i)\xi_b(j) Z^{ab}_{ij},\\
 B_{ii',j}&=G_0\sum_{a,b}(\xi_a(i)-\xi_a(i'))\xi_b(j)
                                    (Z^{ab}_{ij}+Z^{ab}_{i'j}),\\
 Z^{ab}_{ij}&=g^{ab}_{ij}-C_{ij},\qquad B_{ii',j}=-B_{i'i,j}.
 \end{aligned}
$$
第一行来自 (3) 和小盒远点误差 (1)，$\ell^{-3/2}\le C\epsilon$。后两项来自 $\mathcal L(fg)-f\mathcal L g$，因单位分割之和为常数，可从每份 $g^{ab}$ 减去同一个 $C$。注意 (5) 中的 $B$ 是反对称的边表，测试时有一次分部。

给出将反复使用的求和规则。在边长可比 $t\le c_1\ell$ 的两个立方体上，若测试权绝对值为 $O(U)$，一、二阶差分为 $O(U/t), O(U/t^2)$，则
$$
 \begin{aligned}
   |\sum f_{ij} A_{ij}|&\le C t^6 U\,\epsilon/(\ell^2 t),\\
   |\sum f_{ij}\sum_{i'\sim i} B_{ii',j}|
                  &\le C t^6 (U/t)\,\epsilon/(\ell\sqrt t).          \tag{6}
 \end{aligned}
$$
第二式约定先分部到 $f$ 后再按小格求和，只计该格相应的有向差分，或对光滑支撑在两格内的 $f$ 使用。第一式对每对中心用 (1) 的双指标版本，分割权相对光滑尺度为 $\ell$；第二式对分部后的项只在 $j$ 上用一次。局部相交的中心对数有绝对界。这也说明若 $f$ 实际变化尺度 $s\ge t$，第二式的 $U/t$ 可改成 $U/s$。求和时可取光滑截断，也可先对原测试分部，再分格，不需付格边上的差分。

## 较大盒上的对角

假设 $Q_r(z)\subset V$ 且多一圈仍包含在 $V$，$4\le r\le M_N$，$rH\le C_1$，$C_1$ 为任意固定常数。则
$$
     |D_z|\le C\{H/r+r H\sup_{Q_r(z)}|D_i|\}
                           +C_{C_1}\delta L .                        \tag{7}
$$
在 (5) 选以 $z$ 为特殊中心的分割，用 $T^{z,r}$ 测试。分部左侧及 $-D_i w_{ij}$ 分别给第一、二项。$P$ 按 (2) 求和得 $C\delta(L+rH)$。余下两项在 $s\le c_2\ell$ 为零。对 $s\gtrsim\ell$、$u\lesssim s$，取 $t$ 为 $\min(u,\ell)$ 的一小固定倍。由 (2)、(6) 费用分别至多
$$
   \frac{C\epsilon}{\ell^2}\sum_{s}\frac1s
                                 \sum_{u\lesssim s}\frac{u^2}{\min(u,\ell)},
   \qquad
   \frac{C\epsilon}{\ell}\sum_{s}\frac1s
                                 \sum_{u\lesssim s}\frac{u}{\sqrt{\min(u,\ell)}} .
$$
两式各自至多 $C\epsilon r/\ell^3,\ C L\epsilon/\ell^{3/2}$，均为 $O(\delta L)$。此处较小的 $u$ 仍要保留，不能把 $T$ 看成全域光滑。因 $D_z$ 不依赖分割，(7) 可在每个位置使用。

如果 $H\to0$ 且 $1/H\le M_N$，在以任意一点为心半径 $1/H$ 的盒及其一圈满足 (4)，则中心有
$$
                             |D_i|\le C H^2 .                         \tag{8}
$$
确实以到盒外距离的平方作权，在加权最大点取距离的小固定倍为测试半径，吸收 (7) 第二项即可。用到 $\delta L M_N^2=o(1)$。若 (4) 的上界为固定倍的 $H$，只需调整常数。

## 六维平滑和弱方程

在 $V$ 内假设 (4) 以及 $|D_i|\le C H^2$，$H^{-1}\le M_N$。设 $r\le C_1/H$。有一个支撑在六维半径 $r$ 内的卷积核 $\Psi_r$，$\sum\Psi_r=1$，$|\Psi_r|+r|\nabla\Psi_r|\le C r^{-6}$，使只要相应的球及多一圈在 $V^2$ 内，就有
$$
   |(C-G)-\Psi_r*(C-G)|\le C_{C_1}\left(H^2 r+\epsilon\right).       \tag{9}
$$
用 (5) 及交换 $i,j$ 后的式子。对 $G_0(\mathcal L_i+\mathcal L_j)$ 的六维格林核 $H_6$ 乘光滑截断 $\chi$，在半径 $r/3$ 内为一、$2r/3$ 外为零。置
$\Psi_r=\mathbf1_0-G_0(\mathcal L_i+\mathcal L_j)(\chi H_6)$，核界由格林差分即得，可取 $r\ge6$。于是对 $w$ 的左端只需在 (5) 上测试平移后的 $\chi H_6$。在以观察点对为心、半径为二进尺度 $s\le r$ 的层上，测试至多 $C s^{-4}$，差分每阶再除以 $s$。该层 $\sum 1/\langle i-j\rangle\le C s^5$，故主项及 $P$ 共计 $C_{C_1}(H^2+\delta)r$。对 (6) 取 $t\asymp\min(s,\ell)$，两项代价之和至多
$$
 C\epsilon\sum_{s\lesssim r}\left(
        \frac{s^2}{\ell^2\min(s,\ell)}
                    +\frac{s}{\ell\sqrt{\min(s,\ell)}}\right)
 \le C\epsilon(1+r^2/\ell^3+r/\ell^{3/2})\le C_{C_1}\epsilon .
$$
将 $w$ 换回 $C-G$ 即得 (9)。

同一证明给弱方程。设 $r=1/H$，取支撑于尺度 $C_1 r$ 的任意权 $f_{ij}$，至二阶的差分上界依次为 $1,C_1/r,C_1/r^2$，并仅使用上述内点。则沿 $r\to\infty$，
$$
 r^{-6}\left|\sum_{ij}f_{ij}\left(
       G_0\mathcal L_i(C-G)_{ij}+D_i C_{ij}\right)\right|=o(r^{-3}). \tag{10}
$$
确实 (5) 中 $P$ 的平均费用至多 $C_{C_1}\delta/r$，另两项按上一式仅取一个尺度、把测试大小从 $r^{-4}$ 换成一，平均费用为 $O_{C_1}(\epsilon/r^2)$。将 $\widetilde g$ 换成 $C$ 时差分移给测试，同样至多 $C_{C_1}\epsilon/r^2$。用 $\delta r^2+\epsilon r=o(1)$ 即证。
