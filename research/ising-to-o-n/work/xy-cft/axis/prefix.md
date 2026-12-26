# 任意无接触列上，普通桥的亚线性前缀忘掉远端

**研究推导，待复核。** 三维最近邻零场铁磁 XY，自由态取 $\beta_\chi$，用[普通桥](return.md)的 $G,g,X_s,a_s,\mu$ 和最大范数。没有磁场高斯性、二荷合格性或 $D_R$ 的假设。以下只观察从原点开始到离开一个小盒为止的普通桥，不观察随后回到小盒内的部分或其它闭圈。与[内盒物理电流换端](../../non-gaussianity/occupation/source.md)相比，减弱了尺度假设，同时只保留路径前缀。

## 普通桥与任意削弱图

设 $G(Re_1)\ge c_0 a_R$，$h\ge1$。以 $\Pi_v$ 表示把 $\mu_{0v}$ 按总质量 $G(v)$ 归一后，读到首次离开 $Q_h$ 的前缀律。保留出盒位置及出盒以前各次停留的全部标记，出盒位置本次的标记不读。取
$$
         16(h+1)\le r,\qquad b=2^n r\le cR/8,\qquad
         m=\sum_{i=0}^{n-1}\frac{X_{2s_i}-X_{s_i}}{X_{s_i}},
         \qquad s_i=2^i r .
$$
其中 $0<c<1<C$ 固定，$r$ 为整数。由固定倍增，
$m\asymp\log(X_b/X_r)$。有
$$
  \boxed{\quad
    \sup_{cR\le |v|,|v'|\le CR}\|\Pi_v-\Pi_{v'}\|_{\rm TV}
         \lesssim_{c,C,c_0} m^{-1}+b/R+(h+1)R^3/r^4 .
  \quad}                                                          \tag{1}
$$
可在任意更早的到达步停止。特别沿一列 $R\to\infty$，若按 $X_R$ 归一的磁二点位移测度收敛且在原点无原子，则任意 $h=o(R)$ 均有 (1) 左端趋零。事实上无接触给 $X_{o(R)}/X_R\to0$，$g(R)\gtrsim a_R$ 由保留固定壳及轴向对数凸性得到。取 $T=R/(h+1)$，$r=\lceil RT^{-1/8}\rceil$，先令 $b$ 落在固定 $[dR,2dR]$，$d>0$ 足够小。由固定倍增，$X_b/X_R$ 下界为正，故 $m\to\infty$。再令 $d\downarrow0$。

证明先考察任意局部改图 $J$，仅与 $Q_{h+1}$ 相接的边可降到 $[0,\beta_\chi]$ 中任意数值。记 $B=G^J$，$z\in Q_{h+1}$，$F_u=B(z,u)$，$S_i=Q_{2s_i}\setminus Q_{s_i}$，
$$
 d_i=\frac{X_{2s_i}-X_{s_i}}{X_{s_i}},\qquad
 A_i=\frac{\sum_{u\in S_i}F_u}{X_{s_i}},\qquad
 \lambda_i=\frac{2\sum_{j<i} d_j+d_i}{m^2},\qquad
 \delta=b/R+(h+1)R^3/r^4 .
$$
对任一 $cR\le |v|\le CR$，有一致的单侧相对界
$$
   \boxed{\quad
    \frac{F_v}{G(v)}
       \ge [1-C_1(\delta+m^{-1})]\sum_i\lambda_i A_i,
                \qquad \sum_i\lambda_i d_i=1 .
   \quad}                                                          \tag{2}
$$
常数不依赖于 $F_v$ 的大小。即使只给任意非负的前缀筛选，也能保留 (2) 的单侧相对精度。没有由 (2) 单独断言每一张改图的相对误差在两个方向都小。

## 在已改图上另作双副本开迹

只需证 $m\ge1$ 且 $\delta$ 充分小的情形。对所有壳中点 $u$ 有
$$
                      B(u,v)/G(v)=1+O(\delta).
$$
确实，原格 $G(u-v)/G(v)=1+O(b/R)$，由[相对梯度](../../large-charge/relativegradient.md)及轴向对数凸性。保留避开 $Q_{h+1}$ 的步列，这些步列在改图上权不降。[小盒命中](../../non-gaussianity/transport/box.md)给舍弃质量至多 $C(h+1)g(\lfloor r/2\rfloor)/r\lesssim C(h+1) X_R/r^4$，因此有下界。上界只用 $B\le G$。

若 $F_v=0$，因壳中点与 $v$ 在未改外部连通，(2) 自动成立。否则在改图中另取[双副本开迹](../../large-charge/tailorder.md#有限图上保留双访主项的系数一)，由 $z$ 到 $v$，按 $F_v$ 归一，记访问指示为 $I_u$。有
$$
  F_v\mathbb E I_u=F_u B(u,v),\qquad
  F_v\mathbb E I_uI_w\le (\sqrt{L_{uw}}+\sqrt{L_{wu}})^2,\qquad
  L_{uw}=F_u B(u,w) B(w,v).
$$
二访上界也覆盖 $u=w$。只须在有限盒证明以下矩估计再取自由极限，指示数目有限，无需假定辅助开迹本身的无限体积极限。

置 $N_i=\sum_{u\in S_i} I_u/X_{s_i}$，$N=\sum_i N_i$，$A=\sum_i A_i$，$a=F_v/G(v)$。则 $a\mathbb E N=(1+O(\delta))A$，且
$$
              a\mathbb E N^2\le
               2(1+C_2\delta)\sum_{i<j} A_i d_j + C_2 A .         \tag{3}
$$
说明跨壳费用。$i<j$ 时，对 $u\in S_i,w\in S_j$ 分别有
$$
 \begin{aligned}
      \sum_{w\in S_j} B(u,w)/X_{s_j}&\le d_j+C_3 2^{i-j},\\
      \sum_{u\in S_i} B(u,w)/X_{s_i}&\le C_3 2^{i-j}.
 \end{aligned}
$$
相邻壳或同壳均由行和付常数。间隔至少两格时，第一式把 $S_j$ 平移 $u$，差集点数至多 $C s_i s_j^2$，二点至多 $C a_{s_j}$；第二式由 $a_{s_j}/a_{s_i}\lesssim s_i/s_j$。于是二访的两个顺序分别付 $(1+C\delta)A_i d_j+C2^{i-j}A_i$ 与 $C 2^{i-j}A_j$，几何平均项至多 $C 2^{(i-j)/2}\sqrt{A_i A_j}$。后几项求和为 $O(A)$，证得 (3)。这里没有将某个 $d_i$ 除到误差中，允许每一层的相对增量都趋零。

由 Cauchy 及 (3) 先得 $A\lesssim m a$。再用 $\mathbb E(1-N/m)^2\ge0$，
$$
 \begin{aligned}
     a&\ge 2A/m-2\sum_{i<j} A_i d_j/m^2
                        -C(\delta+m^{-1})a\\
      &\ge \sum_i \lambda_i A_i-C(\delta+m^{-1})a .
 \end{aligned}
$$
权重归一只须展开 $(\sum_i d_i)^2$，(2) 得证。

## 由单向相对界到原桥全变差

按[完整前缀 (2)](erase.md#精确的步权)读到首次出盒，记前段传递权为 $d\omega$，出盒位置为 $z$，留下点参数 $p$。对于任一盒外终点 $u$，后段总质量恰为 $F_u=G^{J^p}(z,u)$，因为 $p_z=p_u=1$，且
$$
                G(u)=\int F_u\,d\omega .
$$
特别，$\int A_i\,d\omega=d_i$。故
$$
           d\bar\Pi=\left(\sum_i\lambda_i A_i\right)d\omega
$$
是一份概率，等于先按权 $\lambda_i G(u)/X_{s_i}$ 在全部壳中选 $u$ 再读 $\Pi_u$。由 (2)，$d\Pi_v\ge [1-C_1(\delta+m^{-1})]d\bar\Pi$。两边的概率总质量都是一，故有 (1)。对某个稀少的前缀事件，这个论证给出来自各壳共同混合的下界，尚未给出该事件自身概率单位的上界。
