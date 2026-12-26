# 逐边按近处标记数计费的全配对指数界

**研究推导，待复核。** [固定配对的磁边界](neighbor.md#给定一份配对)用一份线性排序把距离嵌入零向量参数，其常数依赖总阶数。以下按每条边在当地见到的磁腿数计费，允许同时对全部配对求和。只用两点上界和磁源无零性，不需要 W 或纪录。

## 标记密度和边权

固定 $N\ge3$。用有限零场铁磁单位球面图，在 $\mathbb Z^3$ 标出的 $2m$ 枚有编号的磁腿可有重复位置。设 $m\ge1$，
$$
        d_{ij}=1\vee|x_i-x_j|_\infty,\qquad
        G(x_i,x_j)=\langle z_{x_i}\bar z_{x_j}\rangle
                   \le C_0 d_{ij}^{-\lambda},
        \qquad 0<\lambda\le2,\quad z=s^1+\mathrm i s^2 .
$$
$M_\pi$ 为[实际时间](../traceaxis/active.md#普通链的绝对时间)共用一张表、按 $\pi$ 配成 $m$ 条指定普通桥的未归一质量。定义
$$
    K_i(r)=\sum_{k=1}^{2m}\min\{1,(r/d_{ik})^\lambda\},\qquad
    H_{ij}=\min\{K_i(d_{ij}),K_j(d_{ij})\},\qquad
    h_{ij}=2^{\lceil\log_2 H_{ij}\rceil}.
$$
因 $i=j$ 时也令 $d_{ii}=1$，$H_{ij}\ge1$。在 $h=1,2,4,\ldots$ 上取任意概率权 $p_h$。有
$$
       \boxed{\quad
       \sum_\pi M_\pi\prod_{ij\in\pi}
                     \frac{p_{h_{ij}}d_{ij}^\lambda}{h_{ij}}
                    \le C^m .
              \quad}                                                  \tag{1}
$$
$C$ 只依赖 $C_0,\lambda$ 及规范，不依赖 $m$、位置和 $p$。取 $p_{2^l}\propto(1+l)^{-1-\epsilon}$，便可把乘积中的分母改成 $H_{ij}(1+\log H_{ij})^{1+\epsilon}$，分子只留 $d_{ij}^\lambda$，$C$ 可依赖 $\epsilon>0$。也可对一类配对先固定各档的边数 $m_h$，取 $p_h=m_h/m$，则去掉全部 $p$ 只需多付
$$
                       \prod_{m_h>0}(m/m_h)^{m_h}.
$$
若只涉及固定个数的档，仍为指数常数。举例说，若所有要计的边都有 $H_{ij}\le C_1$，则这些配对的 $M_\pi\prod_{ij\in\pi}d_{ij}^\lambda$ 之和至多 $C_{C_1}^m$。允许其它配对有许多不满足条件的边。

在三维最近邻零场模型的[偶周期磁化率端点](../../continuity/endpoint.md)和[周期极限态](../../continuity/sphere.md)，若普通盒和 $X_R=\sum_{v\in Q_R}G(0,v)$ 满足 $X_R\lesssim R^{3-\lambda}$，则由[轴值比较](../../large-charge/tensorhardy.md#轴值和与盒内和)可对任意有限表使用 (1)。对每份表先取充分大偶周期图，上极限取在整个配对和上。

## 每档的半径

写 $D=\max d_{ij}$，设
$$
            r_i(h)=\max\{0\le r\le D:K_i(r)\le h\}.
$$
则 $K_i(r_i(h))\le h$ 且
$$
             |r_i(h)-r_j(h)|\le d_{ij}.
$$
确实 $K_j(r+d_{ij})\ge K_i(r)$，因为 $d_{jk}\le d_{ik}+d_{ij}$，对 $d_{ik}\le r$ 及 $d_{ik}>r$ 各自比较即得。若 $r<r_j(h)-d_{ij}$，则 $K_i(r)\le h$，交换 $i,j$ 即得结论。

下文构造每一档上的中心实高斯变量 $Y_i(h)$，不同档相互独立。固定一档省去 $h$，所需性质为
$$
 \begin{aligned}
    \mathbb E Y_i^2 &\lesssim r_i^\lambda,\\
    \mathbb E(Y_i-Y_j)^2 &\lesssim d_{ij}^\lambda,\\
    \mathbb E(Y_i-Y_j)^2 &\gtrsim d_{ij}^\lambda
            \quad(i\ne j,\ \max(r_i,r_j)\ge d_{ij}).
 \end{aligned}                                                       \tag{2}
$$
前两项给
$$
      \sum_{i,j} d_{ij}^{-\lambda}\mathbb E(Y_i-Y_j)^2
                \lesssim\sum_i K_i(r_i)\le 2mh .                     \tag{3}
$$

令 $\phi(u)=\min(1,(2u-1)_+)$。对 $0<\lambda<2$ 取 $\psi=\phi$，对 $\lambda=2$ 取 $\psi(u)=\phi(2u)\min(1,(2-u)_+)$。使用相互独立的标准正态变量 $Z_i$ 及 $U_{s,k},V_{s,k}$，其中 $s\ge1$ 取二进数，$1\le k\le3$。置
$$
 Y_i=\phi(r_i)Z_i+\sum_{s,k}s^{\lambda/2}\psi(r_i/s)
     \left[U_{s,k}\cos(x_{i,k}/s)+V_{s,k}\sin(x_{i,k}/s)\right].
$$
仅 $s\le4r_i$ 可能有贡献，方差至多 $C r_i^\lambda$。给定 $i,j$，每档 $s$ 在差值中的二阶矩至多为
$C s^\lambda\min(1,d_{ij}/s)^2$，用了 $r_i$ 的 Lipschitz 界。若 $\lambda<2$，对 $s$ 求和得到第二行。若 $\lambda=2$，每点至多有固定个活动档，同样成立。

为证末项，假定 $r_i\ge d_{ij}$。若两点位置相同，两枚独立的 $Z$ 中至少一枚系数为一。否则在一个坐标有 $|x_{i,k}-x_{j,k}|=d_{ij}$。$\lambda<2$ 时取 $s\le d_{ij}<2s$，$\psi(r_i/s)=1$。把这对正弦余弦系数向垂直于第 $j$ 点相位向量的方向投影，所得差的模为 $s^{\lambda/2}|\sin(d_{ij}/s)|\gtrsim d_{ij}^{\lambda/2}$。$\lambda=2$ 时取 $r_i\le s<2r_i$，仍有 $\psi(r_i/s)=1$，且 $s|\sin(d_{ij}/s)|\gtrsim d_{ij}$。由独立性得 (2)。

## 磁源

取 $h\le2^{\lceil\log_2(2m)\rceil}$ 的各档，写
$$
            t_i=\sum_h\sqrt{p_h/h}\,Y_i(h).
$$
由 (3) 及独立性有 $\sum_{ij}d_{ij}^{-\lambda}\mathbb E(t_i-t_j)^2\lesssim m$。另一方面，对 $h=h_{ij}$ 有 $\max(r_i(h),r_j(h))\ge d_{ij}$，由 (2) 及标准正态的对数矩，
$$
     \mathbb E\log(t_i-t_j)^2
          \ge\log\left(\frac{p_{h_{ij}}d_{ij}^\lambda}{h_{ij}}\right)-C .
                                                                    \tag{4}
$$
先取档权严格正，末尾按连续性允许零。

对 $v(t)=(1+t^2,\mathrm i(1-t^2),2\mathrm i t,0,\ldots)$ 有 $v(t_i)^{\mathsf T}v(t_j)=2(t_i-t_j)^2$。设 $F=\sum_i v(t_i)\cdot s_{x_i}$。在每份实参数下，[同一纵轴的磁源估计](../symmetric/exponential.md#给每种访问次序自己的边权)给
$$
         \sum_\pi M_\pi\prod_{ij\in\pi}(t_i-t_j)^2
            \le\langle e^F\rangle\le\exp(\langle F^2\rangle/2).
$$
确实 $v(t)$ 的实部在同一轴且模长等于横向虚部的模。所有收缩非负，展开指数时只取每个编号恰出现一次的部分，恰抵消阶乘。每条桥用普通平面规范时系数是端向量内积的一半。取对数后在辅助高斯变量上求平均，右侧至多为 $C m$。左侧对各个 $\log(t_i-t_j)^2$ 是指数和的对数，故由凸性及 (4) 即得 (1)。总配对质量为零时结论直接成立。

在 (1) 还可加固定个数 $l$ 的非负窗腿，$m$ 仍指总桥数。每根窗 $w$ 满足 $\max_i G(w,x_i)\le a_w$，$a_w>0$。只计无窗窗边的配对，窗边的对应因子改为 $1/a_w$，$K_i$ 只用格点腿求和，常数可依赖 $l$。给每根窗加方向 $(1,-\mathrm i,0,\ldots)/a_w$ 即可，任意两窗的收缩为零，格点窗收缩为 $2/a_w$，二次项至多增加 $C l m$。格点腿数少于二时只需普通两点估计。
