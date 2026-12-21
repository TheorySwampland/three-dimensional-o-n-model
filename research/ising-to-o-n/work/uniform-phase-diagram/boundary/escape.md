# 任意 Gibbs 态与平移不变态的共同路径

固定三维最近邻单位球面模型，$N\ge2$ 为有限整数，$\beta>0$，$m_*=0$。沿用[正场核](gap.md)的记号，$\pi=\pi_0$ 为唯一平移不变零场态。$\mu$ 是任意零场 Gibbs 态，无须有未受场的方向，不要求是有限铁磁图极限。以下是研究推导，待复核。

## 每个有限割上的比较

记 $\lambda$ 为取齐次实场 $H_\lambda$ 的任一 Gibbs 态。对所有有限格路取[削弱参数](walk.md#每个到访点的削弱参数) $p_x=\sqrt{q_x}$，未访问处 $p_x=1$。令

$$
 \begin{aligned}
    Z_\lambda(p)&=\lambda\exp\left(
       \beta\sum_{xy}(p_xp_y-1)s_x\cdot s_y+
       \sum_x(p_x-1)H_\lambda\cdot s_x\right),\\
    dW_\lambda(\gamma,q)&=\beta^{|\gamma|}
                   Z_\lambda(p)\prod_{x:v_x>0} dA_{v_x}(q_x),\\
    \mathcal K_\lambda(i,j)&=\sum_{\gamma:i\to j}\int dW_\lambda(\gamma,q),\\
    \mathcal A_{\mu,\lambda}(i,j;D)
      &=\sum_{\substack{\gamma:i\to j\\V(\gamma)\subset D}}
                    \int\sqrt{dW_\mu(\gamma,q)\,dW_\lambda(\gamma,q)} .
 \end{aligned}                                                       \tag{1}
$$

$|\gamma|$ 计步数。每条无向边计一次，两项改动都是有限支撑，故定义不涉及无穷体积配分。去掉 $D$ 表示所有有限路。和取扩充非负实数，尤其未假定 $\mathcal K_\mu$ 有限。

若 $\mu\ne\pi$，存在固定点 $i$、有限窗 $F\ni i$ 和 $c_\mu>0$，使每个含 $F$ 的有限集 $D$、每个充分小的 $h\ge 0$ 都满足

$$
 \boxed{\quad
 c_\mu\le
   h\sum_{j\in D}\mathcal A_{\mu,\pi_h}(i,j;D)
       +2\beta\sum_{\substack{j\in D,\ k\notin D\\j\sim k}}
                         \mathcal A_{\mu,\pi_h}(i,j;D).
 \quad}                                                             \tag{2}
$$

要点是给两份外自旋后，施加的两份边界场可以各自张满全部 $N$ 维。取 $h=0$ 时只看穿割前的路径，取 $h>0$ 放大 $D$ 则有

$$
 \boxed{\quad
    c_\mu\le h\sum_j\mathcal A_{\mu,\pi_h}(i,j)
           \le h\sum_j\sqrt{\mathcal K_\mu(i,j) K_h(j-i)} .
 \quad}                                                             \tag{3}
$$

这给出对[异号无穷簇同时存在](interface.md)也适用的上界检验。

**证明。** 先取固定有限支撑的任意实向量表 $t$，用上标 $t$ 表示按 $\exp(\sum_x t_x\cdot s_x)$ 重权并归一。由于所有有限窗的矩母函数确定概率，沿实线积分对数导数可知有一份 $t$ 和一点 $i$ 使 $\mu^t(s_i)\ne\pi^t(s_i)$。固定 $F$ 包住其支撑和 $i$。由 $\pi_h\to\pi$，这个差在换成 $\pi_h^t$ 后仍一致离零。

分别从两份重权律抽出 $D$ 外自旋。给定后内图相同，在 $j$ 点的场差模长至多
$h+2\beta\#\{k\notin D:k\sim j\}$。
对内图用[两实场逐路比较 (5)](walk.md#每个到访点的削弱参数)，对每条路和同一份 $q$ 在外部期望下用 Cauchy。每一份条件配分比平均后恰为整格局部重权比，因为进入条件场的跨界边也在内端乘 $p_j$。这一步无需给定外面的任何符号或配对。对每一份，去掉测试 $t$ 所损失的因子至多 $\exp(2\sum_x|t_x|)$，因为比值分子中额外测试为 $\sum_x p_x t_x\cdot s_x$。吸收入正常数得 (2)。

固定 $h>0$。若 (3) 中间的和有限，沿立方穷竭第二项自动趋零，使用非负性和边界度数有界即可。若该和无穷，首个不等式直接成立。对第二个不等式用 Cauchy 以及
$\mathcal K_{\pi_h}(i,j)\le K_h(j-i)$。
后者只需在偶周期图上取一个共同空轴，那里标记核就是真实横向二点。有限批固定格路的贡献随周期传到极限，之后再放开格路集合，用非负性即可。不需要在没有空轴的 $\mu$ 下证明任何符号的无穷路径消失。

## 全体态的一个充分条件

取 $N\ge3$，令 $T(h)=(\chi(h)\xi(h)^2)^{1/3}$。若对每个 Gibbs 态 $\mu$ 和每个 $i$ 都有

$$
      \liminf_{h\downarrow0}\rho(h)
        \sum_{j}
        \frac{e^{-c|j-i|_\infty/T(h)}}{(1+|j-i|_\infty)^2}
                                \mathcal K_\mu(i,j)=0 ,
                                                                    \tag{4}
$$

则 $\pi$ 是唯一 Gibbs 态。$c>0$ 取[切面尾界 (4)](../center/scale.md#从二阶矩选一张切面)的常数。也可只对纯态检验，而趋零的子列允许依赖态和点。这由 (3) 的 Cauchy 直接得到，没有保留有限盒外层项。

例如在一列 $Q(h)=O(1)$ 上有 $\rho(h)\lesssim h^{2/5}$ 和 $T(h)\lesssim h^{-8/15}$，见[幂次式 (6)](../center/scale.md#两个幂次)。若一份 $\mu$ 满足每点 $i$ 都有

$$
              \sum_{j\in i+Q_R}\mathcal K_\mu(i,j)=o(R^{11/4}),
                                                                    \tag{5}
$$

则 $\mu=\pi$。在 (4) 中分二进壳，半径至少 $R_0$ 的和至多
$\epsilon_{R_0} C(1+T(h)^{3/4})$，$\epsilon_{R_0}\to0$，余下有限部分先乘 $\rho(h)$ 送零。这里 (5) 只数**终点**，路可以先去任意远处。没有把 (5) 中的 $\mathcal K_\mu$ 换成真实二点。

## 为什么不能直接用单点上界

在一般有限图上，即使所有边强和各点场强一致有界，$\mathcal K_\mu(i,i)$ 的有限图对应量 $K^\circ_H(i,i)$ 也能随度数指数增长。以下例子不要求最近邻几何。

取中心 $o$ 的星图，每个基方向 $e_a$ 有 $k$ 对叶子，场分别为 $\pm t e_a$，所有边强为 $t>0$，根无场。置

$$
       F(s)=\int \exp(\sqrt{s}\,x_1)\,d\sigma_{N-1}(x),\qquad
       D(v)=\prod_{a=1}^N F(2t^2(1+v_a))F(2t^2(1-v_a)).
$$

则有限图配分是 $D^k$ 在单位球面上的平均，而

$$
              N K^\circ_H(o,o)
             =\frac{\operatorname{avg}_{|v|\le 1} D(v)^k}
                    {\operatorname{avg}_{|v|=1} D(v)^k}.            \tag{6}
$$

分子为球体积平均。这是[圆盘上的根闭迹公式](../../embedding/association/disc.md#一个确定的圆盘延拓)的任意维星图版本。直接验证时先把根看成形式单位向量，叶子积分只用到根的模平方一及其对各场方向的投影 $v_a$。根上的每个自内积都可在配对中先消去。确实带 $2d$ 枚腿时加一对自接腿，每个旧配对扩充出权 $N+2d$，恰抵消新分母。在计算标记核时可把两枚标记当作与所有场正交的同一形式坐标，只准它们在所有收缩后相接，闭圈仍给 $N$。消去自内积后，若另有 $2l$ 枚普通场腿，标记必须彼此配对，普通矩多出因子 $1/(N+2l)$。乘上 $N$ 恰是将 $2l$ 次齐次多项式的球面平均换成球体积平均，得到 (6)。

取足够小且固定的 $t$。由二阶、四阶球面矩，
$(\log F)''(0)=-1/(2N^2(N+2))<0$，故 $\log F$ 在 $[0,4t^2]$ 严格凹。于是 $D$ 的唯一最大值在 $v=0$，其在单位球面上的最大值严格较小。分子保留一个固定小球即可得 (6) 至少按 $e^{c k}$ 增长。这个例子说明共同空轴消失后，真实二点的有界性本身不能代替标记核的控制。三维格 Gibbs 态的 (4) 仍待证明。
