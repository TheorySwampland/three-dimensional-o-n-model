# 正密度母尺度上同号双腿的相对幂降

**研究推导，待复核。** 三维最近邻自由 XY，取 $\beta_\chi$。结合[超一次增长纪录](../virial/record.md)、[两种纪录的传递](../winding/record.md)与[伸缩不变概率上的同号点裂消失](../kelvin/orbit.md)，可在同一批格点母尺度上把[整面严格小量](collision.md)提高为尺度比的固定正幂。从一格到这一母尺度的全部中间半径都允许。未假设普通二点正规变化或任一格距下的精确伸缩。

## 选择及记号

以 $G(x)=\langle z_0\bar z_x\rangle$ 为点积二点，写
$$
     X_r=\sum_{Q_r}G,\quad u_r=X_r/r^3,\quad
     b_r=\sqrt{\langle z_0^2\bar z_{re_1}^2\rangle},\qquad d_r=b_r/u_r .
$$
所以 $u_r$ 与[整面记号](sandwich.md)的 $a_r^2$ 只差常数二。取[超一次增长的正密度集合 (1)](../virial/record.md)，记其指标集为 $\mathcal E$。即每个 $j\in\mathcal E$，$R=2^j$，有固定的 $\eta_0,\epsilon>0$ 使
$$
    X_s/X_R\le C(s/R)^{1+\eta_0}\quad(1\le s\le R),\qquad
    1-\frac{\mathbb E|\sum_{Q_R}z|^4}
                    {2(\mathbb E|\sum_{Q_R}z|^2)^2}\ge\epsilon .
$$
按[向两边同时计数](../../non-gaussianity/selection/anchor.md#同时向两边计数)，可选正下密度的 $\mathcal A\subset\mathcal E$ 及 $\beta>0$，使每个包含 $j\in\mathcal A$ 的正整数区间内至少有 $\beta$ 比例的 $\mathcal E$。因此还有 $X_s/X_R\le C(s/R)^{2-\eta_1}$ 于所有 $s\ge R$，$\eta_1>0$ 来自相同的单步估计。

**结论。** 取任意 $0<c_0<C_0<\infty$。有模型常数 $\sigma>0$，使每个 $j\in\mathcal A$、$R=2^j$ 及 $c_0R\le L\le C_0R$ 都满足
$$
 \boxed{\qquad
       \xi_L(M)\le C_{c_0,C_0}(M/R)^\sigma
                             \qquad(1\le M\le L/8).
       \qquad}                                                      \tag{1}
$$
$\xi_L(M)$ 是[四点行和 (1)](collision.md#原格四点费用)的平方根除以 $G_L$。故任一以小盒尺度 $M$ 归一的固定偶磁词 $F$，在完整平面上有
$$
     \|B_L(F)-(\mathbb E F)A^{2L}\|
                \le C_F(M/R)^\sigma\,u_R/u_M .
                                                                        \tag{2}
$$
这里 $A$ 是真整面转移，常数只依赖固定几何、窗上界和词长。因为 $G_L\asymp u_R$ 且 $u_R/u_M\lesssim M/R$ 于 $M\le R$，由[整面四点费用 (2)](collision.md#原格四点费用)即可。(2) 对任意固定物理能带的[去热隙算子](sandwich.md#两端能量截止)也成立。若 $M=2^i$ 的指标也在 $\mathcal A$，则[任意固定强度的有界偶高斯报告](noise.md)亦满足同样幂降，常数另依赖剂量。

## 在含许多非高斯纪录的区间内支付

固定 $\max(3/2,3-\eta_0)<\rho<3$。取
$$
  U_j=\max_{0\le i\le j}2^{-\rho(j-i)}u_{2^i},\quad
  B_j=\max_{0\le i\le j}2^{-\rho(j-i)}b_{2^i},\quad
  Q_j=B_j/U_j,\qquad q_j=\min_{0\le l\le j}Q_l .
$$
[两个历史值之比 (2)](../drift/ratio.md#任意前两尺度的单向界)给 $q_j\asymp Q_j$，且 $q_j$ 不增。在 $\mathcal E$ 内，由普通增长与[纪录传递 (1)](../winding/record.md#两方向的纪录传递)，
$$
    U_j\asymp u_R,\quad B_j\asymp b_R,\quad
    q_j\asymp d_R\asymp A(R e_1)/u_R,\qquad
    A(z)=\lim_{|x|\to\infty}\frac{\langle z_z^2\bar z_0\bar z_x\rangle}{G(x)} .
                                                                        \tag{3}
$$
$A(z)$ 为普通无限臂的一访概率。这里与下文只在指定终点上要求有历史界。

对任意 $\gamma>0$，存在有限整数 $N(\gamma)$ 使
$$
    l-i\ge N(\gamma),\quad
    \#(\mathcal E\cap[i,l])\ge\gamma(l-i+1)
          \quad\Longrightarrow\quad q_l\le q_i/2 .                    \tag{4}
$$
若不然，取长度趋于无穷的一列违反区间，等权取根，按[磁场平移表](../../non-gaussianity/selection/return.md#用磁场律作为表中坐标)记录场律、全部矩和 $\mathcal E$ 的指示。任一经验极限对平移不变，根指示为一的概率至少 $\gamma$。在该事件上场非高斯，因为格点亏损给[固定光滑窗下界](../../non-gaussianity/selection/density.md#结论)。按复返，可取具有无穷多个向内指示为一的时刻的典型根。

对任一固定 $m\ge2$，若根及 $-m$ 的指示都是一，则相应实际半径 $r=2^{-m}R,R$ 都满足 (3)。两者落在同一违反区间内，端点截去 $m$ 格的概率趋零。由 $q$ 不增及反设，$d_r\le C d_R$，常数与 $m$ 无关。两个历史界也有同一组 $\rho,C$。因此[远标后奇次访问 (2)](../drift/visits.md#同号两腿下界)给出一个固定光滑非负概率窗的同号平方，宽度 $2^{-m}$、关于 $x_1=2$ 反射时的归一配对下界 $c_*>0$。具体取窗支在 $Q_3$，在 $Q_{5/2}$ 上有正下界，按 $2^{-m}$ 缩小；格点上按总质量归一后可用该处的下界。极限场用盒单位，固定 $m$ 后配对按矩收敛，所以同一下界传给该事件上的几乎每份极限。对所有 $m$ 取可数交。于是沿无穷多个向内返回，同号平方的反射配对不能趋零，违反[不变概率上非高斯样本的点裂消失](../kelvin/orbit.md)。这证明 (4)。

取 $\gamma=\beta/2$ 和足够大的固定区间长度 $N(\gamma)+1$。把以 $\mathcal A$ 中指标为起点或终点的任一整数区间分成这种定长子区间及一段不足整长的余项。有至少固定比例的完整子区间满足 (4) 的密度条件，允许扣去固定个数。逐次相乘并用 $q$ 在间隙内不增，得
$$
       \boxed{\qquad
          q_l/q_i\le C\,2^{-\alpha(l-i)}
              \quad(i\le l,\ i\in\mathcal A\ \text{或}\ l\in\mathcal A)
          \qquad}                                                     \tag{5}
$$
其中 $\alpha>0$。在此式中没有要求另一个指标也有普通或二荷历史界。特别对 $\mathcal E$ 中同一侧的另一端可用 (3) 取回实际荷比。

## 一对近腿和两枚任意远腿

先取 $1\le M\ll R$，隐含的固定比例可任意缩小。由 $\mathcal A$ 的左侧计数，有 $i\in\mathcal E$ 使 $s=2^i$ 满足
$$
                2M\le s,\qquad s/R\le C (M/R)^{\beta/2}.
$$
事实上在 $[\lceil\log_2(2M)\rceil,j]$ 中取最早的 $\mathcal E$ 即可。于是
$$
                       d_R/d_s\le C(s/R)^\alpha .                    \tag{6}
$$
下面说明为何只须一个这样的 $s$，即使两枚远腿在不同的时间方向且距离比任意大。

令 $u,v\in Q_M$，$|x|_\infty,|x'|_\infty\ge c_0R$。由[一访的位置单调性](../../xy-threshold/dormant/cone.md#一个位移极限的向内锥)及[合格壳比较 (3)](../../embedding/association/residence-power.md#结论)，凡 $|w|_\infty\le10s$ 时
$$
     G(x-w),G(x'-w)\lesssim u_R,\qquad
     A(x-w),A(x'-w)\lesssim b_R .
$$
令 $T_w=C(x+x'-2w)$。由[三点交换的三角上界](../drift/cone.md#小锥和两端)，
$$
                 T_w\le A(x-w)G(x'-w)+A(x'-w)G(x-w)
                                      \lesssim b_R u_R .              \tag{7}
$$
对第一枚远腿另有
$$
                 |G(x-w)-G(x)|\le C(s/R)u_R .
$$
取 $x$ 绝对值最大的坐标为时间，在距离 $\gtrsim R$ 的空段按两端正转移分解。两端单腿向量各有范数 $O(\sqrt{u_R})$，共同时间或空间平移的费用为 $O(s/R)$，如[格点整团平移](collision.md#穿过原格最短距离)。

令 $a=\min(1,\alpha)/2$。若 $G(x)\le(s/R)^a u_R$，异号 Wick 直接给
$$
                   C(x+x'-u-v)\lesssim (s/R)^a u_R^2 .              \tag{8}
$$
否则 $G(x-w)\asymp G(x)$ 在上述范围一致，且对 $y=u,v$，
$$
              \frac{A(x-y)}{G(x-y)}
                  \lesssim (R/s)^a d_R
                  \lesssim (s/R)^{\alpha-a}d_s .
$$
故只要 $M/R$ 足够小，[裂腿单段 (4)](../pole/split.md#二荷纪录处的一段)可用，取其 $k=s$。这一处只要求 $s$ 的二荷历史和 $x$ 的局部普通二点比较。由 (7) 得
$$
              C(x+x'-u-v)\lesssim (T_u+T_v)/d_s
                         \lesssim (s/R)^\alpha u_R^2 .
$$
所以 (8) 对两种情形都成立。由 $s$ 的选取，右端可换为 $C(M/R)^\zeta u_R^2$，其中 $\zeta=a\beta/2>0$。

## 从逐点到行和及复返指数

在[四点行和](collision.md#原格四点费用)中，$j',k'$ 是两个非零的块偏移指标。由 $G$ 的轴向上界及母尺度向外的严格幂，异号 Wick 给每个上确界不超过
$$
             C u_R^2 (|j'|\,|k'|)^{-1-\eta_1}.
$$
与 (8) 取几何插值，在幂降项上取权 $0<\theta<\eta_1/(1+\eta_1)$，两条时间行均可和。再由 $G_L\asymp u_R$ 得 (1)，可取 $\sigma=\theta\zeta/2$。若 $M/R$ 有固定下界，直接用上述 Wick 行和即可。

最后可同时得到一项关于尺度平均的结论。按实际整数前缀记录 $\mathcal A$ 指示和[截断单臂增量](../../non-gaussianity/selection/leg.md) $v_i=Z_i-Z_{i-1}$，其中
$$
                  Z_j=\min_{0\le i\le j}\{-\log_2(A(2^i e_1)/u_{2^i})+j-i\}.
$$
任一经验极限中，指示为一有共同的正概率，其上磁场非高斯、普通盒质量指数 $1+\eta_0\le\lambda<2$。给定两个指示为一的时刻，(3) 和[两端比较 (3)](../../non-gaussianity/ratio/arm.md#两种端点)给 $Z_l-Z_i=\log_2(q_i/q_l)+O(1)$。因此 (5) 使任意这样的正向返回段都有
$$
                   Z_l-Z_i\ge\alpha(l-i)-C .
$$
按每个固定长度传至经验极限，再用遍历定理和复返，得单臂损失的条件均值 $\mathbb E[v_0\mid\mathcal I]\ge\alpha$。在两向返回序列上，真二荷 $b$ 的下降指数等于 $3-\lambda+\mathbb E[v_0\mid\mathcal I]$。这里尚未把后一指数压到 $3/2$ 以下。
