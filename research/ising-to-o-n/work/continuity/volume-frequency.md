# 临界 Wick 假设下相关体积的超界频率

取[正场相关体积](response-volume.md)的三维临界球面模型、有限 $N\ge2$、$\beta=\beta_{\rm ord}$ 或 $\beta_*$，以及该文的选态和归一化。用 $p(h)$ 记齐次磁场增压，$g(\mu)$ 记[单平面的体化学势增压](density-energy.md)。写
$$
    \chi(h)=M(h)/h,\qquad r(h)=(h^2\chi(h))^{-1/3},\qquad
    Q(h)=\big(\xi(h)/r(h)\big)^3,\qquad
    S_R=\sum_{Q_R} K_0(x).
$$
$K_h$ 是一个单位横向坐标的二点，$Q_R=[-R,R]^3$。以下为研究证明，待复核。

## 结论

记 W 为零场按方差单位的**每个**磁场标度极限都满足四点 Wick 分解。对每个固定 $B<\infty$，W 迫使
$$
 \boxed{\begin{aligned}
   \liminf_{n\to\infty}
        \frac1n\#\{1\le j\le n:Q(2^{-j})>B\}&\ge \delta,\\
   \liminf_{n\to\infty}
        \frac1n\#\{1\le i\le n:2^{3i}g(2^{-i})>B\}&\ge\delta'.
 \end{aligned}}                                                      \tag{1}
$$
下列是可取的常数。

| 分量与端点 | $\delta$ | $\delta'$ |
|---|---:|---:|
| 每个有限 $N\ge2$，两个端点 | $1/100$ | $1/150$ |
| $N=2,3,4$，两个端点 | $1/2$ | $1/3$ |
| $N=2$，自由磁化率端点 | $8/13$ | $4/9$ |

因此只要任一行的任一估计在某个有限 $B$ 失败，就有**非高斯重构子列**。例如在越来越长的前缀上有界的经验分位数可以代替全尺度的上界。下面证明的反向结论还会给出一列没有二点接触质量、正窗的对数矩母函数有严格次二次幂上界的极限。未证明这些经验分位数在实际临界模型中有界。

## 一　磁化率的纪录

令
$$
 h_j=2^{-j},\qquad C_j=\chi(h_j),\qquad
 y_j=\log_2 C_j,\qquad R_j=r(h_j),\qquad x_j=\log_2 R_j=(2j-y_j)/3 .
$$
$0\le y_{j+1}-y_j\le1$，故 $1/3\le x_{j+1}-x_j\le2/3$。有
$$
           y_j\ge \gamma j-O(1),\qquad
           \gamma=\tfrac12
            \quad\text{或在最后一行取 }\gamma=\tfrac8{13}.          \tag{2}
$$
第一条是[临界下界 (8)](density-energy.md#四三次量级的下界出现频率)。最后一行用[镜面折叠的改进](../xy-threshold/mirror.md#直接推论) $S_R\gtrsim R^{4/3}$。具体地 $b_R=(R^3S_R)^{-1/2}$，$\chi(b_R)\gtrsim S_R$ 来自二阶矩和反射铺满，$S_R\gtrsim b_R^{-8/13}$，再用相邻 $b_R$ 的倍率有界。均不需要正场上界。

在任一 $h_j$ 还有反方向的
$$
                              S_{R_j}\le C C_j .                    \tag{3}
$$
在零场取 $h_j$ 乘 $Q_{R_j}$ 上的单分量和作指数。其对数矩母函数由[反射铺满](massless-square.md#四每点压强与大盒)至多为
$|Q_{R_j}|p(h_j)\le |Q_{R_j}| h_j^2 C_j\le C$，下界由 $\cosh$ 的二次项和零场盒方差比较得到 (3)。

固定 $0<\eta<\gamma$。称 $j$ 为纪录，若 $y_j-\eta j$ 达到从零至 $j$ 的最大值。由单步上升量至多 $1-\eta$，前 $n$ 步的纪录数至少为
$$
                       \frac{\gamma-\eta}{1-\eta}n-O(1).            \tag{4}
$$
在任一无穷纪录列若
$$
                              S_{R_j}\ge c C_j                       \tag{5}
$$
有固定 $c>0$，就可直接得到所需的非高斯子列。下面说明理由。

令格距 $R_j^{-1}$，场的单位用 $h_j=(R_j^3 C_j)^{-1/2}$。(3) 和 (5) 保证与方差单位相差有界正倍数且远离零，由[临界场紧性](endpoint.md)可取有全部矩收敛的非零子列。由 (3) 及纪录条件，
$$
       \frac{S_{R_i}}{C_j}\le C 2^{-\eta(j-i)}
                          \le C(R_i/R_j)^{3\eta/2}\quad(i\le j),
$$
故极限二点没有接触原子。对 $t\ge1$ 固定，充分大的纪录上按 $2^{j-i}\le t<2^{j-i+1}$ 得
$$
          \chi(t h_j)/C_j\le 2^\eta t^{-\eta},\qquad
          R_j^3 p(t h_j)\le 2^\eta t^{2-\eta} .
$$
$t\le1$ 时用 $R_j^3 p(t h_j)\le t$。对任一非负光滑紧支窗 $f$ 逐点应用反射铺满，按[零场次高斯界](response-volume.md#一同一探针和两种背景)可传极限，得
$$
                       \log\mathbb E e^{t\Phi(f)}
                              \le C_f(1+t^{2-\eta}).                 \tag{6}
$$
对非零这样的窗，方差严格正，故由[零点论证](response-volume.md#六严格四点与重构)四阶累积量严格负，且实时间重构非高斯。这一部分没有假设 (H) 或 (1) 失败。特别地 W 会迫使每一组固定 $\eta$ 的所有纪录上 $S_{R_j}/C_j\to0$。

## 二　低分量的计算

对 $N=2,3,4$ 有 $K_h(x)\le K_0(x)$，见[圆周正场](../lee/response.md#正场与分离源)和[两组振幅](../ising-ii/vector.md)。只要 $Q(h_j)\le B$，正场的位移有至少一半质量落在 $Q_{D R_j}$，其中 $D$ 只依赖 $B$。所以 $C_j\le2S_{D R_j}\lesssim_B S_{R_j}$。在 W 下，对每个固定 $B$，充分大的纪录只可能有 $Q(h_j)>B$。用 (4) 再送 $\eta\downarrow0$，得最后两行的第一式。

## 三　一般分量的局部比较

下文取 $N\ge3$，不使用横向核逐点单调性。称 $j$ 良好，若 $Q(h_j),Q(2h_j)\le B$，不妨设 $B\ge1$。先给两个只需指定尺度的估计。

**磁化的增量。** 在充分大的良好指标，
$$
                     M(2h_j)\ge(1+c_B) M(h_j).                      \tag{7}
$$
这是[纵向不退化](response-volume.md#二有界相关体积迫使纵向响应不退化)的局部版本。为清楚起见，若有反例列 $h=h_j$ 满足 $M(2h)/M(h)\to1$，记 $r=r(h)$。固定 $L$，在 $h$ 背景上取
$U=h\sum_{Q_{L r}}(X_i-M(h))$。由[中心化反射铺满 (9)](massless-square.md#四每点压强与大盒)，
$$
    0\le\log\nu_h e^U\le |Q_{L r}|\,[p(2h)-p(h)-hM(h)]
              \le C L^3[M(2h)/M(h)-1]\to0 .
$$
因 $\nu_h U=0$，$e^U-1-U\to0$ 在一次均值，故 $U\to0$ 依概率。由同向场次高斯界，$e^U\to1$ 在全部固定有限次均值。所引证明 (5) 及以后的步骤只用这一输入、$\xi(h),\xi(2h)\le B^{1/3} r$ 及[同一探针](probe-field.md)。故在 $I=Q_{D r}$ 上，先固定 $D$ 再送 $L\to\infty$，得 $h\sum_I Y_i$ 在两齐次场下的方差差趋零。但除以 $h^2 |I|\chi(h)$ 后，第一份至少是 $1-C_B/D$，第二份至多是 $\chi(2h)/\chi(h)\to1/2$。取大 $D$ 矛盾。

**与严格零场相接。** 简记 $P_h(v)=\log\nu_h\exp(\sum_i v_i Y_i)$。对良好指标 $k$ 和非负表 $v$，若其支撑在 $Q_{R_k}$，有
$$
     |P_{h_k}(v)-P_0(v)|\le
                   C_B \|v\|_1\, R_k^{-1/2}\sqrt{1+k}.              \tag{8}
$$
事实上在[两背景 (3)](response-volume.md#一同一探针和两种背景)取 $s=h_k$ 与零，得
$$
        |P_s(v)-P_0(v)|\le s\sum_i\sqrt{(K_s v)_i(K_0 v)_i}.
$$
对此用有限周期图，固定 $s$ 先取热力学极限，正场一端由[加权旋转](../ising-ii/positive.md#加权旋转)有统一指数尾，另一端只需 $K_0\le1$。在 $|i|_\infty>s^{-2}$ 的和用同一指数尾，因 $R_k\lesssim s^{-1/2}$，乘 $\|v\|_1$ 以外的因子小于 $s$ 的任意固定正幂。余下用 Cauchy，
$$
 \begin{aligned}
     \sum_{|i|_\infty\le s^{-2}}
                   \frac{(K_0 v)_i}{1+|i|^2}&\le C\|v\|_1(1+k),\\
     \sum_i(1+|i|^2)(K_s v)_i &\le C_B \|v\|_1 C_k R_k^2 .
 \end{aligned}
$$
第一行用 $K_0(i-j)\lesssim(1+|i-j|)^{-1}$，在半径 $l$ 的二进壳上关于 $i$ 的和至多为 $C l^2$，对任意 $j$ 一致。第二行用支撑及二阶矩。因 $s^2 C_k R_k^3=1$，即得 (8)。

## 四　挑选前方有足够多良好指标的纪录

若第一行关于 $Q$ 的断言失败，可取无穷多个 $n$，使 $1,\ldots,n$ 中 $Q(h_i)>B$ 的个数少于 $n/100$。因此不良好的个数至多 $n/50+1$。在 $1,\ldots,n$ 删去所有这样的起点 $j$，即有某个 $j\le l\le n$ 使 $[j,l]$ 中的良好指标不足一半。删去的个数至多 $n/25+2$。确实从最左的待删点起取一个见证区间，再从其右端以外最左的待删点继续，得到不交覆盖，每段长度至多是不良好个数的两倍。

取 $\eta=1/8$。按 (4)，前 $\lfloor n/8\rfloor$ 步中有至少 $3n/56-O(1)$ 个纪录，故可选未删去且趋于无穷的纪录 $j\le n/8$。取任一良好 $k\in[n/2,n]$。由 (7)、$M$ 单调及每个 $[j,l]$ 中良好指标的下界，
$$
       M(h_l)\le C_B 2^{-c'_B(l-j)} M(h_j)\quad(j\le l\le k),
       \qquad
           \int_{h_k}^{h_j}\chi(u)\,du\le C'_B M(h_j).
$$
最后在每个二进区间用 $\chi(u)\le M(2h_l)/u$ 再求和。按[两背景探针 (3)](response-volume.md#一同一探针和两种背景)沿这段正场积分，结合 (8)，对于支于 $Q_{R_j}$ 的任意非负表，
$$
   |P_{h_j}(v)-P_0(v)|
    \le \|v\|_1\big[C_B M(h_j)+ C_B R_k^{-1/2}\sqrt{1+k}\big]
    \le C'_B\|v\|_1 M(h_j).                                        \tag{9}
$$
最后用 $R_k\ge 2^{k/3}$ 以及 $M(h_j)\ge c2^{-j/2}$，因而第二项相对趋零。这里取远端 $k$ 的作用是把 (8) 的对数损失消去。无须知道 $n$ 以后的任何相关体积。

现在 $j$ 本身良好。[压强半径的局部方差比较](response-volume.md#三压强半径与零场方和)可直接使用。确切地，取 $I=Q_{\epsilon R_j}$，$v=\mathbf1_I/(\epsilon\sqrt{|I| C_j})$。由 $\xi(h_j)\le B^{1/3} R_j$ 及对角子格的频率比较，$P_{h_j}(v)\ge c_B>0$，其中常数与足够小的固定 $\epsilon$ 无关。(9) 右端至多 $C_B\sqrt\epsilon$，而 $P_0(v)\le S_{2\epsilon R_j}/(2\epsilon^2 C_j)$。取小 $\epsilon$ 即得 (5)，从而得到与 W 不相容的场极限。这完成第一行关于 $Q$ 的证明。

## 五　传至零场化学势

在[联合增压 (6)](density-energy.md#二与齐次磁场的联合凸性)取 $u=2^{-\lfloor x_j\rfloor}$，有
$$
         Q(h_j)^{2/3}=R_j\rho(h_j)
                       \le C\,[1+2^{3\lfloor x_j\rfloor}g(u)]
$$
因为 $1\le R_j u<2$。指标 $i=\lfloor x_j\rfloor$ 最多重复三次，且 $x_j\le(2-\gamma)j/3+C$。所以关于 $Q$ 的每个下密度 $\delta$ 都给关于 $g$ 的下密度 $\delta/(2-\gamma)$，只需为前 $n$ 个 $i$ 取前 $\lfloor3(n-C)/(2-\gamma)\rfloor$ 个 $j$，再让阈值作固定倍数的变化。代入即得 (1) 的第二式。反向若此式对某个阈值失败，上述计数直接使关于 $Q$ 的相应门槛失败，故仍是第一节给出的非高斯子列。
