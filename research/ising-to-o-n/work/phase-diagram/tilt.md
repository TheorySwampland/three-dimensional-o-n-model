# Q1　三、四分量的逐键响应与删链代价

设有限图上的单位球面铁磁模型有耦合 $J_{ij}\ge0$ 和同轴场 $h_i X_i$，$h_i\ge0$ 可不均匀。设 $N=3,4$。令 $e$ 为场轴，$Y$ 为任一垂直分量，写
$$
 m_i=\langle X_i\rangle,\qquad K_{ai}=\langle Y_aY_i\rangle,\qquad
 b_{ij}=\langle X_iX_j-Y_iY_j\rangle,\qquad C_{ij}=s_i\cdot s_j .
$$
对任意观察点 $a$ 和一条待测键 $ij$，令
$$
 \begin{aligned}
 T&=\partial_{J_{ij}}m_a=\partial_{h_a}\langle C_{ij}\rangle,\quad
 Q=-\partial_{h_a}K_{ij},\quad H=\partial_{h_a}b_{ij},\\
 U&=\langle Y_aY_i X_j\rangle,\qquad
 V=\langle Y_aY_j X_i\rangle,\qquad S=U+V .
 \end{aligned}
$$
允许 $a=i,j$，也可直接取 $i=j$ 解释协方差。下文的界不含图大小、场或耦合的常数。

## 一　结论

$$
 \boxed{\quad
     0\le 2Q\le S,\qquad 2Q\le H\le 2Q+S,\qquad T=H-NQ .
 \quad}                                                            \tag{1}
$$
因此置 $c_N=(N-2)/2$，则
$$
 \boxed{\quad -c_N\min(H,S)\le T\le\min(H,S),\qquad
       S\le K_{ai}m_j+K_{aj}m_i .\quad}                            \tag{2}
$$
特别在齐次场的偶周期盒，若 $m_a=M>0$，则
$$
       -c_N(K_{ai}+K_{aj})\le \partial_{J_{ij}}\log m_a
                                  \le K_{ai}+K_{aj}.                \tag{3}
$$
这把[原逐键界](kernel.md)的小场指数从 $2/3$ 提到一。对[磁化减半区间](annulus.md)的宽度 $\delta$，可将该页式 (1) 的内截断条件改成 $\delta L^2\le c$。确实按[横向核求和](kernel.md#短温区间内可以删除的半径)，对固定 $L$，先充分小场再充分大体积，离根小于 $L$ 的键的两端横向核总和至多 $C L^2$。

## 二　倾斜场轴

固定任意秩二正交投影 $P$，令 $P^\perp=I-P$，$\zeta=e\cdot Pe\in(0,1)$。两块维数为二和 $N-2$。给定每点 $\rho_i=|Ps_i|^2$ 后，两个方向系统条件独立，各自是铁磁圆周或符号模型，耦合为原耦合乘两端的块半径。场强是 $h_i$ 乘本点块半径及场轴投影长度，场方向在各自块内固定。

由[两块半径的格条件](../continuity/permanent.md#对较高维度的推论)，$\rho$ 律正关联。这里用到的只是维数一和二的点积 Ginibre 不等式。各块内，场方向分量及块点积的条件均值非负并随本块各半径增加，二者的条件协方差也非负。可以把同向场接至块内一个公共额外球面点，旋转固定该点即可直接应用零场两键不等式。另一块的条件均值随 $\rho$ 反向变化。对条件协方差和条件均值协方差分别取符号得
$$
 \begin{aligned}
 \operatorname{Cov}\left((Pe)\cdot s_a,\ s_i\cdot P s_j\right)&\ge0,\\
 \operatorname{Cov}\left((P^\perp e)\cdot s_a,\ s_i\cdot P s_j\right)&\le0.
 \end{aligned}                                                     \tag{4}
$$
这里两块加起来始终是原来的各向同性模型，故改变 $\zeta$ 不改变原模型中的标量读数。

由固定 $e$ 的正交对称性，令 $D=H-S$，有
$$
 \operatorname{Cov}(s_a^r,s_i^p s_j^q)=
 D e_r e_p e_q-Q e_r\delta_{pq}
          +U\delta_{rp} e_q+V\delta_{rq} e_p .                     \tag{5}
$$
在 $e$ 为第一轴的基中，只可能三个纵指标，或两个相同的横指标和一个纵指标。三个纵指标时左侧为 $H-Q$，这也验证了 $D$ 的值。

将 (5) 代入 (4)，第一行除以 $\zeta$，第二行除以 $1-\zeta$。得到
$$
                 0\le \zeta D-2Q+S,\qquad
                 \zeta D-2Q\le0.
$$
任意 $0<\zeta<1$ 可实现。趋零得 $0\le2Q\le S$，趋一得 $2Q\le H\le2Q+S$。由 $T=H-NQ$ 即得 (1) 和 (2) 的第一项。

最后改取一个含 $Y$ 且正交于 $e$ 的二维块。给定两块半径，$Y_aY_i$ 的条件均值是本块点积条件均值的一半，随本块半径增加。$X_j$ 的条件均值反向变化，条件独立给 $U\le K_{ai}m_j$。各条件均值非负，故 $U\ge0$。同理 $0\le V\le K_{aj}m_i$，证毕。

## 三　标记链的逐键恒等式

用[平板变温](slab.md)中的两种配对图，普通图律记作 $\mathbb P$，在 $a$ 加一个 $X$ 标签后归一化的律记作 $\mathbb R_a$，要求 $m_a>0$。令 $k_{ij}$ 计该边副本，$L_{ij}$ 计其中在标签到场腿的那条链上的副本。则
$$
 \mathbb E_{\mathbb R_a}k_{ij}-\mathbb E_{\mathbb P}k_{ij}
          =\frac{J_{ij}T}{m_a},\qquad
 \mathbb E_{\mathbb R_a}L_{ij}=\frac{J_{ij}S}{m_a}.                  \tag{6}
$$
第一式为带标签配分比的对数导数。第二式在带标签图中选择该链的一个 $ij$ 副本并切开。若从根先到 $i$，将根与 $i$ 的新端点改标为 $Y$，$j$ 端点仍为 $X$。两个横标签必须相连，$j$ 则接到场腿，恰对应 $U$。反向为 $V$。访问数及其分母不变，所选副本的选择数消去阶乘之差，留下 $J_{ij}$。这一双射也包含重复经过同一点或同一键的情形。

特别地
$$
 \boxed{\quad
 0\le\mathbb E_{\mathbb P}k_{ij}
      -\mathbb E_{\mathbb R_a}(k_{ij}-L_{ij})
                  \le \tfrac N2\,\mathbb E_{\mathbb R_a}L_{ij} .
 \quad}                                                            \tag{7}
$$
删链只从计数中扣去链，配对权按原图计算。两式 (6) 在任意分量数成立，(7) 此处只对三、四分量证明。它允许删链造成的其余副本亏损超过整条标记链的贡献。若右侧系数能换成一，则 (6) 给逐键单调性。Q1 只需要控制[中层](middle.md)所用的总和与变温积分。
