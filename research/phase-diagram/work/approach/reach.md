# 只限制一枚真端点的两次切口与活动路的空间跨度

研究推导，待复核。取[三次标记](triplet.md)的三、四分量真实图、$K_{ij}=E z_i\bar z_j,\ S,\theta$ 与[步列](interval.md)的 $v_0,\ldots,v_D$，记真端点为 $u=v_0,\ v=v_D$。以下使用零距离也有定义的周期最大范数。令 $P_{xz}=C(2x-2z)$，$w_{xz}=C(2x-z-\Sigma)$。

## 单端任意位置集

设每对 $x,z$ 给定一张 $0\le a_{xz}(l)\le1$ 的非负表，可逐对任意选。对 $B\ge0$，若
$$
                  K_{xz}\sum_l a_{xz}(l)\le B S,
$$
就有
$$
 \boxed{\qquad
     \mathbf E\sum_{0\le i<j\le D} a_{v_i v_j}(u)
                      \le C(1+B)\,\theta^2 S^2 .
    \qquad}                                                         \tag{1}
$$
把 $u$ 换成 $v$ 同样成立。不须要求两个端点都近，也不必像[单个固定端窗](window.md)那样预先为全部割口选同一套区域。该式允许端点位置集依赖割口的**相对位移和绝对位置**，不允许再看其余路径。

将起点在图上均匀化，路径概率按 $VS$ 归一，$V=L^3$。标记 $x,z$ 两次，按[有序标记](interval.md#步列上的标记)从起点起依次放 $+2x,-2z$，原端点放 $-l,+\Sigma$。保留给定 $x,z,u=l$ 的对数期望记为 $M_{xzl}$，则
$$
       VS M_{xzl}\le C C(2x-2z-l+\Sigma).
$$
对右端用[六标签交换 (2)](../../../ising-to-o-n/work/large-charge/labelexchange.md#三角不等式)，固定 $l$ 后求和另一端得
$$
  K_{xz} C(2x-2z-l+\Sigma)
       \le 2 P_{xz} C(x-z-l+\Sigma)
                         + 2 H_{zl}(x)w_{zx}.
$$
其中 $H_{zl}(x)=C(2x-z-l)$。由普通腿抽取，$C(x-z-l+\Sigma)\lesssim S(K_{xz}+K_{xl})$。这便证明更强的逐点累计式，对于足够大的固定 $C_0$，
$$
 \begin{split}
    \sum_{x,z,l} \left(M_{xzl}-\frac{C_0}V P_{xz}\right)_+
      &\le \frac C V \sum_{x,z}
             \left[\frac{S P_{xz}}{K_{xz}}
                            +\frac{w_{xz}w_{zx}}{S K_{xz}}\right]\\
      &\lesssim \theta^2 S^2 .
 \end{split}                                                       \tag{2}
$$
最后一步用[两端包络 (1)](double.md)及 $w_{xz}=w_{zx}$。对扣除的项按 $a$ 求和，至多付 $CB\theta^2 S^2$，即得 (1)。这里的均匀起点在表依赖绝对位置时是条件的一部分。若表随三点共同平移而不变，固定真起点与该均匀律等价。

## 割口之间的距离

由[轴点局部平均](shell.md#从壳和到平方)有
$$
                K_{xz}(1+|x-z|)^3\lesssim S.
$$
具体在轴点上用该文小窗，取 $\delta$ 充分小，误差向下缩短固定倍率逐次吸收。从轴点到一般位置用本图坐标反射。因此对每个 $A\ge1$，
$$
 \boxed{\quad
   \mathbf E \#\left\{i<j:
     \min_{b\in\{u,v\},\,k\in\{i,j\}} |v_k-b|
                     \le A(1+|v_i-v_j|)\right\}
                  \le C A^3\theta^2 S^2 .
       \quad}                                                       \tag{3}
$$
这只在四个条件的并上用 (1)。如果要求表由核值选，也可用 $\{l:K_{xl}\ge A^{-1} K_{xz}\}$，或者中心为 $z$ 的同一条件，右侧改为 $C A\theta^2 S^2$。

逐条路径固定 $j$，令 $d_j=|u-v_j|$。若 $d_j\ge1$，则最初的 $\lfloor d_j/2\rfloor+1$ 枚时刻 $i$ 均在 $j$ 以前，且 $|u-v_i|\le |v_i-v_j|$。以 $v$ 开始反向再用一次，得到
$$
 \begin{gathered}
   \mathbf E\sum_{j=0}^D (1+|u-v_j|+|v-v_j|)
                \lesssim\theta^2 S^2,\\
   \boxed{\quad
     \mathbf E\left[(D+1)|u-v|
            +\left(\max_{i,j}|v_i-v_j|\right)^2\right]
                        \lesssim\theta^2 S^2 .
         \quad}                                                    \tag{4}
 \end{gathered}
$$
加一的费用由[一次矩](interval.md#步列上的标记)支付。第二行的第一项用三角不等式，后一项先用距 $u$ 的最远位置控制直径，再用到达这个位置前至少依次经过各整数距离。

## 两枚端点都远时的必要集中

若一列真实图上 $\mathbf E D^2/(\theta S)^2\to\infty$，则把路径按 $(D+1)^2$ 改权以后，独立均匀抽的两个访问时刻 $I,J$ 必满足
$$
 \frac{1+|v_I-v_J|}
     {1+\min(|u-v_I|,|v-v_I|,|u-v_J|,|v-v_J|)}
                         \longrightarrow0
                       \quad\text{依概率}.
$$
相同时刻的质量由一次矩排除，其余直接用 (3)。因此典型路径的绝大部分步数要落在一座远离两真端点的小盒中，盒边长相对到两端距离可取趋零。确实先选趋于无穷的足够慢的 $A$，再对其中一枚时刻取条件，(3) 的补集使另一枚落入以它为心、半径至多到两端较小距离的 $1/A$ 倍的盒。

更一般地，若 $s/(\theta S)\to\infty$ 且 $\mathbf E[D\mathbf1_{\{D\ge s\}}]\gtrsim\theta S$，将改权换成 $(D+1)\mathbf1_{\{D\ge s\}}$，两枚均匀访问不变，也有相同结论。确实失败概率至多为 $C A^3\theta S/s+O(1/s)$。这里的检验单位为 $\theta S$。在[正场首次倍增](width.md#若相界比平均步数倒数还窄)设定中，$Q_L^{-1}$ 已由[一阶弱腿比较](../stream/packet.md#以二荷比扩大无序参数)上估为 $C\theta S$，故不能直接在该尺度套用此结论。以上没有排除两真端点都是离群位置的样本。
