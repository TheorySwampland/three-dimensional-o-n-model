# 纵场变化时净荷分位曲线的平方速度

**研究推导，待复核。** 采用[净荷分位数](quantile.md)的有限横截面铁磁 XY 柱、齐次纵场 $h>0$ 与实化学势 $v$。先固定截面，时间取无穷。令 $q_n$ 为第 $n$ 道时间割面的净荷，写
$$
  P_j=\Pr(q_0\ge j),\qquad
  D_j=\operatorname{Cov}(\mathbf1_{q_0\ge j},q_0),\qquad
  S=h\partial_h W(v,h).
$$
$W$ 为每个时间步的对数增压，未除以横截面点数。对所有 $j\in\mathbb Z$ 同时有
$$
 \boxed{\quad
      |h\partial_h P_j|\le 2D_j,\qquad
      \sum_{j\in\mathbb Z}\frac{D_j^2}{\partial_v P_j}\le\frac S2,
      \qquad
      \sum_{j\in\mathbb Z}\frac{|h\partial_h P_j|^2}{\partial_v P_j}
           \le 2S .
 \quad}                                                            \tag{1}
$$
特别地，纵场对所有阈值的影响由一道割面的荷涨落控制。第二个不等式使用全部时间的响应，常数与能隙无关。

## 多个割面的上尾正关联

取足够长的轴向自由有限柱，在[实根逼近](flow.md#绕数的有限图比较)中，每个割面净荷是它左侧的外场变量组总次数减常数，也可写成右侧的负总次数加常数。各组取同一方向约定。将所有场的正向源项写成 $a_i z_i$，负向源项写成 $b_i/z_i$，外变量分别为 $a_i$ 与 $1/b_i$，取值时 $a_i=b_i=h/2$。负向源清分母只影响平移常数。化学势已吸收进正系数。

这里用如下有限多项式事实。齐次实稳定多项式有非负系数，按任一正实点上的单项式权归一取样。两组不交变量的总次数 $L,H$ 满足
$$
     \operatorname{Cov}(f(L),g(H))\le0
       \qquad(f,g\text{ 递增}).
$$
事实上把组内变量等比改变，两组外变量固定，得稳定多项式 $\sum_k x^k A_k(y)$。$L$ 的支撑是整数区间，由 $y=1$ 的非正实根分解得到。对每对相邻非零项，$A_{k+1}(y)/A_k(y)$ 在上半平面的虚部非正。因为先对 $x$ 微分 $k$ 次，在 $x=0$ 读关于 $x$ 的对数导数再除以 $k+1$，而该导数是若干个 $x$ 平面下闭半平面根所给的倒数和。$A_k$ 本身只有非正实根。约掉公因子后，以上有理函数只能是
$$
                 c+\sum_l\frac{c_l}{y+r_l},
                 \qquad c,c_l,r_l\ge0 .
$$
极点简单和留数非负由小上半圆的虚部符号得到，无穷远至多一次项，实正轴非负排除了严格负的一次系数。故把 $L=k$ 换成 $L=k+1$ 时，$H$ 的条件律是原独立 Bernoulli 和及从该和删去一项的律的混合，因而随机不增。这证明所需事实。

给定两个割面，较早一个用左源，较晚一个用右源，两个变量组不交，得到
$$
        \operatorname{Cov}(\mathbf1_{q_0\ge j},
                            \mathbf1_{q_n\ge k})\ge0
                   \qquad(n,j,k\in\mathbb Z).                       \tag{2}
$$
同一割面时这也直接由单变量单调性成立。此外 $\mathbf1_{q_0\ge j}$ 与左侧每个源变量的次数协方差都非负，因可用整个右源组表示这枚指标。与右侧源次数的协方差都非正。对 $\log h$ 微分时，正向次数取系数一，负向次数取系数负一，固定平移不影响协方差。故导数的绝对值至多为全部协方差绝对值之和，左、右各给 $D_j$。这给出 (1) 首式。

在有限柱去掉逼近时，固定阶矩和相应场导数均可取极限，由有向指数展开在小复邻域内绝对一致收敛得到。再将两端送远，(2) 只用有界观测。对固定截面、正场和实偏移，首投影在小复邻域解析且其余谱严格分离，故单割面概率的一阶导数也收敛。一次净荷矩可在插入旁保留一段时间卷积以利用 Fourier 系数的阶乘尾。

## 非负矩阵的行和

用[时间键中点](../../large-charge/grid.md#结论)的归一传递 $P=B_{v,h}/\lambda_{v,h}$ 与单位首向量 $b$。在 $b^\perp$ 上置
$$
          G=\frac{1+P}{1-P},\qquad q=(Q-\langle Q\rangle)b,
          \qquad f_j=(\mathbf1_{Q\ge j}-P_j)b .
$$
这是有界严格正算子及中心化向量，$Q$ 在 Fourier 基中给出总荷。写 $H_{jk}=\langle f_j,Gf_k\rangle$。由几何级数，$H_{jk}$ 是 (2) 在全部时间的和，故逐项非负，且
$$
 D_j=\langle f_j,q\rangle,\qquad
       \sum_k H_{jk}=\langle f_j,Gq\rangle=\partial_v P_j>0.           \tag{3}
$$
第一处等号使用截断和 $\sum_{|k|\le L} f_k\to q$ 的范数收敛。第二处可直接微分 $B_{v,h} b=\lambda_{v,h} b$，利用 $\partial_v B=(QB+BQ)/2$，得 $2\partial_v b=Gq$。因 $H_{jk}\ge0$，任一有限支撑实表 $c_j$ 给
$$
       \left\|G^{1/2}\sum_j c_j f_j\right\|^2
                  \le \sum_j c_j^2\,\partial_v P_j .
$$
又由[净荷 Ward 谱矩](../../large-charge/grid.md#结论)，
$$
     \|G^{-1/2}q\|^2\le\langle q,(1-P)q\rangle\le S/2 .
$$
对 $\sum_j c_jD_j$ 用这两个范数作 Cauchy，取有限支撑上的 $c_j=D_j/\partial_v P_j$，再扩大支撑即得 (1)。整个论证没有把净荷本身当作 Markov 链。

## 落回无场扇区

现在取三维最近邻 XY 的临界自由态，横截面仍为原自由 $B_R$。沿[分位曲线](quantile.md)的无界曲率纪录 $T$，沿用该文的 $D(h),h_*,\mathcal I_R,a,b$。在 $P_j(v,h)=\tau$ 上读 $v_j(h,\tau)$，则
$$
 \boxed{\begin{aligned}
  \sum_{j\in\mathcal I_R}\int_\epsilon^{1-\epsilon}
           |R h\partial_h v_j(h,\tau)|^2\,d\tau
             &\le C D(h),\\
  \sum_{j\in\mathcal I_R}
      \sup_{\substack{0<s\le h\\2\epsilon\le\tau\le1-2\epsilon}}
                |R[v_j(s,\tau)-d_j]|^2
             &\le C_\epsilon D(h)
             \qquad(0<\epsilon<1/4,\ 0<h\le h_*).
 \end{aligned}}                                                       \tag{4}
$$
第一式用隐微分及换元 $d\tau=\partial_v P_j\,dv$。对每个 $j$ 把积分区间扩大至 $[a/R,b/R]$，由 (1) 得上界 $2R^2\int S\,dv\le C D(h)$。接着沿 $ds/s$ 积分，在 $j,\tau$ 的平方范数内用 Minkowski，由 $D(s)=sD(h)/h$，
$$
 \left(\sum_j\int_\epsilon^{1-\epsilon}
 \left[\int_0^h |R s\partial_s v_j(s,\tau)|\,\frac{ds}s\right]^2
                      d\tau\right)^{1/2}
            \le C\sqrt{D(h)} .
$$
每条曲线在零处趋于 $d_j$。因此这也控制 $0<s\le h$ 的最大偏移。对每个 $s$，$v_j(s,\tau)$ 随 $\tau$ 增大，故内区间上的任意正偏移可由右侧长度 $\epsilon$ 的一段控制，负偏移用左侧。先取 $s$ 上确界再积分即得第二式。

结合[平方隙和](quantile.md#不同整数的互异过渡点)，在自然纵场 $h=(R^3 X_R)^{-1/2}$ 有至少 $cT$ 个整数 $j\asymp T$，使
$$
 R m(v_j(h,1/2),h)
      +\sup_{0<s\le h}\sup_{1/4\le\tau\le3/4}
            R|v_j(s,\tau)-d_j|\le C T^{-1/4} .
$$
不要求全格距极限。若取全格距版本，指数 $1/4$ 可换成 $(1-\theta)/2$。结论把小隙位置绑定到每个无场斜率附近，仍容许许多相邻整数在这一宽度内聚集。
