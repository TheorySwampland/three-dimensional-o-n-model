# 有限符号表上的三次与四次交错差

**有限维定理，研究推导待复核。** 本页把[三扇区试验](cycle.md)用的微分和[最低奇异值的导数](slope.md)改到二值报告。空间、矩阵和内积都只需各个符号串的概率，无需选择连续坐标上的延拓。

## 矩阵

在 $n\ge4$ 位符号 $b\in\{-1,1\}^n$ 上取正概率 $p$。固定坐标顺序。$j$ 次表 $u=(u_I)_{|I|=j}$ 的 $u_I$ 只读 $I$ 外的符号。取
$$
 \begin{aligned}
     \|u\|_{j,p}^2&=\sum_{|I|=j}E_p |u_I(b)|^2,\\
     \partial_i f&=(f|_{b_i=1}-f|_{b_i=-1})/2,\\
     (du)_{i_0\cdots i_j}
          &=\sum_{h=0}^j(-1)^h\partial_{i_h}u_{i_0\cdots\widehat i_h\cdots i_j},
                         \qquad i_0<\cdots<i_j .
 \end{aligned}                                                        \tag{1}
$$
$\widehat i_h$ 表示略去该坐标。每个次数的权是原律的相应边缘。差分交换，故 $d^2=0$。把求和只取在一组方向 $A$ 中的算子记作 $d_A$，它们两两反交换。

在每个正次数 $\ker d=\operatorname{im}d$。确实以 $e_I$ 表有序外积基，按 $S=I\cup J$ 分组展开成 $e_I\prod_{i\in J}b_i$，其中 $I\cap J=\varnothing$。固定 $S$ 时 $d$ 恰是向量 $\sum_{i\in S}e_i$ 的左外乘。$S$ 非空时，用同一向量内乘再除以 $|S|$ 即得收缩同伦。此代数结论与权无关。定义
$$
   \Lambda_4(p)=\min_{u\notin\ker d,\ \deg u=3}
      \frac{\|du\|_{4,p}^2}{\operatorname{dist}_{3,p}(u,\operatorname{im}d)^2}.
                                                                    \tag{2}
$$
它为正，按 $p$ 连续，在均匀律恰为四。最后一点由上面正交分组后每个 $S$ 上的非零奇异值平方为 $|S|$，且有非零四次项要求 $|S|\ge4$。一般权的连续性由范数及距离的相对比较给出。

## 平移试验

设给定连续磁场 $\Phi$ 后各位独立，均值是 $m_i=m_i(\Phi)\in[-1,1]$。假设 $m_i$ 是固定球内光滑磁窗的光滑有界函数，所用导数均有全部固定矩，$p$ 是实际符号律。把 $u$ 变成实变量 $x$ 上的形式
$$
   {\cal I}(u)=\sum_I E_x[u_I(b)]\,dx_I ,
         \qquad
   E_x[u_I]=\sum_b u_I(b)\prod_i \frac{1+x_i b_i}{2} .
$$
系数逐坐标仿射，且对 $I$ 中的坐标为常数。于是
$$
                 d{\cal I}(u)={\cal I}(du).                         \tag{3}
$$
各组 $d_A$ 也有同一关系。

在[平移三阶系数](../separated/sensor-cycle.md#平移与三次交错)的前提下，把磁窗共同平移 $v$ 得到 $m(v)$。对三次表定义
$$
      {\cal B}_p(u)=\tau\big[(m^*{\cal I}(u))_0(e_1,e_2,e_3)\big].
$$
这里 $e_1,e_2,e_3$ 是物理空间的标准基。由 (3) 它消去全部 $d\eta$，因为一枚二形式拉回后的外微分只含公共平移导数。若磁窗支撑半径至多 $R\ge1$，$V=\max_i\|\nabla_v m_i(0)\|_{12}$，则
$$
 \boxed{\quad \|\mathcal B_p(u)\|
   \le C R^3(1+\log R)^d n^{3/2} V^3
            \operatorname{dist}_{3,p}(u,\operatorname{im}d) .\quad}  \tag{4}
$$
由[弱矩界 (2)](band.md#两端都用弱矩)，每个外积坐标先用 $4/3$ 阶真场范数。速度乘积付四阶，$E_{m(0)}u_I$ 的二阶由条件 Jensen 控制在 $(E_p |u_I|^2)^{1/2}$。最后 Cauchy 求和，再扣准确项即得。

## 只看加噪声时的最小奇异值

给每一位另加独立翻号噪声，所乘随机号的均值为 $e^{-s}$，所得律记 $p_s$，$s\ge0$。令
$$
     \mathcal E_{j,s}(u)=
          \sum_{|I|=j}\sum_{i\notin I}E_{p_s}|\partial_i u_I|^2 .
$$
取在 $p_s$ 下的任一对最低单位奇向量，$u_s$ 在三次表中垂直于 $\ker d$，
$v_s=du_s/\sqrt{\Lambda_4(p_s)}$。则 $\log\Lambda_4(p_s)$ 局部 Lipschitz，且几乎处处
$$
       \boxed{\quad \tfrac12(\log\Lambda_4(p_s))'
          =1+\mathcal E_{4,s}(v_s)-\mathcal E_{3,s}(u_s).\quad}       \tag{5}
$$

以 $P_t$ 记独立加噪的平均，在每个系数上作用，生成元
$L f=-\sum_i b_i\partial_i f$。将 $j$ 次表从 $s$ 搬到 $s+h$ 用 $e^{jh} P_{-h}$，这里只是有限矩阵指数，两个方向均可。它在上述 $S$ 分组中的乘子为 $e^{h|S|}$，故保留 $d$。任一固定 $u$ 的平方范数在 $h=0$ 的导数为
$$
       2j\|u\|_{j,p_s}^2+2\mathcal E_{j,s}(u),
$$
因为 $L(f^2)-2fLf=2\sum_i|\partial_i f|^2$。所有权都严格正且光滑，因此对数谱隙局部 Lipschitz，且原来垂直于 $\ker d$ 的单位向量搬运后在新内积下只多出 $O(|h|)$ 的核内投影。取 (2) 中的极小元搬运，平方距离的导数与平方范数相同。对商的对数用 $h$ 的两个符号，正如[短时输运](slope.md#短时输运)即得 (5)。

特别地，$s_*=\log(4n)$ 时 $p_{s_*}$ 相对均匀律有固定正常数上下界。确实固定最初的任一符号串，此比值介于 $(1-1/(4n))^n$ 和 $(1+1/(4n))^n$ 之间，混合后仍然如此。故 $\Lambda_4(p_{s_*})\ge1$。
任意 $b>0$ 均有
$$
    \left(\log\frac{n^{-b}}{\Lambda_4(p)}\right)_+
       =2\int_{\{0\le s\le s_*:\ \Lambda_4(p_s)< n^{-b}\}}
           \left[1+\mathcal E_{4,s}(v_s)-\mathcal E_{3,s}(u_s)\right]ds .
                                                                    \tag{6}
$$
因此只需在小谱隙时段估计两个普通逐位差分平方和之差。这里不要求相邻时间选择相同的奇向量基。
