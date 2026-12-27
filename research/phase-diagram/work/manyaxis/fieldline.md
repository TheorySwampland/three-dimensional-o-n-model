# 最后实场直线上的响应由两份角核的乘积支付

**研究推导，待复核。** 取[一维补足 (2)](lastreport.md#补齐一根实数)的逐点场 $H_i(z)=h_i+z w_i$。用[终端格条件](uncouple.md)、[两平面差的凸序](balance.md)和[两端的微分比较](endpoint.md#同一比较的微分式)。$k=N-4\ge1$。按原记号 $x_i,y_i$ 为两正交平面的平方长度，$r_i=1-x_i-y_i$，$U_i$ 为互补 $k$ 维坐标。给出 $z$ 时互补块只有实场及 $-c_i r_i$ 的作用，没有点间键。$E_z$ 记该终端条件图平均。

## 精确局部项

对给定 $x,y$ 的两块圆周，各取一根坐标的实际二点 $K^P_{ij},K^Q_{ij}$，已含半径。写
$$
         T_{ij}(z)=E_z[K^P_{ij}K^Q_{ij}],\qquad
         b_i=|H_i(z)|,\qquad a_i=|w_i\cdot H_i(z)|/k .
$$
令 $m_k(s)$ 为 $k$ 维单球方向在强度 $s$ 实场下的磁化。以 $w_{i,\parallel},w_{i,\perp}$ 表相对于本点场方向的两部分，$b_i=0$ 时方向任选。则
$$
 \boxed{\begin{aligned}
      V(z)&=\operatorname{Var}_z\left(\sum_i w_i\cdot U_i\right)
                                    \le V_{\rm loc}(z)+8a^{\mathsf T}T(z)a,\\
      V_{\rm loc}(z)&=\sum_i E_z\left[r_i\left(
          |w_{i,\parallel}|^2 m'_k(b_i\sqrt{r_i})
                + |w_{i,\perp}|^2\frac{m_k(b_i\sqrt{r_i})}{b_i\sqrt{r_i}}
                      \right)\right].
 \end{aligned}}                                                     \tag{1}
$$
比值在零取 $1/k$。局部项不损失常数，沿场纵向读到真实纵向方差，亦适用于 $k=1$。

给定 $x,y$，各点互补方向独立，条件方差之和恰为局部项。互补线性读数的条件均值是
$$
          g=\sum_i \frac{w_i\cdot H_i}{b_i}
                                   \sqrt{r_i}\,m_k(b_i\sqrt{r_i}).
$$
每项在 $r_i$ 上的导数绝对值至多 $a_i$，由 $m'_k(s)\le m_k(s)/s\le1/k$，例如按[单球虚根](uncouple.md#用单点累计函数换元)。令 $D=\sum a_i(x_i-y_i)$。在终端的累计坐标上 $D\pm g$ 都递增，因为 $x$ 增、$y$ 减。用正关联得 $\operatorname{Var}_z g\le\operatorname{Var}_z D=8a^{\mathsf T}T(z)a$，最后一步是两平面共同转角。由此得 (1)。对只读 $x$ 的递增光滑 $f$ 也有
$$
           \left|\frac d{dz} E_z f\right|
             \le4 E_z\sum_{ij} a_i K^P_{ij} K^Q_{ij}\partial_{x_j}f
$$
见[单点场微分](endpoint.md#同一比较的微分式)。

## 大实场不需要按平方付费

现在假设度数、入射边强和及 $c_i\ge0$ 有固定上界。在每个实数 $z$ 上取
$$
               d_i(z)=\frac{|w_i|}{1+|h_i+z w_i|},\qquad
               b_i^*(z)=\sum_{j\sim i}d_j(z),\quad
           T^*_{ij}=\tfrac12 E_z[(K^P_{ij})^2+(K^Q_{ij})^2].
$$
则有
$$
        \boxed{\quad V(z)\le
               C\sum_i |w_i|d_i(z)
                        + C\, b^*(z)^{\mathsf T} T^*(z)b^*(z).\quad}    \tag{2}
$$
此处把随场一次增长的权换成随场倒数下降的权，同时各端移至其邻点。对角项需要单独取出，异点项容许改用两张各自的平方。

局部项由 $m'_k(s)\le m_k(s)/s\le\min(1/k,1/s)$ 支付。另有逐点矩
$$
           E_z[(x_i+y_i)^l\mid\{x_j,y_j:j\ne i\}]
                             \le C_l(1+b_i)^{-l}\qquad(l\ge1).      \tag{3}
$$
去掉入射边及平方势，单点密度比仍有界。剩下的球面在本点实场下沿场分量为 $t$，$x_i+y_i\le1-t^2\le2(1-t)$。其一维密度正比于 $(1-t^2)^{(N-3)/2}e^{b_i t}$，直接积分即得 (3)。同理可同时控制任意两点的乘积矩。

矩阵 $T(z)$ 半正定，因给定长度后的两点阵逐项相乘仍半正定。其对角元为 $E_z x_i y_i/4$，由 (3) 给 $a_i^2 T_{ii}\le C d_i^2$。距离至多二的项按 Cauchy 交回对角即可。距离大于二时，两块各在首尾用单点圆周条件均值，得到
$$
  K^P_{ij}\le C x_i x_j\sum_{u\sim i,\,v\sim j} K^P_{uv},
             \qquad K^Q_{ij}\le C y_i y_j\sum_{u\sim i,\,v\sim j} K^Q_{uv}.
$$
例如给定全部绝对分量和另一轴的符号，在第一轴用 Ising 单点条件 $\tanh$ 展开时可用首条开路。等价地由铁磁高温展开中去掉端点的第一条边，余下有源分子再放宽为原图即可。第一轴两个端点外腿各有一份绝对值，所去边的 $\tanh$ 再给一份，故给出 $x_i x_j$。距离限制保证所去边不同。也可直接按[首尾一步](reflect.md#首尾一步)取此式。

先给定两块在各点的坐标绝对值，对四根轴各自的符号作用分别作 $\cosh,\tanh$ 展开。在求和前须把外部符号也按高温展开处理，所余系数非负。在每套符号图里，一条入射边只出现至多一次 $\tanh$，两端的 $\cosh$ 因子上下有界，$\tanh t$ 与 $t$ 可比。把 $K^P_{uv}K^Q_{u'v'}$ 乘回两块角配分后，两块各一处坐标插入一对外腿，各根轴的符号展开系数均非负。每一项读本点长度的幂数有固定上界，因为度数有界，所有外腿均不在 $i,j$。其余有限个邻点绝对值因子原样保留。此时单点先验连同实场及平方势积分，任何有界非负幂 $x_i^\alpha y_i^\beta$ 改权后仍满足 (3)，常数可随幂上界变。确实相对场分量的先验乘 $(1-t^2)^{\alpha+\beta}$ 及一个与 $t$ 无关的正角矩。故乘上额外的 $x_i y_i x_j y_j$ 只多付 $C (1+b_i)^{-2}(1+b_j)^{-2}$。对各个非负项求和，得
$$
       T_{ij}(z)
       \le\frac{C}{(1+b_i)^2(1+b_j)^2}
                \sum_{\substack{u,u'\sim i\\v,v'\sim j}}
                                       E_z K^P_{uv}K^Q_{u'v'} .
$$
末行的两块指标不必相同。用在邻域内移动实际标签后需付邻点长度，不能无条件将这个式子改成 $T_{uv}$ 的和。

对上式用 $2K^P_{uv}K^Q_{u'v'}\le(K^P_{uv})^2+(K^Q_{u'v'})^2$，再用 $a_i/(1+b_i)^2\le d_i/k$，有界度下正是 (2)。

## 到整段斜率

令 $I$ 为任意区间，$l=|I|$，则
$$
      \frac1l\int_I V(z)\,dz
           \le C(1+\sup_{z\in I}\|T^*(z)\|_{\rm op})
                \sum_i \min\left\{|w_i|^2,
                    \frac{|w_i|\log(1+l|w_i|)}{l}\right\}.           \tag{4}
$$
事实上 $|h_i+zw_i|$ 下盖其在 $w_i$ 上的投影绝对值。积分 $(1+\lvert a+z |w_i|\rvert)^{-1}$，最大值在零点置于区间中心时取得。另有 $\sum_i (b_i^*)^2\le C\sum_i d_i^2\le C\sum_i |w_i|d_i$。代入 (2) 即得。

特别在[一维补足 (3)](lastreport.md#隔离时出现的整段斜率)的区间上，(4) 右端不能趋零。若例如 $\|T^*\|_{\rm op}$ 在该段至多为 $l^{o(1)}$，则对任意固定 $0<\epsilon<1$，必须有
$$
                   \sum_{|w_i|\le l^{-1+\epsilon}}|w_i|^2
                                           \ge l^{-o(1)} .
$$
因为 $\sum |w_i|^2\le\|M\|$ 有界，其余位置至多贡献 $C l^{-\epsilon}\log(2+l)$。本页没有证明实际整条线段上角核平方的算子上界，(1) 也可只对该段作真实积分。
