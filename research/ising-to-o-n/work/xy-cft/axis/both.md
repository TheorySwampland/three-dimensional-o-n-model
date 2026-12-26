# 两个亚线性端段的全变差独立

**研究推导，待复核。** 沿用[普通桥前缀](prefix.md)的三维临界自由 XY，$x=0$，$cR\le |y-x|\le CR$，$G(Re_1)\ge c_0 a_R$。在同一普通桥 $x\to y$ 的两个方向分别读到首次走出各自半径 $h$ 的盒为止，保留盒内全部实际停留时间。各自平移至以零为起点，保留原坐标轴，所得联合概率记为 $J_{xy}$。令 $\overline\Pi$ 是[单端壳混合](prefix.md#由单向相对界到原桥全变差)的同一概率。则
$$
   \boxed{\quad
   \|J_{xy}-\overline\Pi\otimes\overline\Pi\|_{\rm TV}
        \lesssim_{c,C,c_0} m^{-1}+b/R+(h+1)R^3/r^4 .
   \quad}                                                          \tag{1}
$$
取 $r,b,m$ 如[前缀结论](prefix.md#普通桥与任意削弱图)，可将该处 $b$ 的上界缩至 $cR/16$。沿任意无接触二点列，对任何 $h=o(R)$，两端都不记另一端方向，联合律也与两边缘的乘积相差 $o(1)$。这不要求 $D_R$ 小、W 或二荷增长条件。与[两端增长盒](../../large-charge/endbox.md)的比较只涉及随普通链读到的部分，不含其它流的闭圈、回返后再次入盒的路径或整盒边重数。

## 两次切开

下文仍用绝对位置，记 $P,Q$ 为两端段，$z,w$ 为第一次走出各盒时的到达点。用 $d\alpha(P),d\beta(Q)$ 表示[读到出盒的传递权](erase.md#精确的步权)，对应剩余点参数是 $p,q$，削弱支撑分别在两个互离的盒内。设
$$
     F_P(u)=G^{J^p}(z,u),\qquad H_Q(u)=G^{J^q}(u,w),
                \qquad B=G^{J^{pq}} .
$$
对两个盒外的 $u$，
$$
       \int F_P(u)d\alpha=G(x-u),\qquad
       \int H_Q(u)d\beta=G(u-y).
$$
两个出盒点在各自时序中必都先于另一端的反读起段。按[实际时间密度](../../non-gaussianity/competition/stop.md#连续时间与改换终点)在两端同时切开，得到
$$
           G(x-y)dJ_{xy}=\rho(P,Q) B(z,w)d\alpha\, d\beta ,
            \qquad \rho=\frac{Z(J^{pq}) Z(J)}{Z(J^p) Z(J^q)}\ge1.   \tag{2}
$$
中段在 $z,w$ 处包括尚未支付的停留，两点参数均为一。真空比的方向由[配分乘性](../../large-charge/twotrail.md#真空比的乘性下界)给出。即使 $\rho$ 的逐样本上界很大，下文只用其下界。

对 $x$ 一侧任一中间壳上的 $u$，有两个不同的误差
$$
 \begin{aligned}
  \int [F_P(u)-B(z,u)] d\alpha
         &\lesssim_{c,C} (h+1)a_R/R,\qquad && Q\ \text{固定},\\
  \int [H_Q(u)-B(u,w)] d\beta
         &\lesssim_{c,C} (h+1)X_R/r^4, && P\ \text{固定}.
 \end{aligned}                                                       \tag{3}
$$
两被积项都非负。第一式在 $J^p$ 中比较 $z\to u$ 的普通桥，忽略访问 $y+Q_h$ 的步列后，其余步列加上 $q$ 削弱只会增重。所忽略质量乘前缀再求和，至多是原格 $x\to u$ 的普通桥碰到 $y+Q_h$ 的质量。因此由[小盒命中](../../non-gaussianity/transport/box.md)得到第一式。第二式用 $y\to u$ 的桥碰到 $x+Q_h$，最近距离由 $r$ 给出。这里没有把条件于一个前缀的桥直接当成原桥。

## 中段再作一次双副本开迹

置 $g=G(x-y)$，$e=m^{-1}+\delta$，$\delta=b/R+(h+1)R^3/r^4$，只需处理 $m\ge1$ 且 $e$ 小。任取两个端段的联合读数 $0\le f(P,Q)\le1$。记
$$
        L_i=\int f(P,Q)\,
                \frac{\sum_{u\in S_i}F_P(u)}{X_{s_i}}d\alpha(P)
                                     d\Pi^x_y(Q),\qquad 0\le L_i\le d_i ,
$$
其中 $\Pi^x_y$ 是 $y\to x$ 的归一反读前缀。对每个 $u\in S_i$，将 $H_Q(u)d\beta/g$ 换成 $d\Pi^x_y(Q)$ 的全变差费用至多 $C e$。确实前者是 $G(u-y)/g$ 倍的 $y\to u$ 前缀，系数为 $1+O(\delta)$，再用[单端界 (1)](prefix.md)。对 $y$ 端使用该界时可将宏观端距范围稍放宽。

对每对 $P,Q$，在 $J^{pq}$ 上取 $z\to w$ 的双副本开迹，按 $B(z,w)$ 归一。记 $N_i,N$ 为[相同壳计数](prefix.md#在已改图上另作双副本开迹)。定义非负积分
$$
              \mathscr I(Y)=\frac1g\iint f B(z,w)\,
                                      \mathbb E_{P,Q} Y\,d\alpha d\beta .
$$
则
$$
 \begin{aligned}
        \mathscr I(N)&\ge\sum_i L_i-C e m,\\
        \mathscr I(N^2)&\le 2\sum_{i<j}L_i d_j+C e m^2 .           \tag{4}
 \end{aligned}
$$

对第一行，单访给 $B(z,u)B(u,w)$。将它换回 $F_P(u)H_Q(u)$，损失至多
$$
            [F_P(u)-B(z,u)] H_Q(u)+F_P(u)[H_Q(u)-B(u,w)].
$$
按 (3) 积分再除以 $g$，每个 $u\in S_i$ 至多付 $C[(h+1)a_R/R+\delta G(x-u)]$。按 $1/X_{s_i}$ 求和，第二项总共 $C\delta m$，第一项因
$\sum_i a_R/a_{s_i}\lesssim\sum_i s_i/R\lesssim1$ 至多付 $C\delta$。再作前述 $Q$ 端前缀的替换，总损失至多 $C e m$。

对第二行，用[双访两顺序](prefix.md#在已改图上另作双副本开迹)。在 $i<j$、$u\in S_i,t\in S_j$ 上，第一顺序上界为 $F_P(u)G(u-t)H_Q(t)$。把 $H_Q(t)d\beta/g$ 换成 $d\Pi_y^x$，两壳加权求和后得到
$$
                L_i(d_j+C 2^{i-j}) + C e\,d_i(d_j+C 2^{i-j})
$$
的上界，用的是前缀证明中的平移壳行和。逆顺序上界为 $C d_j 2^{i-j}$，只须丢掉 $f$。几何平均项由 Cauchy 至多 $C\sqrt{d_i d_j}\,2^{(i-j)/2}$，同壳至多 $C d_i$。求和得第二行。

最后由 (2)、(4) 及 $\mathscr I((1-N/m)^2)\ge0$，
$$
       \int f\,dJ_{xy}
         \ge \mathscr I(1)
         \ge \frac2m\sum_i L_i-\frac2{m^2}\sum_{i<j} L_i d_j-C e
         \ge \sum_i\lambda_i L_i-C e .
$$
末项主项恰为 $f$ 对 $\overline\Pi\otimes\Pi_y^x$ 的积分。用概率总质量及单端估计即得 (1)。同一论证还给 $\mathscr I(1)$ 在 $f=1$ 时至少为 $1-C e$。故原桥下
$$
                  \mathbb E_{J_{xy}}[1-1/\rho]\le C e .
$$
这给两端留下的真空配分比本身的一项概率控制。
