# 在二荷时间上指数为 $9/8$ 时收紧磁增长的两端

**研究推导，待复核。** 固定有限整数 $N\ge3$，三维最近邻零场铁磁单位球面，在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的偶周期热力学极限。记 $X_R$ 为复二点的盒和，$b_R$ 为轴向二荷二点的平方根。无需 W。用[首碰的原界](collision.md)、[前段换色](relay.md)和[同档五次插值](splitnorm.md)得到
$$
 \boxed{\quad p:=\limsup_R\log_R(R^3b_R)=9/8
       \ \Longrightarrow\
       \frac{45}{41}\le \liminf_R\log_R X_R
                       \le x:=\limsup_R\log_R X_R
                         < \frac{2283}{2000} .\quad}                \tag{1}
$$
三、四分量已有[两端同幂](row.md)，以下只须处理 $N\ge5$。下端的改进仅用旧价格与盒和单调，上端才用两次首碰位置。

## 下端用盒和单调

用[首碰价格 (3)–(4)](collision.md#首碰尺度的直线界)的记号。以 $\lambda\log D$ 为对数单位，$\lambda=15/8$，取
$$
 R=D^{t+o(1)},\quad r=D^{s+o(1)},\quad
 a_R=D^{-\lambda v+o(1)},\quad a_r=D^{-\lambda m+o(1)},
        \quad\theta_r=D^{-\lambda h+o(1)} .
$$
价格差 $P$ 是上界所给 $M_2$ 的衰减幂减去必要的 $J=(t+5s)/\lambda$，在 $s<t$ 使用。应在同一份 $M_1$ 的各项估计中始终保留同一个主档，$M_2\le M_1^{3/4}M_5^{1/4}$。若所有可能的主档都得 $P>0$，即与热项正底矛盾。

设下指数小于 $45/41$。在[最快衰减的合格磁窗](border.md#选一列磁盒)取 $D=R$，则 $t=1,\ v=1+\zeta$，$\zeta>3/205$。$s\ge t$ 已由[远壳](scale.md#磁窗与第二点相遇)排除。令 $\Delta=1-s$。由 $X_r\le X_R$ 有
$$
                m-s\ge\zeta-3\Delta/5 .
$$
[首碰价格 (4)](collision.md#首碰尺度的直线界)给 $P\ge V$，其中 $V=t/20-3s/50+7(v-t)/12$。当 $m>s$，同文 (3) 还给 $P\ge V+(m-s)/6$，远首碰项中 $m$ 的系数 $139/60$ 也足够。因此
$$
      P\ge -1/100+3\Delta/50+7\zeta/12
                           +(\zeta-3\Delta/5)_+/6
         \ge -1/100+41\zeta/60>0 .
$$
中间的最小值取在 $\Delta=5\zeta/3$，证得下端。

## 上端剩下的尺度

反设 $x\ge2283/2000$。由[原界 (1)](collision.md)，
$$
            0.0088\le \delta=(x-9/8)/\lambda<1/100 .
$$
取 $a_D=D^{-\lambda(1-\delta)+o(1)}$ 的一列。从 $D^{t_0}$ 向上选[首个合格磁窗](scale.md#选择磁窗)，其中
$$
            t_0=1.3125+16(\delta-0.0088).
$$
本页有限小数取精确值。有
$$
 t\ge t_0,\quad
 v-t=-t_0\delta+(t-t_0)/2+\sigma,\quad\sigma\ge0,\quad
 m\ge(1-\delta)s .
$$
由 $\theta_l\lesssim_*\theta_D\lesssim_*D^{-\lambda\delta}$ 于 $l\ge D$，得到[两次取样 (1)](quadruple.md#尺度与结论)所需的输入。$s\ge t$ 仍由[远壳 (8)](scale.md#磁窗与第二点相遇)排除。取 $s<t$。

把 $M_1$ 按首碰点 $k$ 至 $i,j$ 的距离取二进档，三点最短边、最长边下截一后分别记作 $D^{u+o(1)},D^{d+o(1)}$。可以预先舍去任给负幂的出盒量，所剩档数为对数的固定次幂。按原热项下界取一个方向、点对和主档，故该档必须允许 $P\le0$。有 $u\le s\le d$，且 $u=s$ 或 $s=d$。

若 $u\le1$，[原上指数的 (6)](collision.md#磁上指数)给
$$
        P\ge t_0/20-3(1-15\delta/7)/50-7t_0\delta/12>0 .
$$
末式作为 $\delta$ 的凹二次式在 $0.0088,0.01$ 都为正。故 $u>1$。

记
$$
     g=-t_0/100+(12/5-3t_0/4)\delta .
$$
保留[原有价格 (3)](collision.md#首碰尺度的直线界)的各项就有
$$
  P\ge g+0.27(t-t_0)+0.06(t-s)+0.31(s-u)
                       +0.45(d-s)+7\sigma/12 .                    \tag{2}
$$
确实近首碰时 $h_u\ge\delta$，用 $s-m\le\delta s$，$t-t_0$ 的系数至少 $7/24-1/100-\delta/6$。远首碰时 $u=s$，原有下界为 $V+(67/30)h$，$h\ge\delta$，在 $t=t_0,s=t$ 处比 $g$ 多 $(t_0-1)\delta/6$。此时[固定窗标签的插值](collision.md#同一窗标签插值)在距离 $D^{d+o(1)}$ 档给的因子是 $D^{(3-11\lambda/5)d+o(1)}$，在求和到 $r$ 前保留这一档，故还可加 $(3/4)(11/5-3/\lambda)(d-s)=0.45(d-s)$。

由 $g\ge-0.000668$ 及 $P\le0$，得到
$$
   t-t_0<0.0025,\quad t-s<0.012,\quad s-u<0.0022,\quad
                     d-s<0.0015,\qquad \sigma<0.0012 .
$$
特别 $1.30\le t\le1.34,\ 1.27\le v\le1.34,\ 1.29\le u\le t$。

## 加入四处标记的价格

令 $H$ 为该档最短边的二进下端。所用 $k$ 可由 $D^{3(d-s)+o(1)}$ 座 $H$ 级胞覆盖。确实当 $u<s$ 时只在 $i,j$ 之一的 $O(H)$ 邻域中，否则 $u=s$。按[同档五次 (2)](splitnorm.md#首碰的价格)，并用
$$
         \mathcal I1\lesssim_* a_r^3\theta_r^4
                         \lesssim_* D^{-\lambda(3s+\delta)} .
$$
所以该档 $M_1$ 的价格至少为
$$
       \frac45(3s+\delta)+\frac v{10}+\frac{111}{100\lambda}u
                  +\frac{53}{100}\delta-\frac3\lambda(d-s) .
$$
[五次的原界 (2)](collision.md#同一窗标签插值)给 $M_5$ 的价格至少为 $5v/6+8s/3+7\delta/3$。按 $3/4,1/4$ 合并再减 $J$，得
$$
 \begin{aligned}
   P&\ge 0.244s-0.25t+\tfrac{17}{60}(v-t)
                   +\tfrac{1897}{1200}\delta-0.444(s-u)-1.2(d-s)\\
    &\ge b-0.244(t-s)-0.444(s-u)-1.2(d-s),\\
   b&=-0.006t_0+\left(\tfrac{1897}{1200}-\tfrac{17}{60}t_0\right)\delta .
 \end{aligned}                                                       \tag{3}
$$
这里 (2)、(3) 分别给同一价格差的两个下界。将 (2) 乘 $4.1$ 后加 (3)，所有距离差的系数非负。又 $4.1g+b$ 在参数区间为凹二次式，在 $\delta=0.0088,0.01$ 处分别大于 $0.00002,0.005$。故 $P>0$，矛盾。

(1) 仍允许上下指数分开。主要损失在[两次取样的近对](quadruple.md#两枚首碰位置相近)，以及两个被动窗标签合并时仍允许窗内配对。
