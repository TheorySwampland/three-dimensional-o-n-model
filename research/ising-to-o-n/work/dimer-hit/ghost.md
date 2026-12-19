# 两个辅助自旋与任意阶跨组开放链

令 $2\le N<\infty$。在零场有限铁磁球面模型上取两组有标签的磁腿，分别有 $p,q\ge1$ 条，位置允许重合。沿用[四点刚性](rigidity.md)中的单分量协方差 $G$。每组的所有腿分别用同一非负权 $f,g$。记
$$
 S_f=\sum_i f_i s_i,\qquad
 \sigma_f^2=G_{ff},\qquad
 \rho=G_{fg}/(\sigma_f\sigma_g).
$$
类似定义 $S_g,\sigma_g$。非零权下两个标准差严格正，$0\le\rho\le1$。以下估计可通过原点附近越来越大的有限图逼近传给固定窗局部极限。

## 按跨组路径条数计数

用球面的[正链权](../os/vector/cluster.md#振幅单调差与正链权)展开
$$
 \mathbb E (u\cdot S_f)^p(v\cdot S_g)^q
       =\sum_k A_{pq,k}(u\cdot v)^k,\qquad |u|=|v|=1 .
$$
$A_{pq,k}\ge0$ 恰是具有 $k$ 条跨组开放链的总权，其余链各自在一组内配对。只有 $k\le\min(p,q)$ 且 $p-k,q-k$ 都是偶数才有贡献。这些系数作为关于夹角余弦的多项式系数，由原矩唯一确定。若 $p,q$ 奇偶不同，整个矩为零。

**定理。** 若 $p,q$ 都是奇数，置 $r=1$；若两者都为偶数，置 $r=2$。对任意 $t,s>0$，
$$
 \boxed{
 \sum_{k\ge r}A_{pq,k}\le
 C_N(1+\min(p,q))^{(N-1)/2}
 \frac{p!q!}{t^p s^q}\,(ts G_{fg})^r
 \exp\!\left(\frac{t^2\sigma_f^2+s^2\sigma_g^2+2tsG_{fg}}2\right).
 }                                                                    \tag{1}
$$
特别，
$$
 \sum_{k\ge r}A_{pq,k}
 \le C_{N,p,q}\,\sigma_f^p\sigma_g^q\,\rho^r .                         \tag{2}
$$
可取 $t=\sqrt p/\sigma_f,s=\sqrt q/\sigma_g$。若只需固定阶，取两个标准差的倒数即可。由于展开在固定位置的每个配对上非负，(1) 还控制各标签分别用不同单位方向、任意位置联合核绝对值受 $\prod f_{i_a}\prod g_{j_b}$ 支配的对应跨组部分，无需各腿的位置独立。特别对两组奇词，它直接控制全部协方差。对偶词，尚有零条跨组开放链时的权与两组单独矩的乘积之差。

## 两次自由子图切割

给图添加两个球面自旋 $U,V$，各自与原顶点 $i$ 以 $tf_i,sg_i$ 的强度相连，二者无直接边。记新图二点为 $\widetilde g_{UV}$，归一化前的配分比为
$$
 Z(t,s)=\mathbb E_{U,V}\mathbb E
       e^{t U\cdot S_f+s V\cdot S_g}.
$$
$\mathbb E_{U,V}$ 指独立均匀的两个方向。以 $V$ 为唯一外点，用[秩一割](pin.md#秩一割的自由子图比较)式 (3)。再在删去 $V$ 的图中以 $U$ 为唯一外点重复一次，得
$$
 \boxed{\quad
 \widetilde g_{UV}
 \le \sum_j \frac{s g_j}{N}\, g^{\setminus V}_{Uj}
 \le \frac{ts}{N}G_{fg}.
 \quad}                                                               \tag{3}
$$
这里 $g_j$ 是第二组的测试权。配分比用[半圆插值](../ising-ii/semicircle.md#逐点停止给出任意向量扰动)及 $|t f_i U+s g_i V|\le t f_i+s g_i$，
$$
 Z(t,s)\le\exp\!\left(\frac{t^2\sigma_f^2+s^2\sigma_g^2+2tsG_{fg}}2\right).
 \tag{4}
$$

## 第一与第二球谐

写 $c=U\cdot V$，令 $H_1(c)=c$、$H_2(c)=(Nc^2-1)/(N-1)$。在新图上，
$$
 \widetilde{\mathbb E}H_1=\widetilde g_{UV},\qquad
 0\le \widetilde{\mathbb E}H_2
 =N(N+2)\,\widetilde W_{UV|UV}
 \le \frac{N+2}N\,\widetilde g_{UV}^{\,2}.                              \tag{5}
$$
第二式的等号由
$\widetilde{\mathbb E}c^2=1/N+(N-1)(N+2)\widetilde W_{UV|UV}$
得到。最后一步正是[四点刚性](rigidity.md#有限图上的双重支配)中的 $d(U,V)\ge0$，这里用单点指示作为测试。

对独立均匀方向，记 $m_k=\mathbb E_{U,V} c^k$。奇数阶为零，偶数阶满足
$$
 m_k=\frac{(1/2)_{k/2}}{(N/2)_{k/2}}\asymp_N(1+k)^{-(N-1)/2}.
$$
所以
$$
 \mathbb E_{U,V}H_1(c)c^k=m_{k+1},\qquad
 \mathbb E_{U,V}H_2(c)c^k=\frac{k}{N+k}\,m_k .
$$
二者均非负。对 $k\ge r$ 且 $k-r$ 为偶数时，对应第 $r$ 式至少为 $c_N(1+k)^{-(N-1)/2}$。现在
$$
 Z(t,s)\,\widetilde{\mathbb E}H_r
 =\sum_{p',q'\ge0}\frac{t^{p'}s^{q'}}{p'!q'!}
    \sum_k A_{p'q',k}\,\mathbb E_{U,V}H_r(c)c^k.
$$
保留所需的 $p,q$ 项，再应用 (3) 至 (5) 即证 (1)。各固定图、固定窗的指数级数绝对收敛，重排无须控制任何热力学极限中的解析半径。

## 利用角凹性去掉阶数因子

若有[两端角核的对数凹性](cubic/angle.md)，可将 (1) 中的 $(1+\min(p,q))^{(N-1)/2}$ 换成一。事实上对固定 $t,s$，令
$$
 F(c)=\mathbb E e^{t U\cdot S_f+s V\cdot S_g}
      =Z(t,s)\sum_{k\ge0} b_k c^k,\qquad b_k\ge0,\qquad z=tsG_{fg}.
$$
不对 $U,V$ 积分。因 $m_2=1/N$，(3) 给 $b_1\le z$。由 (5) 及 $k/(N+k)\ge2/(N+2)$ 对偶数 $k\ge2$ 成立，
$1-b_0=\sum_{k\ge2,\ k\ {\rm even}}b_k m_k\le C_N z^2$。在 $z$ 足够小时 $b_0\ge1/2$，由对数凹性，
$$
 \sum_{k\ge2} b_k
 \le b_0\left(e^{b_1/b_0}-1-b_1/b_0\right)\le C_N z^2 .
$$
由 $b_1\le z$ 也有 $\sum_{k\ge1}b_k\le C_N z$。各阶系数同时得到控制。$z$ 不小时直接用 $F(1)$ 的 (4) 型上界即可。

## 不受第二球谐控制的项

以 $p=q=2$ 为例，$A_{22,2}=2 W_{fg|fg}$，而 $A_{22,0}=W_{ff|gg}$。前者已为 $O(G_{fg}^2)$，后者与 $G_{ff}G_{gg}$ 的差需要额外估计。一般偶词亦同。凭 (1) 可以对两组偶词以 $O(\rho^2)$ 乘相应标准差幂次的误差把两组的相对方向独立旋转平均，而要进一步把两个旋转不变观测替换成独立副本，仍须估计标量协方差。参见[固定点窗的联合密度比较](../continuity/window.md)。
