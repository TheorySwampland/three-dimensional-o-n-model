# 中心异常要求稀疏区的平缓纯梯度偏移压低两荷读数

**研究推导，待复核。** 仍在[弱标记表](thin.md)的普通立方体上，$N\ge4$，$m_*(\beta)=0$。假设有[自由盒定心异常](../oneaxis/perforate.md#图与场)，固定相应根 $x$。选定任意 $0<\kappa<1/2$，置 $r=\lceil L^\kappa\rceil$。取 $S$ 为下文得到的标记集，$0<b_j\le b_0=1/4$，$z_i=Y_i+\mathrm i X_i$。在普通自由盒零场图上乘
$$
                       \prod_{j\in S}(1+b_jY_j)
$$
并归一，记根磁化为 $m$。本页只动普通边的平面部分。设 $\phi$ 为格点实函数，令 $A_{ij}=\phi_i-\phi_j$，把普通作用中的 $\beta(Y_iY_j+X_iX_j)$ 改为
$$
           \frac\beta2
             \big[e^{A_{ij}} z_i\bar z_j+
                            e^{-A_{ij}}\bar z_i z_j\big].
$$
写 $\langle\cdot\rangle_A$ 为由此得到的归一化积分。这里没有把复权当作概率。

## 同时压低正负荷

沿异常子列有固定 $d,\delta>0$，以及确定的标记表和公参数 $t\asymp\log L$，使
$$
              m\ge L^{-d},\qquad
       |S|\le C L^{3/2}\log^{3/2}L .
$$
存在 $D\subset S$，各 $j\in D$ 距其它所有标记及 $x$ 都超过 $3r$。对这些点取独立公平正负号 $\varepsilon_j$，令
$$
      \phi_i=-t\sum_{j\in D}\varepsilon_j
                         (1-|i-j|_\infty/r)_+ .
$$
这些函数的支撑互不相交，总体积 $o(L^3)$。每条边的偏移都至多 $C L^{-\kappa}\log L$，且 $\phi_x=0$。然而在此独立偏转下，
$$
 \boxed{\qquad
       0\le\mathbb E_\varepsilon
           [\langle z_x\rangle_A+\langle\bar z_x\rangle_A]
                              \le L^{-\delta} m .
       \qquad}                                                       \tag{1}
$$
因两读数都非负，故以趋于一的概率同时至多 $L^{-\delta/2}m$。在 $D$ 上 $b_j=b_0/\cosh t$，其余少量碰撞点保持 $b_0$。$D$ 的选取不看偏转正负号。

## 选一条短的对数割线

在[固定强度的近对角表](lift.md#结论)中取 $0<4a<\xi<c<\epsilon-a$ 且 $a<3/2-3\kappa$，仍写 $s=L^{-a}$。取固定 $0<\theta<a/4$。记 $M(h)$ 为在 $C=Q_{\lfloor L/8\rfloor}$ 有共同真实场 $hY$ 的根磁化。由[反向场段](thin.md#对反向场段的用法)的峰值及终点界，有
$$
         h_p\ge L^{-3+2a},\qquad
         M(h_p)\gtrsim 1/\log L,\qquad
         M(h_*)\le C_\alpha h_*^\alpha
$$
其中 $\alpha$ 可取接近 $7/135$。取充分小的 $d_1>0$，使 $d_1<\min(a/4,\theta,c_0)$，$c_0$ 是[弱表误差](thin.md#结论)的幂。以 $h'$ 为峰后第一次 $M(h')=L^{-d_1}$ 的场强。按 $|\partial_{\log h}\log M|\le1$，从 $h_p$ 到 $h'$ 的对数长度在 $[\tfrac12 d_1\log L,3\log L]$ 内。

将这段均分为 $K=\lceil3/\theta\rceil$ 份。有一份 $[h_1,h_2]$ 满足
$$
       M(h_2)\le L^{-d_1/(2K)} M(h_1),\qquad
         L^{d_1/(2K)}\le h_2/h_1\le L^\theta .
                                                                    \tag{2}
$$
现在用 $h_0=h_2$ 构造弱表，记其候选位置集为 $P$，场强 $u q_j$，$s/4\le q_j\le s$。再按[单点强度提升](lift.md#结论)由 $P$ 独立抽出 $S$。$u_1=h_1/h_2$，$u_2=1$。以 $m^S(u)$ 为 $S$ 上共同仿射系数 $u b_0$ 的真实根磁化。前两页的结论给
$$
        m^S(u_i)=(1+o(1))M(h_i),\quad i=1,2,\qquad
        \max_{j\in S}b_0 m_j^{-,*}\le C L^{-\xi} .                 \tag{3}
$$
这里上标 $-,*$ 指 $u=1$ 时撤去该点自己的标记。因为两端 $M(h_i)\ge L^{-d_1}\gg s^{1/4}$，误差条件都满足。给定符合弱表条件的 $P$，(3) 的失败概率可小于任意固定多项式负幂，使用该文停时高矩证明。$S$ 的大小估计另用独立抽样即可。

## 不必一开始就取严格间距

在选 $P$ 时还可要求它与根距离超过 $3r$，且任一半径 $3r$ 的格球中至多有常数 $K_0$ 个候选点。确实在[随机次序的步骤](thin.md#随机选择且少量保留弱场)，每块大小至少 $s/(2h_2)$，停前条件于任何确定块次序，指定 $l$ 个不同位置都被选到的概率至多 $(4h_2/s)^l$。同块两个指定点不可能同选，异块时依次用合法点至少占一半即可，轮到时若停止便不选。故根附近有点的概率为 $O(r^3h_2/s)=o(1)$，有任一球超出 $K_0$ 的概率至多 $C L^3(Cr^3 h_2/s)^{K_0}$，选 $K_0$ 足够大。于是可先固定同时满足这些条件的弱表。

令 $D$ 是 $S$ 中在半径 $3r$ 内没有另一枚标记的点，$B=S\setminus D$。记 $b=b_0 u_1$，$T^S_{xj}$ 为全部用 $b$ 的横核。对 $S$ 的独立抽样取期望，有
$$
       \mathbb E\sum_{j\in B}b T^S_{xj}
                       \le C s\,\mathbb E m^S(u_1).
                                                                    \tag{4}
$$
事实上每个候选点至多有 $K_0$ 个近邻。给定一处 $j$ 已入选，把近邻 $k$ 也入选的指示逐个加上。给定 $k$ 以外的选择，$k$ 入选概率 $O(s)$，改变一枚标记使 $T^S_{xj}$ 至多改变固定倍数。最后对 $j\in S$ 求和用[旋转式 (4)](lift.md#在首次到达时冻结)。同理 $\mathbb E|B|\le C s\mathbb E|S|$。由 (3) 的高概率和 $|m^S|\le1$，可固定同时满足 (3)、$|S|\asymp L^3h_2$、$|B|=o(|S|)$ 及
$$
                 \sum_{j\in B} b T^S_{xj}\le s^{1/2} m^S(u_1)
$$
的 $S$。

在 $D$ 上保留 $b$，只把 $B$ 上的系数升到 $b_0$，所得磁化就是题设的 $m$，横核为 $T$。用[仿射权的双端比较 (1)](../oneaxis/knob.md)及 Cauchy，
$$
       |m-m^S(u_1)|^2
           \le C \left(\sum_{j\in B} b_0 T^S_{xj}\right)
                 \left(\sum_{j\in B} b_0 T_{xj}\right)
           \le C L^\theta s^{1/2} m^S(u_1)m .
$$
所以 $m=(1+o(1))M(h_1)$，可取 $d=2d_1$。

## 吸收到边作用

取 $t=\operatorname{arcosh}(1/u_1)$，在 $D$ 各处独立取 $\pm t$，其余处取零。由 (3)，[各角度比较 (5)](orient.md#每处角度可不同)中的 $\rho_*\le C L^{2\theta-\xi}=o(1)$。在此比较中使用 $b_*=b_0$。故虚偏转后的根正荷、负荷的平均分别都是 $(1+o(1))m^S(1)$。用 (2) 及 $m=(1+o(1))M(h_1)$ 得 (1)，可取 $\delta=d_1/(4K)$。

最后把偏转从场转到普通边。在角展开的每一项中把 $z_i$ 乘 $e^{\phi_i}$、$\bar z_i$ 乘 $e^{-\phi_i}$，点上荷不相消时积分本来为零，荷相消时该项不变。各 $j\in D$ 的场偏移恰好消去，$B$ 上及根处的 $\phi$ 为零，边上得到题设作用。这里只用了纯梯度偏移，未增加任何闭路的总偏移。尚需排除这样一族相距很远的稀疏区域产生的共同衰减。
