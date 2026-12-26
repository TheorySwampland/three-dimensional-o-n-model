# 定向作用下的正荷插入与局部磁化乘积

研究推导，待复核。三维最近邻单位球面，固定有限 $N\ge2$。在普通偶周期立方体上，沿第一格向给 $X,Y$ 平面的实偏移 $\mu$，其余格向无偏移。写 $z=X+\mathrm iY$，外场取
$$
              \sum_x(p_x z_x+q_x\bar z_x),\qquad p_x,q_x>0 .
$$
记 $m_x^+=\langle z_x\rangle,\ m_x^-=\langle\bar z_x\rangle$。这是复作用的归一读数，两个数为正。设 $K\ge1$，全部 $p_x,q_x$ 在 $[h/(2K),Kh/2]$ 内。以 $\mathrm{Av}$ 表示每点平均，$m=m_*(\beta)$。

## 结论

对任意由 $d$ 枚 $z,\bar z$ 组成的单项式 $W$，不要求总荷为零，任意实 $\mu$ 下有
$$
             0<\langle W\rangle\le K^d .                            \tag{1}
$$
固定 $K$，令边长趋于无穷，$h\downarrow0,\ \mu\to0$，且
$$
      \sup_{x\sim y}
          (|\log(p_x/p_y)|+|\log(q_x/q_y)|)\longrightarrow0 .
$$
则任意联合极限下
$$
           \boxed{\qquad
             \mathrm{Av}\,(m_x^+m_x^--m^2)_+
                                  \longrightarrow0 .
             \qquad}                                                \tag{2}
$$
证明同时用到齐次偏移时的正自伴转移、同面两类荷的插入稳定性及实际最近邻的有限路径。没有把复作用的全自旋律当作正概率。

## 单荷的对数收缩

把配分 $Z(p,q)$ 对若干正负荷源微分得 $Z_1$，允许零次。任取下一枚正荷，置 $a=(\partial_{p_i}Z_1)/Z_1$。这些配分在正源上严格正，由角展开即可。按[多次插入后的稳定逼近](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)，$a$ 关于每个 $p_j$ 非增，关于每个 $q_j$ 非减。确实先对逼近多项式作同样的微分，各单项式两种总次数之差仍为定值。故[两荷源反演](../pressure/phase.md#两类荷源)仍给齐次稳定多项式，应用对数的混合二阶导非正即可。作 $p\mapsto e^t p,\ q\mapsto e^{-t}q$ 时 $a$ 乘 $e^{-t}$。于是
$$
           \sum_j (|\partial_{\log p_j}\log a|
                       +|\partial_{\log q_j}\log a|)=1.             \tag{3}
$$
下一枚为负荷时亦然。把各枚插入逐个相乘，说明在两张正表之间 $\log\langle W\rangle$ 的变化至多是 $d$ 乘源表对数的最大变化。

在齐次 $p=q=h/2$ 下，时间转移 $T$ 正自伴，见[正转移和两端场](ramp.md#定宽截面的两个方向)。若第 $t$ 层插入的乘子为 $W_t$，则其算子范数至多一。时间周期 $M$ 上，按 Schatten 范数的 Hölder 不等式
$$
             \left|\operatorname{Tr}\prod_{t=1}^M W_t T\right|
                         \le \|T\|_M^M=\operatorname{Tr}T^M .
$$
从这里用 (3) 即得 (1)。同样比较平移前后的两张源表，得 $m_x^\pm$ 在每个固定距离上的振幅都趋零。

## 正概率下的路径密度

将每条正边分别按 $J_{xy} z_x\bar z_y$、$J_{yx}\bar z_x z_y$ 和每个平面外分量的 $\beta U_x U_y$ 展开幂级数。$J_{xy}=\beta e^{a_{xy}}/2$，$a_{xy}$ 为带符号的边偏移。两种场源也分开展开。积分后各点两类荷的次数相等，平面外各轴次数为偶。每项非负，除以配分得到计数表的正概率，期望记为 $\mathbb E$。若某点两类荷次数都是 $k$，平面外次数是 $2b_j$，单点积分为
$$
       W(k,b)=\frac{k!\prod_j(1/2)_{b_j}}{(N/2)_{k+\sum_j b_j}} .
$$
任一局部计数有一致的任意固定阶矩，这里只要求 $|\mu|,h$ 有上界。事实上有向边计数的 $d$ 阶下降阶乘矩等于 $J_{xy}^d\langle z_x^d\bar z_y^d\rangle$，场腿同理，用 (1)。平面外边计数的相应式至多 $\beta^d$，因为平面外记录的边缘为正且每个坐标模至多一。

给定一条从 $i$ 到 $j$ 的最近邻简单路径 $\pi$，定义
$$
      D_{ij}=\prod_{(x,y)\in\pi}\frac{n_{xy}}{J_{xy}}
             \prod_{x\in\pi^\circ}
                 \frac{N/2+k_x-1+\sum_a b_{xa}}{k_x} ,             \tag{4}
$$
其中 $n_{xy}$ 是有向边计数，$\pi^\circ$ 是内部点。任一所需边计数为零就取零。则
$$
                         \langle z_i\bar z_j\rangle=\mathbb E D_{ij}.
$$
在插入后的计数表上沿 $\pi$ 加一列箭头，得到原配分的一份表，逆操作是从每条路径边减一。端点的单点积分不变，内部点由 $W(k_x-1,b_x)/W(k_x,b_x)$ 给第二个乘积。边计数的阶乘及耦合给第一个乘积。$i=j$ 时直接取原表上的单点比值 $W(k_i+1,b_i)/W(k_i,b_i)$。这些公式对互不相交的若干路径可同时相乘。固定路径长度时，(4) 的二阶矩一致有界，由局部计数矩和 Hölder 即得。

## 互不相交的块

固定边长 $l$，除去余边后铺砌不相交的立方块 $B$。记 $\bar z_B$ 为块内平均，把所有 $i,j\in B$ 的 (4) 用块内预定路径平均，得 $D_B\ge0$。于是对任意一组块 $\mathcal S$，
$$
       \left\langle\prod_{B\in\mathcal S}|\bar z_B|^2\right\rangle
                       =\mathbb E\prod_{B\in\mathcal S}D_B .
$$
给指数增加 $t l^3\sum_{B\in\mathcal S}|\bar z_B|^2$，$t>0$，所得配分记为 $Z_t$。展开各个新因子，所有高次项的积分仍非负，故
$$
 \begin{aligned}
     \log(Z_t/Z)&\ge\log\mathbb E\prod_{B\in\mathcal S}(1+t l^3 D_B)\\
                &\ge t l^3\sum_{B\in\mathcal S}
                    \langle|\bar z_B|^2\rangle-C_l t^2 V .           \tag{5}
 \end{aligned}
$$
用了 Jensen、$\log(1+x)\ge x-x^2/2$ 及二阶矩。另一方面，对 $Z_t$ 取模，场项和偏移改动的实部至多为 $O(h+\mu^2)$ 每点。$Z$ 不小于无场无偏移配分 $Z_0$，因为角展开先保留无场项，再把偏移反号的成对流合并。因此
$$
          \log(Z_t/Z)\le
                   \log\mathbb E_0 e^{t l^3\sum_{\mathcal S}|\bar z_B|^2}
                                  +O(h+\mu^2)V .                   \tag{6}
$$

把 (6) 的实对数矩母函数用凸性上估为 $t$ 乘在 $t$ 处的导数。先送题设中的联合极限，再送 $t\downarrow0$。均匀点作根，一并记录分块相位和 $\mathcal S$ 的指示表。对右边的实倾斜，任一聚点给定这些记录后满足零场 Gibbs 更新，因为 $l$ 固定。自旋边缘平移不变，按[平移不变态分解及纯性](../../../ising-to-o-n/work/continuity/pressure-stiffness.md#取极限的环境)再给定遍历分量后，局部读数就取于该零场平移遍历态。记
$$
             B_l^*=\sup_\nu \nu(|\bar s_{[0,l)^3}|^2)
$$
上确界取零场平移遍历 Gibbs 态。故由 (5)–(6)，任意允许随参数改变的确定性 $\mathcal S$ 都有
$$
     \limsup \frac{l^3}V\sum_{B\in\mathcal S}
                       \big[\langle|\bar z_B|^2\rangle-B_l^*\big]\le0 .
$$
两类荷源的异号超模给 $\langle|\bar z_B|^2\rangle\ge\bar m_B^+\bar m_B^-$。按 (3) 及慢变条件，固定 $l$ 时后者与块内每点 $m_x^+m_x^-$ 一致相差 $o(1)$。取 $\mathcal S$ 为平均乘积超过 $B_l^*$ 的所有块，得 (2) 中以 $B_l^*$ 替代 $m^2$ 的结论。最后 $l\to\infty$，各遍历分量只差内部转动或仅有一份，故 $B_l^*\to m^2$ 由均方遍历定理得到。
