# 同一双端实倾斜的两个增长率

**条件推导，待复核。** 三维自由 XY 在 $\beta_\chi$，假设[非零全格距磁场极限 W](../normalization.md)和[标准柱曲率界 H](../../os/vector/twist.md)。把[三半增长与相对差判据](power.md)中的两个共轭函数写成同一张图的净荷实倾斜。两端磁场沿正实轴，给其中一端的整数源净荷乘指数权，这也等价于对该端作纯虚角偏移。以下用自然对数。

## 两端及三个参数

取整数 $b\ge8$，$s\ge1$，$R=bs$，$\ell=\log b$。$U,V$ 分别为 $Q_s$、$Q_{3R}\setminus Q_{R-1}$ 上的均匀概率。$z_x=e^{\mathrm i\theta_x}$，写
$$
      A=z_U/a_s,\qquad B=z_V/a_R,\qquad a_s^2=G_\infty(0,se_1).
$$
$a,d>0$ 为两个无量纲剂量，$t\ge0$ 为净荷倾斜。定义
$$
 \begin{split}
     Z_{s,b}(t;a,d)
        &=E_\infty\exp\left[
              \tfrac a2(e^t A+e^{-t}\bar A)+\tfrac d2(B+\bar B)
                         \right],\\
     F_{s,b}(\theta;a,d)
        &=\frac1\ell\log\frac{Z_{s,b}(\theta\ell;a,d)}
                                     {Z_{s,b}(0;a,d)} .
 \end{split}                                                        \tag{1}
$$
尽管自旋表达式有复值，对两端的源次数展开后全是非负项。也可先用任意容纳两窗的有限自由穷竭再取极限。$F$ 随 $a,d$ 各自不减，由[纯虚增压单调性 (2)](../../lee/potential.md#纯虚偏移的单调性)，把两种场都接到共同自由点，在第一组边放偏移即可。令 $F_{s,b}(\theta;\infty,\infty)$ 为两场趋硬的极限。

写
$$
      P(\theta)=\sup_{j\ge0}(j\theta-p_j),\qquad
      L(\theta)=\sup_{j\ge0}(j\theta-\lambda_j).
$$
对于每个 $\theta\ge0$，
$$
 \boxed{\begin{aligned}
    P(\theta)&=\lim_{b\to\infty}\lim_{s\to\infty}F_{s,b}(\theta;a,d)
                                                 &&(a,d>0),\\
    L(\theta)&=\lim_{b\to\infty}\limsup_{s\to\infty}
                             F_{s,b}(\theta;\infty,\infty).
 \end{aligned}}                                                      \tag{2}
$$
第一行中的 $a,d$ 也可随 $b$ 变化，只须 $|\log a|+|\log d|=o(\ell)$。两个迭代式对 $\theta$ 的任意紧区间一致。第二行只声称内层的上极限，未对全部格距证明固定倍率硬角的收敛。

## 数一批指定的跨场配偶

令 $Z_{s,b}(t;a,d)=\sum_{j\in\mathbb Z} c_j e^{jt}$，由反射 $c_{-j}=c_j\ge0$。简写 $Z(0)=Z_{s,b}(0;a,d)$。有逐阶夹逼
$$
 \boxed{\qquad
    \frac{(ad/4)^j}{(j!)^2}E_\infty A^j\bar B^j
             \le c_j
             \le Z(0)\frac{(ad/4)^j}{(j!)^2}E_\infty A^j\bar B^j
                        \qquad (j\ge0).
 \qquad}                                                            \tag{3}
$$
下界只取左端 $j$ 枚正腿及右端 $j$ 枚负腿。上界在零偏移的[实际配对展开](../stress/ring.md#保留真实配对)中，净荷 $j$ 强迫至少 $j$ 条从左正腿直接到右负腿的路。选左、右各 $j$ 个标签，要求这两组互相配对，内部任意排列。这样的选择至少一份。选集合的二项式系数除以原来的源阶乘后，各给出一个 $1/j!$，其余各标签仍有自身阶乘。把所选的 $j$ 条路先抽出。在留下的振幅表上给其余未指定的源求和，无场归一后至多为初表的 $Z(0)$，由 Ginibre 或对场强积分。所选每对异号腿的实色因子为二，所有跨配排列都已在纯磁矩中计过。于是得到 (3)，不再另乘一个 $j!$。

对固定 $b,a,d,t$，W 给出 (1) 的格距极限。确实各窗的二点行和有界于自己的单位，复 Wick 使所有固定强度的绝对指数矩一致可积，格盒指标的逼近同[归一化换算](../normalization.md#标度和指数)。特别
$$
                      1\le Z(0)\le \exp[C(a^2+d^2)]
$$
常数与 $s,b$ 无关。由[全格单端主幂 (1)](lower.md#一枚中介窗给全部同号团的统一下界)及[外模板比较 (2)](../winding/template.md#不用正场检验的任意同号内团与远磁模板比较)，每个固定 $j$ 有
$$
                        \lim_{s\to\infty} E A^j\bar B^j
                                               \asymp_j b^{-p_j}
                                                                    \tag{4}
$$
于充分大的 $b$。$V$ 的负标签中只须保留相互分离的一部分作下界。

## 与硬端共用的尾界

让两窗各接一枚单独的自由角，先无偏移。两角差的第 $j$ 次谐波为 $c_j/c_0$。对 $j\ge1$，Ginibre 允许两端加边使两组角各自锁定。于是
$$
                   0\le c_j/c_0\le W_j(s,R).
$$
硬极限确实给等号，因固定 $s,b$ 时，分区积分除以各端场的单点零阶 Bessel 因子后，有限个窗点的角分别集中到两端的角，余下只有 $Q_s$ 至 $\partial Q_R$ 的自由环带影响相对角。两角谐波界也适用于任意有限外图的自由穷竭。对实倾斜，送硬时逐项极限可求和，例如固定 $s,b$ 后按角的[独立整数步](../../os/terminal.md#两个方向的比较)给 $W_j$ 的固定指数矩。

令 $s\to\infty$ 前先给定 $b$。为在 $j$ 上求和，对 $j$ 很大时直接用[薄壳传输 (5)–(6)](../../../../particle-vortex-duality/work/shell/charge.md#三维的一枚薄壳)并不足以在 $s$ 前对 $j$ 一致，起始尺度含 $\sqrt j$。有下述补法。对每个给定有限上限 $J$，$s$ 充分大后由逐层薄壳估计，
$$
                 W_j(s,R)\le e^{-c\ell j^{3/2}}\qquad(1\le j\le J).
                                                                    \tag{5}
$$
常数 $c$ 与 $J,b$ 无关。对 $j>J$，用[谐波的对数凹性](../../os/terminal.md#两个方向的比较)，
$$
                  W_j(s,R)\le W_J(s,R)^{j/J}
                                  \le e^{-c\ell j\sqrt J}.
$$
故 $\theta$ 在任一固定紧集时可取 $J$ 充分大，使 $j>J$ 的倾斜尾为 $O(e^{-\ell J})$，一致于后续的 $s,b$ 和任意剂量。$c_0/Z(0)$ 同理在 $1-O(e^{-c\ell})$ 和一之间。

## 依次取极限

(3)–(5) 使第一行的指数为 $P(\theta)$，因为对有限项只须取最大指数。$|\log a|+|\log d|=o(\ell)$ 时，上界用 (3) 第二式约掉 $Z(0)$。下界先按单调性将 $a,d$ 各自截到至多一，故无须为强场的零偏移配分收费。

对硬端，固定 $j,b$ 有
$$
                      \limsup_{s\to\infty} W_j(s,bs)\ge b^{-\lambda_j}
$$
由[逐层串联 (3)](../operator/minor.md#四个读数)。反向对任意 $\epsilon>0$ 有 $W_j(s,bs)\le C_{j,\epsilon}b^{-\lambda_j+\epsilon}$。代入硬端倾斜和，仍只须在固定有限项取最大指数。下界可对每个 $j$ 单独选择 $s$ 的子列。两边的误差都一致于 $\theta$ 的预定紧集，得到 (2)。

## 剂量速度

作为一个定量限制，若 $a,d$ 随 $b$ 变化，$|\log a|+|\log d|\le\kappa\ell+o(\ell)$，则
$$
       \limsup_{b\to\infty}\lim_{s\to\infty} F_{s,b}(\theta;a,d)
                                                   \le P(\theta+\kappa).
                                                                    \tag{6}
$$
只须再次使用 (3) 的上界及 (5)。由[三半主幂](power.md#两种高荷主幂的三半增长及相对差判据)，$P$ 在 $[0,\theta+\kappa]$ 的最大次梯度至多 $C(1+\theta+\kappa)^2$。因此若 $\theta\to\infty$ 且 $\kappa=o(\theta)$，右侧仅比 $P(\theta)$ 多 $o(\theta^3)$。

若 U 失效，[多弱根的后果](cone.md#斜率的后果)给 $L(\theta)-P(\theta)\ge c\theta^3$ 于所有充分大的 $\theta$。故对某个统一的 $c_0>0$、$\kappa\le c_0\theta$，即使两端剂量的乘积增长到 $b^{c_0\theta}$，在上述极限次序中 (6) 的上界仍与硬端相差至少 $c\theta^3/2$。反过来，若在一列 $\theta\to\infty$ 和 $\kappa=o(\theta)$ 上可把硬端读数从上盖到 (6) 左侧加 $o(\theta^3)$，就已推出 U。目前没有得到这一方向的比较。
