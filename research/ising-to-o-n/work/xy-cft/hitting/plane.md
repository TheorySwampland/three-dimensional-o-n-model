# 普通桥在一张格面上的相对高阶时间

**原格推导，待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$，假设[非零全格距磁极限 W](../normalization.md)。采用[双弱端桥](../wire/pair.md)的复单位 $G$、荷矩 $C$、全格轴值 $g_s=G_\infty(0,se_1)$、$b_s^2=C_\infty(2\cdot0-2se_1)$。$g_s,b_s$ 的正规变化指数为 $-2\Delta,-D_2$，其中 $1<2\Delta<D_2<3/2$，见[真二荷指数](../endpoint/coincidence.md)。以下只取有限原格子图。

## 结论

令 $P$ 为坐标格面中边长 $s$ 的正方形格块。$P$ 的 $Ls$ 邻域完整，$L$ 是充分大的固定数，外部允许任意删弱原格边及平方振幅。$x,y$ 是该面片外任意两枚点端，允许重合。$\mu=\mu_{xy}$ 为总质量 $G(x,y)$ 的普通桥，$T_P$ 为在 $P$ 的绝对时间。各点振幅计入耦合及外腿，$P$ 内为单位振幅。记
$$
  n=s^2,\qquad \gamma_s=s^2 b_s,\qquad
  H_P=\int\frac{T_P}{\gamma_s}\,d\mu
      =\frac{1}{2\gamma_s}\sum_{i\in P}C(2i-x-y),
  \qquad
  A_P=\frac1{n^2g_s}\sum_{i,j\in P} C(i+j-x-y).
$$
对任意固定实数 $p\ge1$ 有
$$
   \boxed{\qquad
          A_P+\int (T_P/\gamma_s)^p\,d\mu
              \le C_p H_P,\qquad H_P\le C G(x,y).
          \qquad}                                                 \tag{1}
$$
第一矩恒等式用[普通桥的真实时间切口](../pressure/mass.md#在原测度保留一条配对)。两端都可按非负权逐标签求和。比较不含 $s$ 的对数因子，不用标准柱曲率界 H。特别地在任何一张宏观面上，只要在面内用固定多座这样的面片覆盖，就有全部固定阶的 $\gamma_s$ 单位上界。这里保留两枚弱端，均无需属于该面片。

## 单面同号双窗

用[同号双窗的合并证明](../fractal/diagonal.md#第一枚外腿的普通响应)，把两枚平均标签的求和域改为 $P$，辅助点仍可在三维窗。给出所需改动。写
$$
   A_i=G(i,y),\qquad M_{ij}=C(i+j-x-y),\qquad
   h_i=C(2i-x-y),\qquad \overline A=\operatorname{Av}_{P} A .
$$
因 $2\Delta<2$，$\sup_{i\in P}\sum_{j\in P}G(i,j)\lesssim n g_s$。在以 $P$ 为底的边长 $s$ 立方格块 $Q$ 上，
$$
         A_i\gtrsim\overline A+\operatorname{Av}_{Q} A
                       \qquad(i\in Q).
$$
确实在[面窗到单点 (2)](../arm/plane.md#保留好点的面窗与体窗)及[体窗到单点 (2)](../amplitude/point.md#三维窗)中，每一行都合格。离开大邻域的全格二点损失可取到 $g_s$ 的任意小固定倍，见[留盒比较](../arm/transfer.md#真实外端)。$\overline A=0$ 时普通 Wick 界给 $A_P=0$。

对每个 $i\in P$，取
$$
   F_i=\{j\in P: |j-i|_\infty\ge c s,\ A_j\le K\overline A\}
$$
使 $|F_i|\ge3n/4$。按[差向交换后的求和 (4)](../fractal/diagonal.md#第一枚外腿的普通响应)，全 $M$ 和由 $j\in F_i$ 的和上盖至常数倍。对 $j\in F_i$ 的
$$
                 C(2i-y-j)\gtrsim b_s A_i
$$
仍是[一枚普通近腿 (5)](../fractal/diagonal.md#一枚普通近腿和任意弱外腿)。该步取的分离辅助点对保留在 $i$ 附近的三维内窗。剔除 $A_u$ 大的辅助点时，用三维平均及单点下界，故只须 $A_u\lesssim A_i$。真正的面点 $j$ 满足 $A_j\lesssim A_i$，且与这些辅助点分离。不需只在平面内找到三点下界。

现在在背景 $y-i$ 上按[第二次开迹 (6)](../fractal/diagonal.md#在另一背景上合并同号腿)从 $x$ 到 $i$。中间核在 $F_i$ 上每项至多为 $C(G(j,k)+g_s)$，行和至多 $C n g_s$。到终点的核在 $F_i$ 上彼此常数倍可比，最小值至少为 $c b_s$。由该文的一访、二访 Cauchy 步得到
$$
           n^{-1}\sum_{j\in F_i} M_{ij}\lesssim (g_s/b_s) h_i .
$$
求和即 $A_P\lesssim H_P$。有界 $s$ 可用[固定荷的局部换位](../../embedding/energy.md#有界电荷的局部换位)。若外端本身带振幅，先吸入耦合，末尾把两枚端腿的共同因子乘回。

## 在面片上分格

用[两条弱链与普通桥的联合矩证明](../../non-gaussianity/fourarm/pair.md#同时交换两枚弱端)。令 $\Pi$ 为两枚负腿 $x,y$ 到在 $P$ 上求和的两枚正腿的配对测度，$\Theta$ 为两链合计的 $P$ 内时间。取
$$
         Z=A_P+H_P+\frac1{n^2g_s}\int(\Theta/\gamma_s)^2\,d\Pi .
$$
下面列出面片版中所有尺度和位置费用。以 $B\subset P$ 表边长 $d$ 的正方子格块，$N=d^2$。取大奇数 $m$，$m$ 个标记在 $B$ 上，互距至少 $d/J$，$J$ 固定充分大。对该文 (3) 的表
$$
           2\sum_{j=1}^m \sigma_j i_j+e(u-v)-x-y,\qquad
           \sum_j\sigma_j=1,\quad e\in\{0,1\}
$$
仍用同一差向交换。$e=1$ 时 $u,v$ 在 $P$ 上，二者距各标记至少 $d/J$，二者之间可重合。下面的平均按全部位置数归一，带分离指示。得到
$$
 \operatorname{Av} C\left(2\sum_j\sigma_j i_j+e(u-v)-x-y\right)
           \lesssim_{m,J}(s/d)^8 Z b_d^m g_s^e .                  \tag{2}
$$

* 保护偶极的辅助点也在 $B$ 中，离对应标记距离介于 $d/(16J)$ 与 $d/(8J)$，每处有 $\gtrsim_J N$ 个选择。分离偶极下界只用局部二点下界与分离点的全格上界。若需加大内部二点相对交叉点的比，可先把辅助点的小环缩小一个只依赖 $m$ 的固定倍数。左输出无弱端，沿用原来的分离字上界。两额外位置 $u,v$ 过近时的费用 $1+G_\infty(u,v)/g_d$ 对两个面点的平均有常数上界，上节行和已足够。
* 按原文[右输出的两条弱链](../../non-gaussianity/fourarm/pair.md#右输出的两条弱链)，若两弱链去不同标签位置，保留两枚普通端及 $k\le2$ 个标记。每个保留位置使用不同的求和变量，平均系数至多为 $C_{m,J}/N$。释放的其它配对仍各付局部 $g_d$ 或 $b_d g_d$。保留项的平均至多为
    $$
            C_{m,J}N^{-k-2} n^2g_s Z\gamma_s^k
                \le C_{m,J}(s/d)^8 g_s Z b_d^k .
    $$
    若两弱链同去一处二荷，保留项至多 $C_J\gamma_s H_P/N\le C_J(s/d)^4 g_s Z b_d/g_d$，用 $g_d/g_s\lesssim(s/d)^2$。与左输出和保护偶极的幂相消，正是 (2)。整个交换取带标号的端，未将两弱腿分拆成两个二点。

令 $U(B)$ 是 $\int T_B^m\,d\mu$ 与 $(n^2g_s)^{-1}\int\Theta_B^m\,d\Pi$ 之和。按[同一时间抽样的分离或聚集](../../non-gaussianity/fourarm/pair.md#合并两种时间)，
$$
      U(B)\le C_m\sum_{B'}U(B')
               +C_{m,J}(s/d)^8 Z\gamma_d^m .
$$
子块 $B'$ 有 $O(J^2)$ 座，边长在 $[d/(2J),2d/J]$，必要时使其有界重叠。取 $D_2<\rho<2$，则 $\gamma_d/\gamma_s\lesssim(d/s)^{2-\rho}$。先选 $m$ 使 $(2-\rho)m>10$，再增大 $J$，第一项按 $(s/d)^8\gamma_d^m$ 归纳时可吸收。也可以直接用等价单位 $\gamma_s(d/s)^{2-\rho}$ 归纳以免逐层累计正规变化常数。底层 $d$ 有界，各个 $U(B)\lesssim_{m,J}\gamma_s H_P+A_P$，因为单点合计时间至多一，且 $\Pi$ 的总量是 $n^2g_s A_P$。故 $U(P)\lesssim_m Z\gamma_s^m$。

在 $\Pi$ 上用零次矩与第 $m$ 次矩插值，得 $Z\le A_P+H_P+C_m A_P^{1-2/m} Z^{2/m}$。于是 $Z\lesssim_m H_P$，并可在 $\mu$ 上用一次和第 $m$ 次矩插值。令 $m$ 任意大，最后用二次矩及 $\mu(1)=G(x,y)$ 即得 (1)。
