# 随机圆周图的零增压区域恰由二点距离决定

在 $\mathbb Z^3$ 给定平移不变、平移遍历的半径表律 $\lambda$，$0<r_i\le1$，只要求
$$
                    \mathbb E_\lambda|\log r_0|<\infty .
$$
在边 $ij$ 上用 $t r_i r_j,\ t>0$。单独在这一张圆周图上取全格自由二点
$$
     g_r(x,y)=\langle\cos(\theta_x-\theta_y)\rangle^0_{t,r},
                    \qquad d_r(x,y)=-\log g_r(x,y).
$$
这里用角本身，二点没有外乘端点半径。令 $a\in\mathbb R^3$，将[接线盒](wired.md)的偏移改为三个格方向分别取 $a_j$，无实场。记 $G_t(\lambda;a)$ 为其对数配分比的每点期望极限。该文次可加证明只须对三个方向分别补出盒边项，故极限仍存在。$a=\mu\mathbf e_1$ 时即为原来的 $G_t(\lambda;\mu,0)$。以下为研究证明，待复核。

## 定理

有确定的连续半范数 $\tau$ 满足
$$
     \tau(v)=\inf_{n\ge1}\frac1n\mathbb E_\lambda d_r(0,nv)
             =\lim_{n\to\infty}\frac{d_r(0,nv)}n
              \qquad (v\in\mathbb Z^3).
$$
极限在 $L^1$ 中成立。并且
$$
 \boxed{\quad
      G_t(\lambda;a)=0
              \quad\Longleftrightarrow\quad
         a\cdot v\le\tau(v)\quad\text{对一切 } v\in\mathbb R^3.
       \quad}                                                       \tag{1}
$$
等价地，只须检验 $a\cdot v\le\mathbb E_\lambda d_r(0,v)$ 于所有整格 $v$。若半径律具有格子立方对称，沿第一轴的零增压区间恰为 $[-\tau(\mathbf e_1),\tau(\mathbf e_1)]$。因为半范数在其余两轴反号下不变，可将 $v$ 与它的反号像平均。

这里的指数率用先取对数再平均。对照[原球面模型的横向质量](../../continuity/charge-mass.md)，通常不能将两种平均次序交换。本页不要求已知任一宽度上转移算子的谱，亦不要求半径有独立性。

## 二点距离

给定 $\theta_z=0$。由 Ginibre，同向实场下两点的余弦协方差非负，正弦二点也非负。故在有限自由图上
$$
            g(x,y)\ge g(x,z)g(z,y).
$$
同一比较可把所有边增加到全格。单边的 $I_1(J)/I_0(J)$ 在 $0\le J\le t$ 上至少为正的常数乘 $J$，故 $d_r$ 有三角不等式且单步期望有限。其平均距离次可加且平移不变。先在整格定义 $\tau$，再由齐次性延至有理点，由期望的单步界给出的 Lipschitz 性延至实空间。

给出所需的随机收敛细节。对于固定 $v$，$d_r(0,nv)/n$ 的均值趋于 $\tau(v)$。将两端同时平移任一固定向量 $y$，按三角不等式，在 $L^1$ 中只改动 $O_y(1/n)$。令 $k$ 固定，用长度 $kv$ 连续拼接，余段平均长度至多 $C_v k$。对有限立方体 $B$ 中的起点 $y$ 作平均，再对每段减去其每步均值，按三角不等式有
$$
 \limsup_n\mathbb E\left(\frac{d_r(0,nv)}n-
                    \frac{\mathbb E d_r(0,kv)}k\right)_+
   \le \frac1k\mathbb E\left|
        \frac1{|B|}\sum_{y\in B}d_r(y,y+kv)-\mathbb E d_r(0,kv)\right| .
$$
平移遍历性使右边趋零，再送 $k\to\infty$。与均值极限合用即给 $L^1$ 收敛。用期望单步界逼近有理方向，还得
$$
    \sup_{|x|_\infty\le C n}
         n^{-1}\mathbb E|d_r(0,x)-\tau(x)|\longrightarrow0
                       \qquad (C<\infty).                           \tag{2}
$$
这里只把上确界放在期望外面。

## 一条便宜的路就能增压

若右侧条件失败，取整格 $v$ 使 $a\cdot v>\mathbb E d_r(0,v)$。用单调的自由图逼近，选固定长方体 $B$ 含 $0,v$ 使其自由二点仍满足
$$
             \delta=a\cdot v+\mathbb E\log g_{B,r}(0,v)>0 .
$$
有可积上界，因为可保留一条盒内格路。选 $v$ 的任一非零坐标作纵向，读数从该方向一端走到另一端。必要时改变轴的正向约定。将 $B$ 沿 $v$ 连续平移 $k$ 份，取并图，首末点分别为 $0,kv$。大盒纵向比这串图两端各多固定宽度，用固定长度的格路将首末点顺纵向分别接到大盒的两端面，端点记为 $x,y$。这条通道的自由二点按三角不等式及增边有
$$
     a\cdot(y-x)+\mathbb E\log g_{\rm tube}(x,y)\ge k\delta-C .
$$

只锁定 $x,y$ 的通道增压至少为
$a\cdot(y-x)+\log g_{\rm tube}(x,y)-C_t$。事实上在自由图上两端角差有归一化的连续密度，读其 Fourier 系数，常数项为一，正负一阶为上述自由二点，所有系数非负。两端均取角零、加常偏移后，按守恒每个整数 $q$ 项多因子 $e^{q a\cdot(y-x)}$，保留一阶即可。分母为原角差密度在零的值，由一个端点的条件密度界至多为 $e^{C_t}$，不随长度增加。

横向边长取 $C_v k$，$C_v$ 足够大。可将这条通道作至少 $c_B k^2$ 个横移使它们在大盒中互不相交。确实每个纵向切片的横向直径由 $B,v$ 一致控制，取间距大于这一直径的平移格即可。在大盒内删去其它边、去掉非必要的角锁定，只降低增压，由[纯虚偏移单调性](../../lee/potential.md#纯虚偏移的单调性)。各通道的对数配分比相加。先取期望再除以大盒体积，$k\to\infty$ 得严格正的下界。

## 从实际倾斜律向内切一刀

以下设 $a\cdot v\le\tau(v)$ 对所有方向成立。取边长 $n$ 的立方体，内边界锁定在角零。把每条边的两个有向次数记为 $N_l^+,N_l^-$，总数为 $N_l$，净量为 $I_l=N_l^+-N_l^-$。按正向格轴编号，约束为锁定点以外散度为零。无偏移概率用 $P$，加偏移后用 $Q$，均在给定 $r$ 后计算。以 $L_n$ 表示这张图的对数配分比。则
$$
               L_n=\mathbb E_Q\sum_l a_{j(l)} I_l
                               -D_{\rm KL}(Q\Vert P).               \tag{3}
$$
两种计数的边权为 $(t r_i r_k e^{\pm a_j}/2)^m/m!$。分母至少包含空项，去掉守恒后仍有
$$
                \mathbb E_Q\sum_l N_l\log(2+N_l)\le C_{t,a} n^3 .
                                                                        \tag{4}
$$
确实对该和取充分小正参数的指数矩，阶乘给每条边一个统一有限常数，再用 Jensen。

取 $0<\epsilon<1/8$ 固定。在距原边界 $\epsilon n$ 至 $2\epsilon n$ 的整层中均匀选一层，以所围且含此层的立方体为 $D$。记 $q_i$ 为 $D$ 内边在边界点 $i$ 的出减入净量，内部其它点为零。它由被切断的边决定。以下 $\mathbf E$ 同时平均 $r$、所选层和 $Q$。各切口的断边互不重复，每点至多接六条，故
$$
   \mathbf E\sum_{i\in\partial^-D}|q_i|\log(2+|q_i|)
                         \le C\epsilon^{-1} n^2 .                    \tag{5}
$$
$\partial^-D$ 是内边界。界外部分含切断边，(3) 右端第一项在这部分的绝对贡献至多 $o_\epsilon(1)n^3$，其中 $o_\epsilon(1)\to0$ 当 $\epsilon\to0$。由边数至多 $C\epsilon n^3$，在 $N_l>K$ 处用 (4)，取 $K=\epsilon^{-1/2}$ 即得。

令 $P_q,Q_q$ 为这份边界净量的律。相对熵至少为
$$
          D_{\rm KL}(Q_q\Vert P_q)
             =\mathbb E_Q[-\log P_q(q)]-\mathcal H(Q_q),
$$
$\mathcal H$ 是离散熵。平均熵至多 $C_\epsilon n^2$，可用逐点正比于 $e^{-|q_i|}$ 的乘积分布比较。把 $q$ 中正负号按重数分别列为 $x_1,\ldots,x_k$ 和 $y_1,\ldots,y_k$，$2k=\sum |q_i|$。有
$$
       P_q(q)\le
          \left\langle\prod_{\alpha=1}^k
                  z_{x_\alpha}\bar z_{y_\alpha}\right\rangle^0_{D,r}
            \le k!\exp\left\{-\min_\pi\sum_\alpha
                              d_r(x_\alpha,y_{\pi(\alpha)})\right\}.
                                                                        \tag{6}
$$
这里 $z_i=e^{\mathrm i\theta_i}$。第一步把内外两部分的次数分别求和，分母只保留 $q=0$。外部的系数与零系数之比是原实角积分中一份模一的 Fourier 词的期望，至多为一。内部给自由角图的相应系数，可按反号选择插入方向。第二步用[带标签复 Wick 式 (2)](../../loop/overlap.md#极点以内)和自由增边。空表按一计算。由凸性及 (5)，
$\mathbf E\log k!\le C_\epsilon n^2\log(2n)$，例如用 $\log(2+2k)\le\log|\partial^-D|+\log(2+2k/|\partial^-D|)$。

## 边界端点只需大部分好

任取 $\eta,\delta>0$。对每个切口，在直径 $O(n)$ 的共同区域内取一组 $O_\delta(1)$ 个确定格点，使每个边界点距最近代表至多 $\delta n$，记代表为 $b_i$。以 $d_r(i,b_i)>\eta n$ 为坏点。按单步期望界，每个点为坏的概率至多 $C\delta/\eta$。由 (2)，除了概率趋零的环境，所有代表之间同时有
$$
                    d_r(b,b')\ge\tau(b'-b)-\eta n.
$$
这个例外事件可依赖所选层，概率界对所选层一致。在其外，任意两个好点有
$$
                 d_r(i,j)\ge a\cdot(j-i)-(3\eta+C_a\delta)n .
$$
把例外环境的整层都列为坏点。按 (5) 对大于 $K$ 的 $|q_i|$ 截断得
$$
     n^{-2}\mathbf E\sum_{\rm bad}|q_i|
        \le C K(\delta/\eta+o_n(1))+C_\epsilon/\log(2+K).
$$
允许实际流偏向坏点。

在 (3) 中，$D$ 内边的第一项恰为 $\sum_\alpha a\cdot(y_{\pi(\alpha)}-x_\alpha)$，配对任意。取 (6) 的最优配对。两端均好的项扣掉距离后每项至多 $(3\eta+C_a\delta)n$，含坏端点的至多 $C_a n$。代入前述各界，固定 $\epsilon$，先令 $n\to\infty$，再令 $\delta\to0,\ K\to\infty,\ \eta\to0$，就得到 $G_t(\lambda;a)\le o_\epsilon(1)$。令 $\epsilon\to0$ 即证 (1)。

这一方向保留了大盒原有倾斜下的流量。若直接在最外边界使用 Wick 界，(4) 本身不给那一张边界上的面积阶计数，不能据此忽略配对数或坏点。
