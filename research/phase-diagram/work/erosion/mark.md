# 给每条闭迹至多一个时间标记

研究推导，待复核。用一族对角参数 $z_i\ge0$ 生成真实的 XY 剩余半径表 $s_i\in[0,1]$。放入的每个对象是一条允许自交和零步的有向闭路。各对象按占用的时间相互排斥，给定占用后的其余系统是圆自旋模型。在原来的普通闭迹上看，则每条闭迹只许放一枚时间标记。

这里把[单份闭迹的损耗](../../../ising-to-o-n/work/infrared/excursion.md#开迹和闭迹的计重)用于这个新测度。三维有如下两件事可同时达到。

* 剩余平方半径的平均亏损为 $O(z^{2p-2})$，其中 $p>1$ 用[磁化起点的严格幂](../xy/endpoint.md#结论)，所有 $z_i=z$。
* 剩余图上的二荷磁化率，以两端剩余平方半径加权后，对每个固定 $z>0$ 一致有界。

这里的对角参数与普通同向外场的参数不同。没有证明此记录将原模型一荷磁化率的发散保留到某个 $z>0$。

## 生成式和剩余半径

先在任意有限零场铁磁 XY 图 $V$ 上，令 $B_{ij}=J_{ij}/2$，无自环。给每个顶点总时间 $r_i>0$，用 $Z(r)$ 表示边强 $J_{ij}\sqrt{r_i r_j}$ 的配分，$G^r_{ij},K^r_{ij}$ 是一荷、二荷二点，角变量用 $u_i=e^{\mathrm i\theta_i}$。对 $r$ 作多元 Laplace 变换，参数 $t_i$ 充分大。记
$$
    M=\operatorname{diag}(t)-B,\qquad R=M^{-1},\qquad
    \mathcal L F_z=\det(M)^{-1}\exp\Big(\sum_i z_i R_{ii}\Big).
$$
采用[径向 Laplace 变换](../inequality/erase.md#主子式的变换)。在复平面角和模平方上作高斯积分便有
$$
 \begin{aligned}
   F_0(r)&=Z(r),\qquad
   \mathcal L[Z(r)\sqrt{r_a r_b}G^r_{ab}]=\det(M)^{-1}R_{ab},\\
   \mathcal L[Z(r)r_i\sqrt{r_a r_b}\langle u_i^2\bar u_a\bar u_b\rangle_r]
       &=2\det(M)^{-1}R_{ia}R_{ib}.
 \end{aligned}                                                       \tag{1}
$$
因此 $F_z(r)$ 有以下正展开。取 $n\ge0$ 条有序的闭游走，乘 $1/n!$。每条选定起点等于终点 $i$，乘 $z_i$。沿路每一步乘 $B_{vw}$，每次访问给一个非负停留时间，按 Lebesgue 测度积分，首尾两次各算一访，零步只算一访。各点所有路的总停留小于 $r_i$，剩余时间为 $s_i$，再乘 $Z(s)$。归一化为概率，相应平均写 $\mathbb E_z$。的确 $R_{ii}$ 就是一条这样的路各停留时间另乘 $e^{-t_v\tau}$ 时的和。式 (1) 与此构造中各次变换都可按矩阵 $B$ 和 $z$ 的幂级数反变换，$t_i^{-m}$ 对应 $r_i^{m-1}/(m-1)!$。有限 $r$ 区间上按总步长和路数求和绝对收敛。把所有停留积分只限制在时间总和小于 $\sum r_i$，就有总访次数的阶乘作分母，路数的选择也有阶乘。

写
$$
   A_{ab}=\sqrt{s_a s_b}G^s_{ab},\quad
   H_i(a,b)=s_i\sqrt{s_a s_b}
                          \langle u_i^2\bar u_a\bar u_b\rangle_s,\quad
   D_{ij}=s_i s_j K^s_{ij}.
$$
有
$$
 \boxed{\begin{aligned}
   \partial_{z_i}\log F_z&=\mathbb E_z s_i,\\
   r_i-\mathbb E_z s_i&=\tfrac12\sum_j z_j\mathbb E_z D_{ij},\\
   -\partial_{z_i}\mathbb E_z A_{ab}
      &=\tfrac12\mathbb E_z H_i(a,b)-\operatorname{Cov}_z(s_i,A_{ab}).
 \end{aligned}}                                                     \tag{2}
$$
第一式由 $R_{ii}$ 插入，第二式对变换参数 $t_i$ 求负导数，读出 $R_{ii}+\sum_j z_j R_{ij}^2$。第三式用 $\mathcal L(F_z\mathbb E_z A_{ab})=(\mathcal L F_z)R_{ab}$。对 $z_i$ 微分再用
$$
   R_{ii}R_{ab}
    =\big(R_{ii}R_{ab}+R_{ia}R_{ib}\big)-R_{ia}R_{ib},
$$
括号内是复高斯四点，第二项用 (1)。这些式子允许外腿重合。特别地，$D_{ij}=H_i(j,j)$。

取 $z_i=z b_i$，$b_i\ge0$ 固定。令 $Y_b(z)=\sum_{i,j} b_i b_j\mathbb E_z D_{ij}$。于是
$$
            \boxed{\qquad
              -zY_b'(z)=2\operatorname{Var}_z\Big(\sum_i b_i s_i\Big).
             \qquad}                                                  \tag{3}
$$
在 (2) 第二式乘 $b_i$ 相加，再对 $z$ 求导并用第三式即可。此处 $s$ 取的是同一标记律产生的一张表。该律变动产生的协方差不能删掉。

## 只读原来的未标闭迹

以下取 $r_i=1$。按原零场 XY 有向 Taylor 流在每点均匀配对入出箭头。在 $v$ 处给所有访问和一个余量独立于其它点地取参数全一的 Dirichlet 份额。设 $T_{\gamma v}$ 为有向闭迹 $\gamma$ 在 $v$ 的全部份额，$T_{v0}$ 为余量。于是
$$
          \boxed{\qquad
       \frac{F_z(\mathbf1)}{Z(\mathbf1)}
          =\mathbb E\prod_v I_0(2\sqrt{z_v T_{v0}})
                         \prod_\gamma\big(1+\sum_v z_v T_{\gamma v}\big).
         \qquad}                                                      \tag{4}
$$
为证此式，将原图配对分解成带根有向闭游走，每条正长度 $l$ 的路除以 $l$，全部路再除以路数的阶乘。每步的权为 $B_{vw}$。计数见[真实圈的变换式](../thermal/seed.md#有限图的全部主子式)，这里取 $N=2$。简要说明，固定原图的每向箭头数后，所有副本先编号。给每个闭轨道选根和排列再除去相应的数，每份原配对保留一次。固定步列以后，分配副本的方式抵消每向箭头的阶乘。各点配对分母再由份额单纯形密度抵消。故普通闭迹在 Laplace 变换中给
$\sum_{l\ge1}l^{-1}\operatorname{Tr}((\operatorname{diag}(1/t)B)^l)$ 的指数，余量给 $\prod_v t_v^{-1}$。

给每条正长度路的积分乘上 $1+\sum_v z_v T_{\gamma v}$。一次选择停留时间乘 $z_v$ 使一个 $1/t_v$ 变成 $z_v/t_v^2$，所选访问作根即可消去 $1/l$。转成指数后总共增加 $\sum_i z_i(R_{ii}-1/t_i)$。余量乘的 Bessel 级数又使变换多出 $e^{\sum_i z_i/t_i}$。这就得到 (4)。显式标记后的剩余时间就是没有被选中的闭迹时间及未占的余量；在余量因子取 $k$ 次项时，把原余量在 $k$ 个零步停留和一个新余量间作均匀单纯形分拆即可。

## 原来的根闭迹和二荷

有
$$
       \mathbb E\sum_\gamma T_{\gamma i}\mathbf1_{\{\gamma\text{ 访问 }j\}}
               +\mathbf1_{i=j}\mathbb E T_{i0}=K^{\mathbf1}_{ij}.     \tag{5}
$$
在 $i$ 加入一正一负两枚外腿，插入为一。给定原来各方向箭头数，设在 $i$ 有 $m$ 个入箭。加入外腿后的均匀配对可先在原图均匀配对，再在 $m$ 个原配对段和一个空位中均匀选一个位置插入。空位只产生零步路，原配对段则把所在闭迹切成一条以 $i$ 为两端的开迹。这恰给左边的平均份额。开迹访问 $j$ 的概率等于右边，在 $j$ 最后配对，先反转从一枚外腿至 $j$ 的一段即可，见[单迹访问 (2)](../../../ising-to-o-n/work/infrared/excursion.md#开迹和闭迹的计重)。

## 对角参数均匀时的亏损

取 $z_i=z\in(0,1]$。对 $T_\gamma=\sum_i T_{\gamma i}$，任意 $L\ge1$，有
$$
   \mathbb E\sum_\gamma T_{\gamma i}\min(1,zT_\gamma)
              \le (z+1/L)\sum_{j\in i+Q_L}K^{\mathbf1}_{ij}.         \tag{6}
$$
这里取格子子图。若闭迹不离该盒，则 $T_\gamma$ 至多是盒内被访问的不同点数。否则只要访问 $i$，它就在盒内访问至少 $L$ 个不同点。用 (5) 即证。

记 $f(u)=u-\log(1+u)$，$b(u)=u-\log I_0(2\sqrt u)$，
$$
          W=\sum_\gamma f(zT_\gamma)+\sum_i b(zT_{i0}),
         \qquad
          D(z)=z|V|-\log(F_z(\mathbf1)/Z(\mathbf1)).
$$
由 (4)，$D(z)=-\log\mathbb E e^{-W}\in[0,\mathbb E W]$。有 $0\le u f'(u)\le2f(u)$，$f(u)\le u\min(u,1)$；在 $0\le u\le1$ 有 $0\le u b'(u)\le C b(u)$、$0\le b(u)\le C u^2$。后几式由 Bessel 级数给出，$b(u)=u^2/4+O(u^3)$，且 $I_0(2\sqrt u)$ 的级数系数除以 $e^u$ 的对应系数为 $1/k!$，故比值不增，正 $u$ 时严格小于一。因 $W$ 与 $e^{-W}$ 协方差非正，
$$
    0\le z D'(z)
           =\frac{\mathbb E[(z\partial_z W)e^{-W}]}{\mathbb E e^{-W}}
           \le C \mathbb E W.
$$
取 $L=\lceil1/z\rceil$，代入 (2)、(6)，得到有限盒一致界
$$
     \boxed{\quad
       \frac{z}{2|V|}\sum_{i,j}\mathbb E_z D_{ij}
        =\frac1{|V|}\sum_i(1-\mathbb E_z s_i)
        \le C z\sup_i\sum_{j\in i+Q_L}K^{\mathbf1}_{ij} .
     \quad}                                                          \tag{7}
$$
因此在三维最近邻自由立方盒、$0<\beta\le\beta_c$，用 $K\le G^2$、[严格幂次](../xy/endpoint.md#结论)的 $1<p<3/2$，
$$
       \frac1{|V|}\sum_i(1-\mathbb E_z s_i)\le C z^{2p-2},
       \qquad
       \frac1{|V|}\sum_{i,j}\mathbb E_z D_{ij}\le C z^{2p-3}.          \tag{8}
$$
固定 $z>0$ 时，每个 $i$ 也有 $\sum_j\mathbb E_zD_{ij}\le2/z$，由 (2) 直接得到。

从 (3) 再可知每个 $z\in(0,1]$ 都有
$$
    \int_z^{2z}\operatorname{Var}_u\Big(\sum_i s_i\Big)\frac{du}{u}
             \le C |V| z^{2p-3}.
$$
原图中 $G$ 是一荷点积，(5)–(8) 则由二荷点积控制。对一荷二点直接使用 (2) 第三式时会出现 $\operatorname{Cov}_z(s_i,A_{ab})$。即使在给定半径后能估计 $H_i$，仍需处理这项随记录律变化产生的修正。
