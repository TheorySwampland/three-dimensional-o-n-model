# 有向原箭头在增长内盒与整个外部之间的总变差

采用[有限内窗](current-window.md)的三维最近邻 XY 零场自由立方盒热力学极限。$I_s$ 为接触 $Q_s$ 的所有边，$E_L$ 为不完全在 $Q_L$ 内的所有边。两方向重数分别完整保留，写
$$
 B_\nu(s,L)=\|\nu_{I_s,E_L}-\nu_{I_s}\otimes\nu_{E_L}\|_{\rm TV}
$$
为所给有向流概率 $\nu$ 的内外依赖，$\mathcal R$ 为真空，$\mathcal Q_o$ 为原点普通单源。下述研究证明待复核。

## 结论

* 每个 $0<\beta<\beta_m$，$1\le s\le L/4$，都有
  $$
                B_{\mathcal R}(s,L)\le C_\beta s W_{\lfloor L/4\rfloor}(\beta)
                   = o_\beta\!\left(s L^{-3/8}\log^{-1/2}(2L)\right).
                                                                       \tag{1}
  $$
  这里 $W$ 是[正边界磁化](cap.md)，估计随 $s$ 一致。第一条不等式对每个固定正逆温度都成立。
* 假如 $\beta_\chi<\beta_m$，在候选开温区的同一温度满测集，对每个 $\epsilon>0$，有
  $$
       \boxed{\quad
       B_{\mathcal Q_o}(\lfloor L^{1/24}\rfloor,L)
                            \le C_{\beta,\epsilon} L^{-1/24+\epsilon}.
       \quad}                                                         \tag{2}
  $$
  还可把乘积中的内边缘改成 $Q_L$ 自由盒内的 $o-z$ 源流边缘，其中 $L^{4/9}\le |z|_\infty\le 3L^{4/9}$ 的一点可依赖 $\beta,L$。同一 $z$ 和同一精度允许保留 $Q_s$ 内点的全部局部配对等附加独立记录，只要它们的条件律完全由该组箭头确定。

估计的是联合律本身，因而允许在观察两个区域的全部箭头之后决定检测函数。这里不涉及给定两区域之间的所有箭头后的条件依赖。

## 只在一张割上作比较

令 $F$ 为离开 $Q_s$ 的那一层边，$m=|F|\le C s^2$。给定 $F$ 上的箭头，内区其余箭头与外部独立，内区条件律只用原来的阶乘边权和界面散度。这一点先在有限体积直接分组，再对固定 $s$ 过极限。内区源固定，界面是有限个离散变量。特别在原点单源和有限盒 $o-z$ 源之间，$z$ 在 $Q_s$ 外时内区所用条件核也相同。故只需读出 $F$ 与 $E=E_L$。

暂取任一更大的有限自由图。记 $D$ 为 $Q_L$ 内边，$A=D\setminus F$，$-$ 表示从全图只删去 $F$。不加下标表示全图。用 $Z$ 表示配分，$c$ 表示 整数 Fourier 矩，置
$$
                 \rho=\frac{Z_D Z_-}{Z_A Z},\qquad
                 W=W_{\lfloor L/4\rfloor}(\beta).
$$
由[削弱后的盒外增量 (5)](cap.md#任意削弱的盒外增量)，
$$
                     0\le1-\rho\le-\log\rho\le 2\beta m W^2 .        \tag{3}
$$
事实上使 $F$ 的强度从零同步升至 $\beta$，对数交比是两图中各条 $F$ 边点积均值差的积分。两图内部同时改动，各个被积项都在 (5) 范围内。小的 $L$ 可调整常数处理。

记 $r_1,n$ 为 $F,E$ 的两组有向重数，$\alpha,\omega$ 为相应箭头在余图产生的荷，即重数散度的负值。权为各自的 $w_1,w_n$，与[全部内外重数](current-window.md#两张图的全部内外重数)相同。对真空使用
$$
    |c_A(\alpha+\omega)-c_A(\alpha)c_A(\omega)|^2
       \le 2\operatorname{Cov}_A(C_\alpha,C_\omega)c_A(\alpha+\omega).
$$
这是[整数荷行列式](../rank.md#两对任意一荷)，允许其中一角是空表。以 $w_1 w_n$ 对左侧绝对值求和，Cauchy–Schwarz 后两个因子分别是 $Z(1-\rho)/Z_A$ 和 $Z/Z_A$。因此全图真空的两组边缘联合律与 $D,-$ 两图相应边缘乘积的 $\rho$ 倍相差至多 $\sqrt{2(1-\rho)}$ 于 $\ell^1$。将质量归一，再分别投影到两组箭头并用三角不等式，得到对全图两实际边缘乘积的同阶估计。传到任意有限组外边后取上确界，用 (3) 和[正边界磁化 (1)](cap.md#结论)即得 (1)。这个证明对真空也给出内区实际边缘到 $D$ 图自由边缘的同阶总变差。

## 把辅助起点放在割外

取 $x',z\in Q_{L/2}\setminus Q_s$，$y\notin Q_L$。令 $Q$ 为全图 $o-y$ 流，$Q'$ 为 $D$ 图 $o-z$ 流，$\widetilde Q$ 为 $-$ 图 $x'-y$ 流。令 $d=o-x'$。当 $c_A(x'-z)>0$ 时，
$$
 \begin{aligned}
   \|Q_{F,E}-Q'_F\otimes\widetilde Q_E\|_{\rm TV}
      &\le\frac{\sqrt{2S(z,y)c(o+x'-z-y)}}{c(o-y)c_A(x'-z)},\\
   S(z,y)&=\langle C_d C_{z-y}\rangle
                                  -\rho\, c_D(d)c_-(z-y).
 \end{aligned}                                                       \tag{4}
$$
关键在于没有把 $F$ 的强度加倍。逐项在 $A$ 上用同一行列式，
$$
 \begin{aligned}
 &|c_A(o+\alpha+\omega-y)c_A(x'-z)
             -c_A(o+\alpha-z)c_A(x'+\omega-y)|^2\\
 &\qquad\le2\operatorname{Cov}_A(C_{d+\alpha},C_{z+\omega-y})
                                c_A(o+x'+\alpha+\omega-y-z).
 \end{aligned}
$$
对绝对值乘 $w_1w_n$ 求和。由于每组反向后权不变，联合余弦项恢复 $\langle C_d C_{z-y}\rangle Z/Z_A$，均值乘积项恢复 $c_D(d)c_-(z-y)Z_D Z_-/Z_A^2$。另一因子同样恢复完整图。最后将积测度的质量调至一，额外付出的 $\ell^1$ 误差不超过质量差，正好被总变差的 $1/2$ 吸收，得到 (4)。如果把积测度中第二个边缘换回 $Q_E$，误差至多加倍。

## 一条长边的对称响应

以下送大自由盒到全格。固定 $\beta$ 在[局部通量](../profile.md)所取的候选开温带满测集中。对任意固定中性表 $P$，定义
$$
        b_P(z)=\tfrac12(a_{z+P}+a_{z-P})-c(P)\ge0 .
$$
对另一中性表 $e$ 有
$$
       \boxed{\quad
        |b_{P+e}(z)c(P)-b_P(z)c(P+e)|^2
                                    \le b_e(z)b_{2P+e}(z).
        \quad}                                                       \tag{5}
$$
在同图两角 Gram 矩阵
$\langle v_u,v_v\rangle=c((u+v)/2)c((u-v)/2)$ 中置 $h=z-y$。取
$v_{h+e}-v_{h-e}$ 与 $v_{h+2P+e}-v_{h-2P-e}$。两者范数平方分别为 $2\operatorname{Cov}(C_h,C_e)$ 和 $2\operatorname{Cov}(C_h,C_{2P+e})$。内积为
$$
 2\big[\operatorname{Cov}(C_h,C_{P+e})c(P)
                         -\operatorname{Cov}(C_h,C_P)c(P+e)\big].
$$
用 Cauchy–Schwarz，消去 $2c(h)$ 后送 $y$ 远去即证 (5)。两边同时作反号差使第二因子仍然是响应。

取
$$
       R=\lceil L^{4/9}\rceil,\qquad
       l=\min\{j\ge1:G(je_1)\le L^{-1/6}\},\qquad x'=l e_1,\qquad
       s=\lfloor L^{1/24}\rfloor .
$$
由普通二点的[上下界](reach.md#两个预备估计)和 $G((j+1)e_1)\ge G(j e_1) G(e_1)$，有
$$
       c L^{1/9}\le l\le C L^{1/6},\qquad G(x')\asymp L^{-1/6}.
$$
在 $R\le |z|_\infty\le2R$ 的壳上，$|w|_\infty\le2l$ 时 $G(z-w)\asymp G(z)$，由[对数平移估计 (2)](reach.md#两个预备估计)。令 $u_j=j e_1$，$P_j=o-u_j$，$e_j=u_j-u_{j+1}$。有
$$
                       b_{2P_j+e_j}(z)\le C G(z)c(P_j).
$$
确实在 $y$ 送远以前，将[两团交换 (6)](../separation.md#固定局部更改下的短程项)用于 $2o-u_j-u_{j+1}$ 与 $\pm(z-y)$，只保留该证明中的上界。没有跨接时至多是两个矩的乘积。有跨接时抽出一次跨组配对，余下的两团净荷相反且非零，必能再抽出一次跨组配对。这两次各用掉 $z,y$ 中的一枚以及本地一正一负的两枚，留下的最后一对本地标签的读数为 $c(P_j)$ 或 $c(P_{j+1})$，均至多 $c(P_j)$。保留这个因子后除以 $G(z-y)$，令 $y$ 远去即得。标签重合时照样保留编号。

将 (5) 除以 $c(P_j)c(P_{j+1})$ 的平方再开根。沿 $j$ 求和，乘回 $c(d)$，用 $c(d)\le c(P_{j+1})\le c(P_j)$，得到
$$
                   b_d(z)\le C \sqrt{\frac{G(z)}{G(x')}}
                                 \sum_{j<l}\sqrt{b_{e_j}(z)}.         \tag{6}
$$
同[择点估计](current-window.md#选辅助点)，在所述壳上可以选到 $z$ 使 $\sum_{j<l} b_{e_j}(z)\le C_\beta l R^{-3}\log^3(2R)$，温度满测集并不依赖于 $l$，因各键的和只需把同一个预算平移。于是
$$
            \frac{b_d(z)}{G(z)}
      \le C_\beta l G(x')^{-1/2}R^{-3/4}\log^{3/2}(2R)
      \le C'_\beta L^{-1/12}\log^{3/2}(2L).                           \tag{7}
$$
此处用了 $G(z)\gtrsim R^{-3/2}$。

## 处理删割与配分比

固定 $L$ 送大自由盒再送 $y$ 到无穷。删除 $F$ 上的边，对两端点积有
$$
 \begin{aligned}
       0\le c_D(x'-z)-c_A(x'-z)
           &\le C m G(x')G(z),\\
       0\le \lim_{|y|\to\infty}
                     \frac{G(z-y)-c_-(z-y)}{G(y)}
           &\le C m G(z).
 \end{aligned}                                                       \tag{8}
$$
确实沿 $F$ 逐边积分，协方差受[同号四腿上界](../../embedding/energy.md#精确比较)控制，即至多为两种跨接二点乘积之和的一半，二点都可放大到全格。$F$ 端点在 $Q_{s+1}$ 中，到 $x',z$ 的点积分别至多 $C G(x'), C G(z)$，仍由对数平移估计。到 $y$ 的点积除以 $G(y)$ 在固定 $L$ 时趋一。有限删边后的极限由固定窗倾斜的一荷极限存在，只用上极限也可以。

由 (8) 第一式和[盒外增量](cap.md#任意削弱的盒外增量)，
$$
 c_A(x'-z)\ge G(x'-z)-2W^2-C m G(x')G(z)\ge c G(z),
$$
因为 $G(x'-z)\asymp G(z)$ 且
$$
           m G(x')\le C L^{-1/12},\qquad
         W^2/G(z)\le C L^{-3/4}R^{3/2}\le C' L^{-1/12}.              \tag{9}
$$
在 (4) 先减去 $G(x')G(z-y)$ 留出协方差，再对其余三因子用 (3)、(8) 及 $G(x')-c_D(d)\le 2W^2$，得到
$$
 \limsup_{|y|\to\infty} S(z,y)/G(y)
    \le b_d(z)+2W^2+C m G(x')[G(z)+ W^2].
$$
另一因子 $c(o+x'-z-y)/G(y)$ 的极限至多 $G(z)+G(x'-z)\le C G(z)$，由四腿同号配对。以 (7)、(9) 代入 (4)，换回真实外边缘，得到
$$
    \|(\mathcal Q_o)_{F,E}-Q'_F\otimes(\mathcal Q_o)_E\|_{\rm TV}
                        \le C_\beta L^{-1/24}\log^{3/4}(2L).
$$
这里先对任意有限个外部坐标传递极限，再取上确界。按首节补入内区，最后可用三角不等式把 $Q'$ 换回普通源，证得 (2)。该论证控制幂次分离的两窗，仍未给出仅固定倍率分离时的同类小量。
