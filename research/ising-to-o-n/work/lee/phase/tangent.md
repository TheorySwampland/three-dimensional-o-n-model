# 正场压强的全局切线与周期源

设有限铁磁 XY 图上第一分量的对数增压为 $P(h)$，横向核为 $K_h$，磁化为 $m_h=K_h h$。任意两个非负源向量 $h,k$ 满足
$$
 \boxed{\quad
 0\le P(h)-P(k)-m_k^{\mathsf T}(h-k)
 \le \tfrac12 (h-k)^{\mathsf T}K_k(h-k).
 \quad}                                                              \tag{1}
$$
不要求两个源逐项有序。右端测量的是原背景 $k$ 下的协方差。

**证明。** 令 $d=h-k$，$a=k+td$，$0<t\le1$。[不排序的两组实际场](../../ising-i/pick.md#不排序的两组实际场)式 (6) 给 $(K_a-K_k)d\le0$ 逐项成立。因此
$$
 \frac d{dt}P(k+td)=a^{\mathsf T}K_a d
 \le a^{\mathsf T}K_k d=m_k^{\mathsf T}d+t d^{\mathsf T}K_kd .
$$
积分得右式，左式由凸性。此证明使用 $a\ge0$，并没有假定 $K_a\preceq K_k$。

写 $D(k)=P(k)-k^{\mathsf T}m_k/2$。由 (1) 取 $h=0$ 有 $D(k)\ge0$，取 $k=h$ 得
$$
 P(h)=\inf_{k\ge0}\left[D(k)+\tfrac12 h^{\mathsf T}K_kh\right].          \tag{2}
$$
相应地，若 $h$ 仅在集合 $U$ 上取同一值 $v\ge0$，对任意测试背景 $k$，有
$$
 \sup_{v\ge0}\left[P(v\mathbf1_U)-\frac{|U|v^2}{2\lambda}\right]\le D(k)
 \quad\text{只要}\quad
 |U|^{-1}\mathbf1_U^{\mathsf T}K_k\mathbf1_U\le\lambda^{-1}.
$$
同一结论可在 $U$ 上任取非负场并扣除 $\|h\|_2^2/(2\lambda)$，条件改为 $K_k$ 限制在 $U$ 上的算子范数不超过 $\lambda^{-1}$。

## 以齐次正场控制等距层

在三维最近邻格上，用[等距层](comb.md)的记号。$H>0$ 为齐次背景，$p(H)$ 是每单位体积增压，$M(H)$ 是磁化，$D(H)=p(H)-H M(H)/2$。置
$$
 \mathcal C_l(H)=\sum_{x:\ l\mid x_1} K_H(x)
 =\frac1l\sum_{j=0}^{l-1}\widehat K_H(2\pi j/l,0,0)
 =\frac{\chi_T(H)}l+E_l(H).
$$
$K_H(x)=\langle Y_0Y_x\rangle_H$。则
$$
 p_l(v)\le lD(H)+\tfrac12 v^2 \mathcal C_l(H),\qquad
 \boxed{\quad 0\le p_l(v)-l p(v/l)\le \tfrac12 v^2 E_l(v/l) .\quad}        \tag{3}
$$
这里 $p_l$ 按每活跃层每面积归一化。用 (2) 在自由盒中取测试场 $H$ 并送盒趋大，$K_H$ 项的极限由[正场一致衰减](../screen.md#正场统一衰减)与内点夹逼给出。于是取 $H=v/l$ 即得 (3) 右式，$v=0$ 单列为零。左式按时间平移平均并用凸性。只用实际源层间距，不需超临界或亚临界的额外条件。

记 $Y_l=\sum_{|z|_\infty\le l,\ z_1=0} G(z)$ 为零场同面点积和，$X_s$ 为三维立方体点积和。由[齐次横向轴谱估计](../sheet.md#平面磁化)式 (5)，对每个 $H>0$ 均有
$$
 0\le E_l(H)\le C\sum_{s\le 2l,\ s\ {\rm dyadic}} X_s/s\le C Y_l.       \tag{4}
$$
确实 $1/(2s)\le |2\pi j/l|\le1/s$ 的非零频率按最短代表计至多 $C l/s$ 个，轴谱各至多 $C X_s$，固定大频率另用 $s=1$ 时的界。最后一个二进和用同页的压缩比较。此处只用齐次正场谱在非零频率的估计，不需要该页的状态方程假设。由正场横向核逐项随场下降，$\mathcal C_l(H)\le\mathcal C_1(H)$，而 $\mathcal C_1(H)=\chi_T(H)$，也可取两个上界中较小者。尤其 $Y_l=o(l)$ 时，(3) 的误差阶优于[裸 Laplace 代价](comb.md#等距层与均匀场)。

两个间距的压强差因此满足
$$
 -\tfrac12 v^2 E_{2l}(v/(2l))\le
 p_l(v)-p_{2l}(v)-l\,[p(v/l)-2p(v/(2l))]
 \le \tfrac12 v^2 E_l(v/l) .
$$
例如若 $v^2Y_{2l}=o(s_n)$，则可在 $s_n$ 的误差尺度下将交替源压强直接换成齐次体压强差。还没有从[弱场替代](../../ising-ii/weak.md)获得这一范围的保真近似。

## 块内增强只用一个齐次背景

沿用[有限方块增强](comb.md#有限方块增强)的记号。$P_l(b,\lambda)$ 是所有活跃层分割为边长 $b$ 的方块，每块以 $\lambda/(2b^2)$ 乘自旋和的模平方后的每层每面积增压。则
$$
 \boxed{\quad
 \lambda \mathcal C_l(H)<1\quad\Longrightarrow\quad
 P_l(b,\lambda)\le lD(H)+
 \frac1{b^2}\log\frac1{1-\lambda \mathcal C_l(H)}.
 \quad}                                                              \tag{5}
$$
将 (3) 的第一式代入同页逐块径向积分，$\exp(b^2 l D(H))$ 提出后，剩余积分恰为 $(1-\lambda\mathcal C_l(H))^{-1}$。取环面趋大时可先在积分中用 $p_{l,\mathrm{tor}}(v)\le v$ 支配，再对极限使用 (3)。由于 $D(H)$ 在体压强的二次部分严格抵消，(5) 比单独用正场磁化上界保留了更多信息。

设在[亚临界极大尺度](stack.md#周期层) $l=\lfloor n/2\rfloor$ 上，某种块内增强保留了 $P_l-P_{2l}\ge c s_n$。则对每个满足 $l D(H)\le c s_n/2$ 的齐次场均有
$$
 \lambda\left[\chi_T(H)/l+E_l(H)\right]
 \ge 1-\exp(-cb^2s_n/2).                                              \tag{6}
$$
这是直接以正场谱检验块内增强的必要条件。它与[单臂给出的必要条件](comb.md#用实际面和代替裸长度)不要求同样的输入，尚未由这两种条件排除极大长度。

## 对同一重分布比较横向核和纵向响应

仍任取有限图上的 $h,k\ge0$，$d=h-k$，令 $C_h(i,j)=\operatorname{Cov}_h(X_i,X_j)$。写
$$
 q=d^{\mathsf T}K_kd,\qquad
 q_0=q-d^{\mathsf T}(m_h-m_k),\qquad
 w_{ij}=h_i(h_j+k_j).
$$
那么 $0\le q_0\le q$，且
$$
 \boxed{\quad
 \sum_{ij} w_{ij}
 \max\left\{(\sqrt{K_h(i,j)}-\sqrt{K_k(i,j)})^2,
       \frac{(C_h(i,j)-C_k(i,j))^2}{(\sqrt{K_h(i,j)}+\sqrt{K_k(i,j)})^2}
      \right\}\le q_0 .
 \quad}                                                              \tag{7}
$$
两个横向核同时为零时，分式取零。此式无需 $d$ 的总和为零。

证明用[双场开迹恒等式](../../walsh/finite/route/gram.md#定理)的 $W_{ij}$。令 $\delta_{ij}=W_{ij}(h)-W_{ij}(k)$，则
$$
 q_0=h^{\mathsf T}(K_k-K_h)d
 =\tfrac12\sum_{ij}w_{ij}\|\delta_{ij}\|^2 .
$$
此处第一式只用 Ward，$q_0\le q$ 用凸性。固定 $i,j$，$\|W(h)\|=\sqrt{2K_h}$，故第一种平方不超过 $\|\delta\|^2/2$。由于 $K_{-h}=K_h$，且 $Q(-h,-k)=Q(h,k)$，同时反号时 $\delta$ 的范数不变。后一等式直接由该页轨道构造中两个分量一偶一奇得到。由 $2C_h=\langle W(h),W(-h)\rangle$ 相减分成两项，即得第二种平方同一上界。还可以把 (7) 中的最大值换成
$$
 \tfrac12\sum_{\sigma=\pm1}
     \left(\sqrt{K_h+\sigma C_h}-\sqrt{K_k+\sigma C_k}\right)^2 ,
$$
由 $\|W(h)\pm W(-h)\|=2\sqrt{K_h\pm C_h}$ 和平行四边形公式即得。

例如对具有周期边界的等距层，$h_i=v\mathbf1_{l\mid i_1}$，$k_i=H=v/l$，有
$$
 q/(\text{活跃点数})=v^2 E_{l,\mathrm{tor}}(H).
$$
由平移性，(7) 在原点的单行中也成立，右侧取该值。取环面极限时若不预设周期源核的唯一性，可以只使用有限环面公式。也可在自由盒中用行平均，先把 $j-i$ 截到有界集，再取自由盒极限。该极限里两个核都按固定点对收敛，因为各次谐波的余弦期望由 Ginibre 夹逼，$m$ 也收敛。在右端只有齐次场的核需要全行极限，用 (3) 的一致衰减即可。最后增大截断集，得到无限周期背景中
$$
 \sum_{x:\ l\mid x_1}
      (\sqrt{K_{v,l}(0,x)}-\sqrt{K_H(x)})^2\le E_l(H) .
$$
此处 $K_{v,l}$ 按自由盒的极限定义。因而若 $l Y_l/\chi_T(H)\to0$，在活跃层上的横向行和与 $\chi_T(H)/l$ 等价到比值趋于一，纵向行和之差是 $o(\chi_T(H)/l)$。后者用 (7) 和 Cauchy。任意有界位移测试下也有相同的绝对误差阶。未证明对未截断二阶矩相同的相对估计。

## 稀疏源

有限图上固定 $k\ge0$，取独立非负随机源 $h_i$，满足 $\mathbb E h_i=k_i$。则
$$
 0\le\mathbb E P(h)-P(k)
 \le\tfrac12\mathbb E q=\tfrac12\sum_i K_k(i,i)\operatorname{Var}(h_i),
 \qquad
 \mathbb E q_0\le\mathbb E q .
$$
例如 $k_i=H$，$h_i$ 以概率 $H/v$ 取 $v\ge H$、否则取零。因 $K_k(i,i)\le1/2$，每点 $\mathbb E q$ 至多为 $H(v-H)/2$。同样可以在每个独立不交的块内无放回选定相同比例，因为这时异点协方差非正，而 $K_k$ 逐项非负。只需指定比例与块内整数个数相容。

在齐次 $k$ 的热力学极限，若 $H\downarrow0$ 时 $H\ll v\ll M(H)$，则受场点比例趋零，每点期望增压误差为 $o(H M(H))$。同时 (7) 在随机源权下控制横纵核。具体地，对 $h_i h_j$ 权取横向核，(7) 给平方根加权二范数的误差平方在每点期望为 $o(H M(H))$，而参考的每点期望加权行和在独立抽样时为 $H M(H)+O(H v)$。所以用 Cauchy 再读横向和纵向核的差，按每点平均、随机源期望并在各项取绝对值后，误差仍为 $o(H M(H))$。这里所有数值可先在自由有限盒中算出，再按每点取上极限，不需随机场无限体积的唯一性。此估计只控制核与参考核之差，未控制给定一次抽样造成的参考量波动。
