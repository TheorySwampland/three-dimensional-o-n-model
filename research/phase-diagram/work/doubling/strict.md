# 近邻同号二荷的严格余量

研究推导，待复核。三维最近邻单位球面模型，固定有限整数 $N\ge2$，偶周期立方盒，齐次场 $hX$，令 $z=X+\mathrm iY$，$M=\langle X_0\rangle$，
$$
        c_2=\langle z_0^2\rangle,\qquad
        A_{ij}=\frac{\langle z_i z_j\rangle}{c_2},\qquad
        \lambda_h=3\beta A_{0,e_1}.
$$
在零场取 $h\downarrow0$ 的比值，等价于同时插入 $(\sum_x\bar z_x)^2$，即[两枚均匀标签](charge.md#均匀两枚端点标签)中的 $\lambda_1$。

## 结论

任给正紧逆温区间及有限常数 $H$，存在 $\epsilon>0$，在充分大的偶周期上对全部这些逆温和 $0\le h\le H$ 一致有
$$
                \boxed{\quad \lambda_h\ge 3\beta+\epsilon .\quad}   \tag{1}
$$
这加强了[非零频率的半正定下界](../../../ising-to-o-n/work/phase-diagram/quadratic.md#三正二次型的下界)。特别在所有有序点，沿 $X$ 的选向态 $\nu$ 有
$$
  3\beta\,\nu(X_0 X_{e_1}-Y_0Y_{e_1})
           \ \ge\ (3\beta+\epsilon)\,\nu(X_0^2-Y_0^2).
$$
这里只用先取周期极限再撤同向正场，见[正场与支撑面](../../../ising-to-o-n/work/continuity/face.md)。下界不要求两阈值重合或有序集连通。

证明若干步。首先说明带两枚同号腿的配对图即使场任意小，在大立方窗中每单位体积的平均能量也不能高于零场极限。然后若 (1) 失效，同号二次型和它对任一局部星的导数会出现等号。球面分部将强迫上述实物图的能量严格超出允许值。

## 一个带荷窗口

这里取 $h>0$。令 $\mathcal Z$ 是原配分，$\mathcal Z^{(k)}=\mathcal Z\langle z_k^2\rangle$。两根腿必须都接到场腿，球面配对展开非负。记 $\mathbb E_k$ 为这份展开归一后的期望，$K_e$ 是普通边 $e$ 的副本数。令 $D=k+Q_R$，$\partial D$ 表示跨越 $D$ 的边集，假设周期边长大于 $4R+4$。写 $Z_D(\gamma,h)$ 为自由立方盒内的无标签配分。在 $D$ 内普通边改取 $\gamma$，其余不变，带荷配分记作 $\mathcal Z^{(k)}(\gamma)$。在 $\beta,\gamma$ 同属给定正紧区间时，
$$
     \boxed{\quad
       \frac{\mathcal Z^{(k)}(\gamma)}{\mathcal Z^{(k)}(\beta)}
       \ \le\ e^{C R^2}\frac{Z_D(\gamma,h)}{Z_D(\beta,h)} .
      \quad}                                                        \tag{2}
$$
$C$ 独立于 $h\in(0,H]$、周期大小和 $R\ge1$。关键在 $h$ 可远小于任何给定盒的体积倒数。

### 切开边界

跨边按
$$
          s_x\cdot s_y=\tfrac12(z_x\bar z_y+\bar z_x z_y)
                                 +\sum_{l=3}^N s_x^l s_y^l
$$
展开，$x$ 在内，$y$ 在外。每一侧中，$z,\bar z$ 相互收缩给二，与 $X$ 收缩给一，同号收缩为零，其余实轴只与同轴收缩，故逐项非负。令 $q$ 为外侧边界腿的正荷数减负荷数，令 $r=\max(0,\min(q,2))$。外侧至少 $r$ 枚正边界腿接到场。内侧有两枚根腿，所以至少 $2-r$ 枚正腿接到场，包括可能的正边界腿。

用以下两项界。对外侧，指定这 $r$ 枚正边界腿的位置 $y_1,\ldots,y_r$，只留它们的外侧配分记为 $Z_{\rm out}(y_1,\ldots,y_r)$，仍带原场。将这几条接到场的路径完整读出并删去，余图的其它指定腿给绝对值至多一的自旋单项式。因此这部分权至多是 $Z_{\rm out}(y_1,\ldots,y_r)$。这里指定的是起腿，未预先指定场腿位置。删路用[停留时间计算](occupancy.md#删去不触根的路)，余图有削弱的实际半径及相应场，故同一上界对每份记录成立。只剩 $r$ 枚正腿时本来都须接到场，故将读出的路径重新求和恰有上述比较。

对内侧，指定 $2-r$ 枚接场的正腿，再指定所接的各个场腿位置。抽出被选的场腿，按有序选择抵消 Taylor 阶乘，每枚给 $h$ 和指定位置的 $X$ 插入。给这些插入求和时可去掉指定配对限制，剩余矩的绝对值至多一。因此内侧受
$$
                         (h|D|)^{2-r}\, Z_D(\gamma,h)
$$
控制。若总共有 $l$ 枚跨边副本，选择上述正腿至多付 $(l+2)^2$。跨边各项的系数和至多 $(C|\partial D|)^l/l!$。对 $l$ 求和给
$$
 \mathcal Z^{(k)}(\gamma)\le
      e^{C R^2} Z_D(\gamma,h)
                \max_{0\le r\le2,\ y_1,\ldots,y_r}
                         h^{2-r} Z_{\rm out}(y_1,\ldots,y_r).
$$
最大值在外侧边界点上取，允许重复，$r=0$ 表示无标签外侧配分。

### 分母的两条短路

对最大值中的任一选择，仅保留 $r$ 条给外侧正腿的跨边副本，内侧负腿沿 $D$ 内长度 $O(R)$ 的确定路接到 $k$ 的正腿。其余 $2-r$ 枚正腿在 $k$ 直接接场。此部分至少给
$$
            e^{-C R} h^{2-r} Z_{\rm out}(y_1,\ldots,y_r)
                                       Z_D(\beta,h).
$$
确实，跨边至多两条，含重复边的常数也有正下界。内侧指定的路可分别取简单路。给副本编号后逐步选择，每条指定边的阶乘抵消，只留下边强。两条路径允许重叠，因为从编号的根腿追踪可恢复所选副本。原自由真空图在位置 $u$ 的普通与场入射数之和记为 $d_u$。新路径在该点占 $a_u\le2$ 个配对，配对分母给
$\prod_{j<a_u}(N+d_u+2j)^{-1}$。原图 $\mathbb E d_u\le6\beta+h$，由对星边和场的对数导数及单位长度即可。用 Jensen 对数后再对乘积取下界，代价至多 $e^{C R}$。这就证明 (2)。

### 单位体积的能量

设周期趋于无穷，$\beta\to b>0,\ h\to0$。以 $g$ 表示 $b$ 处零场周期极限最近邻点积。则
$$
  \limsup_{R\to\infty}\limsup_{\rm 序列}
       \frac1{|D|}\mathbb E_k\sum_{e\subset D} K_e\ \le\ 3b g.        \tag{3}
$$
事实上在 (2) 取 $\gamma=e^s\beta$，$s>0$，左端是计数指数矩。取对数、除以 $s|D|$ 并用 Jensen，按上述顺序取极限，只余零场压强差商 $[p(e^s b,0)-p(b,0)]/s$。由[平移不变态分类](https://hexagonmath.org/pdf/2612.07648v1#page=1)中定理 1，所有平移不变 Gibbs 态给相同能量，故零场压强在 $b$ 可微，$s\downarrow0$ 得 (3)。这里没有对任意边界的 Gibbs 态作平移不变假设。

## 若同号矩局部取等

反设有周期趋于无穷的序列使 $A_{0,e_1}\to1$。零场比值均可先在各有限盒内取任意准确的正场逼近。取子列使 $\beta\to b>0,\ h\to h_*\in[0,H]$。

由[同号源的对数凹性](../../../ising-to-o-n/work/phase-diagram/charge.md)，矩阵 $A$ 在零和空间上半负定，因为一阶响应是常数向量。于是 $A_{ij}-1$ 是半正定型给出的距离平方，确切地为
$-\tfrac12(e_i-e_j)^{\mathsf T}A(e_i-e_j)$。按三角不等式及格面对称，
$$
           0\le A_{ij}-1\le |i-j|_1^2(A_{0,e_1}-1).
$$
特别每对固定位移都有 $A_{ij}\to1$。若 $h_*>0$，由[齐次正场唯一性](../../../ising-to-o-n/work/continuity/face.md)取极限，再对第二点作空间平均，得到 $c_2=M^2$。这与[单端响应比 (1)](../inequality/ratio.md#有限图)矛盾，因为 $M>0$，$Y$ 的单点方差严格正，$X$ 的方差严格小于它。故 $h_*=0$。

固定 $j$，令 $H_j$ 是入射 $j$ 的全部普通边的能量和，已含 $\beta$。写
$$
              D_j(u,v)=\frac{\langle z_u z_v H_j\rangle}{c_2}.
$$
对任意固定 $k\ne j$ 有
$$
                 D_j(k,k)-2D_j(j,k)+D_j(j,j)\longrightarrow0.       \tag{4}
$$
为此只把 $j$ 星普通边乘 $e^s$，用改动后的**未归一** $z_u z_v$ 矩除以改动前的 $\mathcal Z c_2$，记结果为 $P_{uv}(s)$。它在 $s=0$ 的值和导数分别为 $A_{uv}$ 和 $D_j(u,v)$。各 $s$ 处同号矩阵至多有一个正特征值，因为其减去一个秩一阵后半负定。故
$$
                      f(s)=P_{jk}(s)^2-P_{jj}(s)P_{kk}(s)\ge0 .
$$
$s=0$ 时 $f\to0$。在 $|s|\le1$ 时 $P_{uv}$ 及前两阶导数一致有界，因为 $P_{uv}(s)/P_{uv}(0)$ 是插入两枚正荷后星计数的矩母函数。将场接至公共外点并在该点放两枚负荷，用[真开迹的占用 (1)](occupancy.md#无场多荷)控制该计数即可。于是 $f'(0)\to0$，证得 (4)。这一步不要求改动后的一阶响应仍为常数向量。

## 球面分部及剩余场项

沿 $j$ 点切向量场 $e_X+\mathrm i e_Y-z_j s_j$ 分部，散度为 $-(N-1)z_j$。以 $z_k$ 为测试，包括 $k=j$，得
$$
 D_j(j,k)=\beta\sum_{l\sim j} A_{lk}-(N-1)A_{jk}
             -\mathbf1_{j=k}+\frac h{c_2} R_{jk},\quad
          R_{jk}=\langle(1-X_jz_j)z_k\rangle .
$$
从而每个固定 $j\ne k$ 都满足
$$
    D_j(k,k)=6\beta-N+2+\frac h{c_2}(2R_{jk}-R_{jj})+o(1).            \tag{5}
$$

所需的场项可以不要求 $M/h$ 发散。具体地，
$$
             2R_{jk}-R_{jj}\ge \frac N{N+2}M-2M^3.                  \tag{6}
$$
给定 $s_j$ 后写 $\langle z_k\mid s_j\rangle=a(X_j)+b(X_j)z_j$，$a,b$ 乘上该点未归一密度后均有非负幂系数。这可在 $j$ 外配对，$k$ 的腿接到场或到根分别给两项，亦见[根的条件期望](../neutrality/orthogonal.md#根的条件期望)。当 $k=j$ 时取 $a=0,b=1$。故 $\langle z_j^2 a\rangle,\langle z_j^3 b\rangle\ge0$。绕 $X$ 轴平均给
$$
  \begin{aligned}
  \langle |z_j|^2 z_k\rangle
      &=\tfrac2N\langle a\rangle+\tfrac4{N+2}\langle z_j b\rangle
        +\tfrac{N-2}N\langle z_j^2 a\rangle
        +\tfrac{N-2}{N+2}\langle z_j^3 b\rangle \\
      &\le \tfrac4{N+2}M+\tfrac{N-2}N\langle z_j^2 z_k\rangle .
  \end{aligned}
$$
使用 $\langle a\rangle\ge0$ 和 $\langle z_j b\rangle\ge0$。在 $k=j$ 时第一行也给 $\langle |z_j|^2 z_j\rangle\ge4M/(N+2)$。由[逐次同号插入](charge.md#实场中的同号荷)有 $\langle z_j^2 z_k\rangle\le M^3$。将 $2X_j z_j=z_j^2+|z_j|^2$ 代回即得 (6)。这些同号比较对 $N=2$ 也由[两荷源稳定性](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)直接适用。

## 超出允许能量

记 $s=M/h$，$s_0=\chi_L(\beta)/N$ 为零场单轴磁化率。由同号比值有 $s\le s_0$，$c_2\le M^2$。令 $g_L$ 是当前周期和逆温下零场近邻点积，
$$
            \delta_L=N-6\beta(1-g_L).
$$
存在固定 $\eta>0$ 使
$$
     \delta_L\ \le\ 2-\eta+\frac{N-2+\eta}{N s_0}.                   \tag{7}
$$
事实上在[固定原点的式 (4)](../../../ising-to-o-n/work/phase-diagram/window.md#固定原点)中，每个横向二点 $K_{yz}$ 和纵向协方差 $H_{yz}$ 的差至多为 $(2-\eta)K_{yz}$。这是[单端响应比 (1)](../inequality/ratio.md#有限图)在 $z\sim0$ 使用，$z$ 处的均值为 $g_L$，有一致正下界。此下界也可只保留一条直接键，见[单点钉扎](../../../ising-to-o-n/work/dimer-hit/pin.md)。对全盒求和得到 $\delta_L\chi_L\le N+(2-\eta)(\chi_L-1)$。此固定原点计算只用一个横轴，同样适用于 $N=2$。

取子列使 $s$ 有有限或无穷极限。若 $s\to\infty$，则 $hM/c_2\to0$，由[全温区开迹下界 (1)](../disorder/duration.md)。由 (6)、(7)，
$$
            \liminf\left[2-\delta_L+\frac h{c_2}
                               (2R_{jk}-R_{jj})\right]\ge\eta.
$$
若 $s$ 有界，则 $M\to0$。用 $hM/c_2\ge1/s\ge1/s_0$，同一括号下极限至少是
$$
       \liminf\left[
         \eta\left(1-\frac1{N s_0}\right)+\frac4{N(N+2)s_0}
                    \right]>0 .
$$
这里 $s_0\ge1/N$。故 (5) 及 $g_L\to g$ 说明，对于每个固定 $j\ne k$，
$$
              \liminf D_j(k,k)\ge 6b g+c,\qquad c>0
$$
且 $c$ 不依赖所取位移。另一方面 $D_j(k,k)$ 正是 $\mathbb E_k$ 下入射 $j$ 的普通边总次数。对 $j\in k+Q_{R-1}$ 求和，先沿子列取下极限，再送 $R\to\infty$，得到每单位体积内部边次数下极限至少 $3b g+c/2$，与 (3) 矛盾。这证明 (1)。

此结论给真实格点上两枚标签的严格分离。它未给出[删路后正二次型](../../../ising-to-o-n/work/phase-diagram/quadratic.md#一结论)的期望次序，因而尚未排除重入。
