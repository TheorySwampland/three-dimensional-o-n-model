# 从零磁化端点向分支内部的加权估计

**研究推导，待复核。** 三维最近邻各向同性单位球面，固定有限 $N\ge3$。写 $m_x=m_*(x)$，$x$ 为逆温度，$Z=\{x:m_x=0\}$。零场体压强 $p$ 可微，置 $\mu=p''$ 为其非负分布导数测度。所有点取在正紧温区 $J$，需要时固定一个稍大的正紧区间 $J'$。只用[两种稀疏记录的终点估计](../anisotropy/combine.md)在各向同性轴上的版本。以下 $d>135/7$ 任取，常数可依赖 $d$。

## 在较大磁化处作支撑面

以 $[x,y]^*$ 表示两点间的无向闭区间。令
$$
       B_y(x)=p(x)-p(y)-p'(y)(x-y)
                  =\int_{[x,y]^*}|t-x|\,d\mu(t).
$$
则
$$
    \boxed{\begin{aligned}
      (m_y^6-m_x^6)_+^4 &\le C B_y(x),\\
                  x\in Z\quad&\Longrightarrow\quad
                    m_y^{d+1}\le C_d B_y(x).
    \end{aligned}}                                                   \tag{1}
$$
第二行只要求一个端点为零，另一端之间允许跨越任意多个有序与无序分支。

事实上，用联合压强在 $(y,0)$ 取向右磁化的支撑面，读取 $(x,h)$，即
$$
              h m_y\le P_x(h)+B_y(x),\qquad
              P_x(h)=p(x,h)-p(x).
$$
这条支撑面可先在 $(y,\epsilon)$ 取，送 $\epsilon\downarrow0$。温度斜率由零场平移不变态的能量唯一确定，见[分类的使用范围](../../input/README.md)。若 $b=m_y>a=m_x$，由[斜轴撤场式 (1)](../anisotropy/oblique.md)，
$$
        M_x(h)^{23/3}\le a^{23/3}+C h^{1/3},\qquad 0<h\le1 .
$$
取 $h=c(b-a)^3 b^{20}$，$c$ 充分小。因为 $((a+b)/2)^{23/3}-a^{23/3}\ge c'(b-a)b^{20/3}$，有 $P_x(h)\le h M_x(h)\le h(a+b)/2$。故
$$
         B_y(x)\ge c''(b-a)^4 b^{20}\ge c'''(b^6-a^6)^4 .
$$
若 $x\in Z$，直接以 $M_x(h)\le C_d h^{1/d}$ 和 $h=c_d b^d$ 代入，得到第二行。特别 $x\in Z$ 且 $\mu([x-r,x+r])=O_x(r)$ 时，$m_y=O_{x,d}(|y-x|^{2/(d+1)})$，温度幂可任取小于 $7/71$ 的正数。

## 全部有序分支上的和

对任意两两内部不交的区间 $[a_l,b_l]\subset J$ 有
$$
   \sum_l\frac{|m_{b_l}^6-m_{a_l}^6|^4}{b_l-a_l}
                         \le C\mu\big(\bigcup_l[a_l,b_l]\big).
                                                                    \tag{2}
$$
只需将 (1) 首行用于磁化较小端为 $x$ 的方向，并用 $\mu$ 无原子。由 Cauchy，$m^6$ 在 $J$ 上有有限二次变差，任一组区间上的平方增量和至多为 $C(\sum_l(b_l-a_l))^{1/2}\mu(\bigcup_l[a_l,b_l])^{1/2}$。

令 $\mathcal I$ 为两端都在 $J\cap Z$ 的所有有序分支，$b_I=\max_{y\in I}m_y$。则
$$
  \boxed{\qquad
      \sum_{I\in\mathcal I}
        \left(\frac{b_I^{d+1}}{|I|}
                +\int_I\frac{m_y^{d+1}}{\operatorname{dist}(y,Z)^2}\,dy\right)
                  \le C_d\,\mu\big(\bigcup_{I\in\mathcal I} I\big).
        \qquad}                                                    \tag{3}
$$
第一项在峰值位置用 (1) 即得。以 $I=(a,b)$ 左半段为例，写 $l=(b-a)/2$，则第二项在这半段上的上界除去常数为
$$
       \int_0^l\frac{dr}{r^2}\int_{[a,a+r]}(t-a)\,d\mu(t)
           = \int_{(a,a+l]}\left(1-\frac{t-a}{l}\right)d\mu(t).
$$
右半段从右端起算，得到同一估计。这里保留 $B_y(x)$ 中靠近零磁化端点的权，才没有对数损失。单侧端点的计算也可单独用于 $J$ 内的半开分支。由 (3) 再用 Cauchy，
$$
                   \sum_{I\in\mathcal I} b_I^p<\infty
                          \qquad(p>71/7).
$$

## 零点处的压强及温度尺度

有一致估计
$$
   \boxed{\quad x\in Z,\quad |y-x|\le r
     \quad\Longrightarrow\quad
      \mu([x-r,x+r])\le C_d r^{(d+3)/(5d+3)},\qquad
                       m_y\le C_d r^{6/(5d+3)} .
               \quad}                                               \tag{4}
$$
因此允许的两项温度幂分别逼近 $13/58$ 和 $7/116$。只需考虑小 $r$。在 $x\pm2r$ 两端用正场压强作上界，由[正场比热 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/arm/thermal.md)，
$$
    r\mu([x-r,x+r])
       \le p(x+2r)+p(x-2r)-2p(x)
       \le 2P_x(h)+C r^2 h^{-2/3}.
$$
令 $h=r^{6d/(5d+3)}$，即得首项。再用 (1) 得第二项。

相同的场强还给出整个小温度区间的估计。对任意固定 $A>0$，
$$
   \operatorname{dist}(y,Z)\le A h^{116/135}
        \quad\Longrightarrow\quad
         P_y(h)\le C_{d,A} h^{1+1/d}.
                                                                    \tag{5}
$$
确实 $116/135>5/6+1/(2d)$。取最近的 $x\in Z$，用[正场磁化的温度上界 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/arm/thermal.md#结论)，
$$
         \sqrt{M_y(h)}
               \le \sqrt{M_x(h)}+C h^{-5/6}|y-x|
               \le C_{d,A} h^{1/(2d)}.
$$
若只取 $\mu([x-r,x+r])\le H r$ 的零点 $x$ 附近，则 (5) 的距离条件可以放宽至 $|y-x|\le A h^{71/135}$，常数还依赖 $H$ 和这条密度界的适用半径。此时用联合凸性
$$
        2P_y(h)\le P_x(2h)+p(x)+p(2y-x)-2p(y)
                          \le C_d h^{1+1/d}+C H |y-x|^2 .
$$

## 去掉端点附近的负响应

沿用[真实最近邻负响应](budget.md)的 $\overline V$。若 $a$ 在某一有序分支中，$b<\infty$ 为该分支右端，则对每个固定 $A>0$ 都有
$$
      \liminf_{h\downarrow0}
       \frac{1}{\log(1/h)}
       \int_a^{b-A h^{116/135}}\overline V(y,h)\,dy
                           \ge\frac7{405}.                          \tag{6}
$$
这只需 $P_a(h)\ge h m_a$ 和 (5)，用[负部积分 (4)](budget.md#先用对数尺度排除重入)后令 $d\downarrow135/7$。若 $b$ 处的密度界成立，(6) 的 $116/135$ 也可换成 $71/135$。因 $a$ 是固定内点，一般情形的积分可等价地只留 $[a,b]$ 内离 $Z$ 至少 $A h^{116/135}$ 的部分。这些必要条件仍允许某一个有限右端存在。
