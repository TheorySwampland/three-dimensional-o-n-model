# 同尺度两枚远腿的平均饱和

取三维最近邻零场铁磁 XY 的自由态，$\beta_\chi\le\beta\le\beta_m$，采用[精确剩余系数](exact-cost.md)的假设和记号。特别地，假设 $\kappa>0$，不另假设四点 Wick 分解或合并配对的无穷轨道唯一。写
$$
    H_{xy}=c(2\delta_0-\delta_x-\delta_y),\qquad
    G_x=G(x),\qquad X_R=\sum_{x\in Q_R}G_x.
$$

## 定理

在任意趋于无穷的半径列上，
$$
 \boxed{\qquad
    \lim_R\frac1{X_R^2}
       \sum_{x,y\in Q_R}
               \big|H_{xy}-\kappa G_x G_y\big|=0 .
 \qquad}                                                                  \tag{1}
$$
特别地，在[满足固定增长条件的好半径](../../xy-threshold/fusion.md#两次极限) $R$ 上，可把 $Q_R$ 换成 $Q_{4R}$ 而保持分母不变，也可在 $Re_1+Q_{\lfloor\epsilon R\rfloor}$ 上取两点，$\epsilon\in(0,1)$ 任意固定。后者是因为该盒内 $G_x\asymp X_R/R^3$。

记 $\mathbb P_i$ 为从 $i$ 出发的极限普通臂，$\mathbb P_{xy}$ 为两端固定时从 $x$ 走至 $y$ 的普通链。均带实际时间。链在 $v$ 的总时间是 $T_v$，整条链的剩余半径为 $p_v=\sqrt{1-T_v}$，定义
$$
                       h_v=p_v\Lambda_v(p).
$$
对有限链 $\Lambda_v$ 只是作过该次削弱后的长腿系数 $\lambda_v$，对无穷链则是依次作有限处削弱后的下确界。全页中 $h_v$ 一律以其所在期望的那条链为准。

## 一条链上两个时刻的两种切法

对互异的 $0,x,y$，在 $\mathbb P_y$ 下记时间位置为 $I_t$，写
$$
             J_{x,y}
               =\mathbb E_y\!\int_{0\le t<s<\infty}
                  \mathbf1_{\{I_t=0\}}\mathbf1_{\{I_s=x\}}\,dt\,ds .
$$
由一条实际普通臂的两种切开方法有
$$
 \boxed{\quad
            J_{x,y}
                =\mathbb E_0[T_x p_0 p_y G^p(0,y)]
                = G(x-y)\mathbb E_{xy}[T_0 h_x].
 \quad}                                                                     \tag{2}
$$
其中 $G^p$ 是半径 $p$ 下的自由二点函数。第一式在 $t$ 切开，直接用[整条后段移根 (6)](../../os/vector/suffix.md#在任意时刻切开)，后段测试为 $T_x$。[确定削弱](../../xy-threshold/remaining.md#确定的不均匀削弱)保证其中的剩余态就是 $G^p$ 所用的自由态。

第二式先在两端 $y,b$ 固定的有限链上于 $s$ 切开。其右边此时为
$$
          G(x-y)\mathbb E_{yx}\left[
                  T_0 p_xp_b\frac{G^p(x,b)}{G(y-b)}\right].
$$
的确，在 $x$ 处切口前后的两份时间相加得原时间，切口时间和原时间改成两份时间的 Jacobian 为一。把前段 $y$ 至 $x$ 的各次时间先分出，再在剩余份额内读后段 $x$ 至 $b$。由[时间密度 (3)](../../os/vector/suffix.md#时间密度)，后段求和后给出 $p_x p_b G^p(x,b)$，原归一化还需除以 $G(y-b)$。测试 $T_0$ 只读前段。给定两个端点的链可反向，因步权与所有顶点的剩余份额都不变。令 $b$ 远去，$p_b$ 在每条有限前段上最终为一，$G^p(x,b)/G(y-b)\to\lambda_x(p)$ 且比值一致有界。左侧的有序时间可用固定前缀逼近，因为两点总时间各至多一，余项由[迟到访问](../../os/vector/late.md#从平均时刻到每个时刻)在 $0,x$ 的两项之和控制。即得 (2)。

## 带一次耗时的有限桥在端头的局部律

设 $|x|,|y|,|x-y|$ 都趋于无穷，且
$$
         G_x G(x-y)/G_y\longrightarrow0,\qquad
         H_{xy}\ge\delta G_x G_y                                          \tag{3}
$$
对某个 $\delta>0$ 成立。则在 $\mathbb P_{xy}$ 按 $T_0$ 加权再归一后，从 $x$ 出发的任意固定步数的带时间前缀，平移 $x$ 到原点，其律趋于 $\mathbb P_0$ 的同样前缀。

先证明所需的箭头局部收敛。取归一有向流 $\mathcal R_{x+y-2\delta_0}/H_{xy}$，移到 $x$ 读图。记原点在新坐标下为 $u=-x$，另一端为 $v=y-x$。此图的散度是
$$
                         \delta_0+v-2u .
$$
它的局部极限为 $\mathcal Q_0$。事实上，固定有限边集 $L$ 并指定双向重数 $a$，置 $P=\delta_0-\partial a$，撇号表示删除 $L$。取 $B_L$ 为删后除以删前的真空配分比。精确模式的概率为
$$
         B_L\prod_{e\text{ 在 } L\text{ 上有向}}
                     \frac{(\beta/2)^{a_e}}{a_e!}\,
                         \frac{c'(P+v-2u)}{H_{xy}} .
$$
由[反向单臂的逐腿抽取 (3)](backward.md)，
$$
          c'(P+v-2u)
             \le 2G(u-v)c'(P-u)+C_P G(u)^2G(v).
$$
该估计允许 $u,v$ 同时远去。首项中 $v$ 接到一枚 $u$，余项中 $v$ 要接到 $P$，另有两枚 $u$ 分别接到 $P$。因 $G(u)=G_x$，$G(u-v)=G_y$ 且 $G(v)=G(x-y)$，除以 (3) 的下界后误差趋零，首项上极限至多 $2a'_P/\delta$。这里 $a'_P=\lim_{|u|\to\infty}c'(P-u)/G(u)$。故任一局部聚点受 $(2/\delta)\mathcal Q_0$ 支配，比较常数与指定的模式无关。所需紧性来自[固定荷数的重数界](../../switch/visit/mark.md#余荷固定时的边占用矩)。每个固定窗内最终具有单源的同一散度和局部条件核，因此聚点的密度在每个窗外可读，由[单源尾平凡](source-tail.md#结论)必为一。

对从 $x$ 到 $l$ 的固定步列，取前缀的时间，不提前读取 $l$ 上的下一份停留，所得有限削弱为 $r$。在平移 $x$ 后，这些数据固定。如上局部收敛给出
$$
                 \frac{c^r(2\delta_0-l-y)}{H_{xy}}
                         \longrightarrow \lambda_{l-x}(\tilde r),         \tag{4}
$$
其中左侧用原空间坐标，$\tilde r$ 是将 $x$ 移到原点后的 $r$。为核对，先沿固定路径从 $x$ 至 $l$ 取箭头表 $k$，散度 $x-l$。对上述归一流取缩放降阶乘 $D_k$ 再乘剩余重数的削弱因子 $W_r(n-k)$。其期望为 (4) 左侧乘真空配分比 $Z_r/Z$。固定阶矩一致可积，故传到单源后得到同一配分比乘 (4) 右侧。

现在回到按 $T_0$ 加权的普通桥。由[耗时公式 (13)](../../os/vector/late.md#从平均时刻到每个时刻)，
$$
         \mathbb E_{xy} T_0=\frac{H_{xy}}{2G(x-y)},\qquad
         \mathbb E_{xy}[T_0\mid\text{前缀}]
                   =\frac{c^r(2\delta_0-l-y)}{2G^r(l,y)} .
$$
第二式用到 $0$ 不在此前缀内，故 $r_0=1$。乘以普通桥的[前缀密度 (7)](../../xy-threshold/arm.md#条件于任何有限前缀)并归一，得长度 $k$ 的该步列相对于各步的绝对时间的密度
$$
          (\beta/2)^k (Z_r/Z) r_l\,
                  \frac{c^r(2\delta_0-l-y)}{H_{xy}} .
$$
由 (4) 逐点趋于 $\mathbb P_0$ 的普通单臂密度。两边总质量均为一，故对固定前缀有总变差收敛。

整条链的 $h_x$ 不超过只用这 $k$ 步的 $r_x\lambda_x(r)$，这只是 Ginibre 单调性。先用前缀收敛再送 $k\to\infty$，由[精确剩余系数 (1)](exact-cost.md#结论)，得到
$$
          \limsup
             \frac{\mathbb E_{xy}(T_0 h_x)}{\mathbb E_{xy}T_0}
                            \le \mathbb E_0[p_0\Lambda_0(p)]
                            =\kappa/2.                                    \tag{5}
$$
这个上界不要求在指定了桥访问原点的条件下，远离桥端头的全部削弱都可略去。

## 两个时刻的总量

在 $0,x,y$ 互异的范围，有
$$
                  0\le J_{x,y}\le H_{xy}/2\le G_x G_y/2 .               \tag{6}
$$
这由 (2)、$h_x\le1$ 与[背景三角不等式](../../switch/background.md#定理)得到。以下设重合处 $J_{x,y}=0$，因为重合对归一化求和的影响为 $o(1)$。

先由 (2) 第一式证明
$$
              \lim_R\frac{\sum_{x,y\in Q_R}J_{x,y}}{X_R^2}
                                     =\kappa^2/4 .                        \tag{7}
$$
记
$$
       U_R=\frac1{X_R}\sum_{0<|x|\le R}T_x,\qquad
       V_R=\frac1{X_R}\sum_{0<|y|\le R}p_0 p_yG^p(0,y).
$$
左侧即 $\mathbb E_0 U_R V_R$ 的极限。确实删去 $x=y$ 对乘积的贡献至多 $\sum_{Q_R}\mathbb E_0 T_x G_x/X_R^2\le 1/X_R$。由[普通臂的二阶矩](../../xy-threshold/remaining.md#极限链的任意事件)，$U_R$ 二阶矩有界，由[精确剩余系数 (2)](exact-cost.md#结论)，$V_R\to h_0$ 于二阶均值。于是只须计算 $\mathbb E_0[U_R h_0]$。由[耗时平均 (7)](exact-cost.md#两个期望的夹逼)及 $A(x)/G_x\to\kappa$，这个期望趋于 $(\kappa/2)\mathbb E_0 h_0=\kappa^2/4$，证明了 (7)。

## 从一次加权的桥返回两荷

在 $Q_R$ 中按 $G_x/X_R$ 独立抽取 $x,y$。$|x|,|y|,|x-y|$ 都依概率趋于无穷，因为每个固定大小盒的质量至多是体积除以 $X_R$。另有
$$
       \mathbb E\frac{G_x G(x-y)}{G_y}
              \le\frac{X_{2R}}{X_R^2}\sum_{x\in Q_R}G_x^2
                 \longrightarrow0 .
$$
这里用 $X_{2R}\lesssim X_R$、$G_x\to0$。所以 (3) 的第一项对典型点对成立。由 (2)、(5)、(6)，
$$
     \mathbb E\left[
            \left(\frac{J_{x,y}}{G_xG_y}
                     -\frac\kappa4\frac{H_{xy}}{G_xG_y}\right)_+
               \right]\longrightarrow0 .                                \tag{8}
$$
例如，从任一半径列再抽子列，使上述距离和比值条件几乎处处成立。对每个样本再按 $H_{xy}/(G_x G_y)$ 的聚点分成两种情形。聚点为零时用 (6)，严格正时用 (5)。这就给出 (8) 所需的逐样本上界。

另一方面，
$$
                      \limsup_{|x|,|y|\to\infty}
                          \frac{H_{xy}}{G_xG_y}\le\kappa .
$$
这是[两枚移动端点的访问上界](exact-cost.md#远腿在局部未改动处融合的上界)在未改图的情形，直接由差方向开迹在原点只能收敛到无穷轨道的事件上得到，不需 $x,y$ 彼此远离。故 $H_{xy}/(G_xG_y)$ 在上述随机点对上超出 $\kappa$ 的正部趋于零。由 (7)、(8) 及 $\kappa>0$，其均值下极限至少为 $\kappa$，二者合即 (1)。
