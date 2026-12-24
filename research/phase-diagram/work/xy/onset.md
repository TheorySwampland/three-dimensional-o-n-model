# 从高温侧接近时的易轴有序曲线

研究推导，待复核。用[横向 Ward 余项](ward.md)的 XY 模型、自由态及记号。写 $a=u+t$，$\chi_0(\beta)=\tfrac12\sum_x G_\beta(x)$ 为各向同性零场的单分量磁化率，$M_\beta(h)=m(\beta,0,0,h)$。

## 正场中的比较

令 $\beta$ 任意趋近闭区间 $[\beta_\chi,\beta_c]$，允许从两端外侧接近。对 $a>0,h>0$ 且 $a+h\to0$，有
$$
 \boxed{\qquad
     \frac h m\le \frac h{M_\beta(h)}
                       \le\frac1{\chi_Y}=\frac h m+o(a).
      \qquad}                                                       \tag{1}
$$
确实取任意收敛子列 $\beta_n\to\beta_\infty$，在[纵向单源的证明](ward.md#纵向单源的局部律)中只需 $\beta_\infty$ 在该闭区间。第一侧是 Ginibre，第二侧是振幅 FKG 与原模型的横向 Ward 等式。具体地，增加 $u$ 或 $t$ 给振幅律乘的权随 $|X|$ 不减，$Y$ 的条件二点不变且随 $|X|$ 不增。

特别在整个 $a M_\beta(h)=O(h)$ 的参数窗中，
$$
           m/M_\beta(h)\longrightarrow1,\qquad
           h\chi_Y/M_\beta(h)\longrightarrow1 .                    \tag{2}
$$
若 $\beta<\beta_\chi$，也可先取 $h\downarrow0$。$M_\beta(h)/h\to\chi_0(\beta)$，下界只用固定盒，上界用[各向同性正场横向比较](../../../ising-to-o-n/work/lee/response.md#正场与分离源)及横向 Ward 等式。于是 $a\chi_0=O(1)$ 时，
$$
             \lim_{h\downarrow0}m/h\sim
                          \chi_Y(\beta,u,t,0+)\sim\chi_0(\beta)
                      \qquad(\beta\uparrow\beta_\chi).              \tag{3}
$$
这里 $m/h$ 随 $h$ 不增，可先在有限盒对每点用[共同谱表示](../../../ising-to-o-n/work/infrared/sharpness/charge-overlap.md#共同谱)的单点导数证明，所需实稳定性见[非均匀易轴场](../disorder/stable.md)，再送自由极限。也可先对盒平均用 Lee–Yang 的纯虚根展开，同向正场均值的盒平均与自由极限相同。仅用 (1) 也能分别得到上、下极限的等价。

## 有序起点

对单点易轴与纵向增键的任意固定比例 $\alpha\in[0,1]$，记
$$
       m_\alpha(\beta,a)=m(\beta,\alpha a,(1-\alpha)a,0+),
       \qquad a_c(\beta,\alpha)=\inf\{a>0:m_\alpha(\beta,a)>0\}.
$$
当 $\beta<\beta_\chi$ 且充分接近 $\beta_\chi$ 时，
$$
 \boxed{\qquad
       0<a_c(\beta,\alpha)\le C(\beta_\chi-\beta),\qquad
       \inf_{0\le\alpha\le1} a_c(\beta,\alpha)\chi_0(\beta)
                                  \longrightarrow\infty .
      \qquad}                                                       \tag{4}
$$
下界 $a_c>0$ 由[有限磁化率点的稳定性](../disorder/stable.md)得到。说明上界。用[纵横响应逐键比较](../axis/comparison.md#结论)，在有限自由盒把各向同性强度从 $\beta_\chi$ 降到 $\beta$，每单位下降同时增加 $C$ 单位的 $a$，令 $m(h)$ 非减。确实每条边的下降代价至多为相应的纵向增键导数，该导数由任一端点的单点易轴导数控制，度数有界，故所需 $C$ 与 $\alpha$ 无关。初始时可以先加入任意小的 $a'>0$，由[单向增键定理](../disorder/axis.md)已经有序。先取自由极限再令 $h\downarrow0$，即得 $a_c\le C(\beta_\chi-\beta)$。这一步不要求在 $a_c$ 处磁化非零。

若 $m_\alpha(\beta,a)>0$，在 (1) 中先沿 $h\downarrow0$ 取极限得
$$
                  \chi_0(\beta)^{-1}
                            \le \chi_Y(\beta,u,t,0+)^{-1}=o(a)
                 \qquad(\beta\uparrow\beta_\chi,\ a\to0).
$$
由统一上界及单调性取 $a=2a_c$ 即得 (4) 的末项。同理 $a_c\chi_Y(\beta,\alpha a_c,(1-\alpha)a_c,0+)\to\infty$，因为横向和随易轴系数下降。

## 用各向同性磁化标定场强

固定 $0<\lambda<1$。当 $\beta$ 属于闭温带、$a\to0$ 时，$m_\alpha(\beta,a)>0$ 且趋零。取 $h_\lambda$ 满足
$$
                   M_\beta(h_\lambda)=\lambda m_\alpha(\beta,a).
$$
存在性由原模型在正场的连续性及零场无磁化得到，且 $h_\lambda\to0$，可用孤点下界。由 (1) 有
$$
              h_\lambda=o(a\,m_\alpha(\beta,a)).
$$
事实上 (1) 首尾之差至少为 $(\lambda^{-1}-1)h_\lambda/m_\alpha(\beta,a)$。尚未确定 $a_c/(\beta_\chi-\beta)$ 是否趋零，(4) 与原模型的 $(\beta_\chi-\beta)\chi_0(\beta)\to\infty$ 相容。
