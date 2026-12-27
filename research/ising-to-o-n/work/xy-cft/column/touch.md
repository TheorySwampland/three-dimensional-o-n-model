# 任意外场的双路余项与两次末点访问

**有限图推导，待复核。** 用[逐次数磁矩阵](../aperture/gram.md)的 $V,U,H=V\setminus U,A,h,t,Z,K,f,\mu_i,\nu_j$ 和自环。$h$ 在 $U$ 上为零，在 $H$ 上任意。$f\ge0$ 支于 $U$。以下各式在原格上亦保持，尚未估到所需临界阶。重点是把该文 (8) 中额外走到外沿的那条路按最后一次权差展开，留下两条内路的末点和原图上一个只须单侧估计的余项。

## 单路余项

对削弱向量 $t\in[0,1]^V$，记 $t^\ell=\prod_x t_x^{\ell_x}$，向量乘积均为逐点乘。对整数次数 $\ell$ 用[单点降序积分测度](../aperture/gram.md)的乘积 $\rho_\ell$，即次数为零的坐标取一处的点质量，次数 $a\ge1$ 的坐标取 $(1-x)^{a-1}dx/(a-1)!$，区间 $[0,1]$。一条从 $v$ 出发、首次到达 $j\in H$ 的路径 $c$，键权 $a(c)$ 为沿途 $A$ 的乘积，$\ell(c)$ 计每个内点的出发次数，允许自环。定义
$$
       R_{vk}(t)=\sum_{j\in H}\sum_{c:v\to j}a(c)\,
            t^{\ell(c)}\int K_{kj}(t x)\,\rho_{\ell(c)}(dx).
                                                                    \tag{1}
$$
$v\in H$ 时只取零步，对应 $R_{vk}=K_{kv}$。此处 $R$ 是**未归一**的有号余项，不同于上游次数表 $R_j(n)$。对 $v,k\in U$，$R_{vk}/Z$ 恰为 $\sqrt{t_vt_k}\,E_t(s_v\cdot s_k)$ 减去[直接项](../aperture/gram.md#到达边界以前)，由径向方程逐步积分。具体地，当前点为 $i$ 时把 $K_{ik}$ 从第 $i$ 坐标零处积分到当前值，局部项为 $\delta_{ik}Z$，其余各邻点 $z$ 得到 $A_{iz}K_{zk}$。路径若到 $H$ 则保留当前核，所得积分恰为 (1)。若 $k\in H$，没有直接项。

令 $m_v(t)$ 为同一削弱图把 $H$ 全固定在第一轴正向时的磁化，$v\in H$ 时取一，写 $d_v(t)=\sqrt{t_v}\,m_v(t)$。则**无须绝对值**有
$$
      R_{vk}(t)\le Z(t)\,d_v(t)d_k(t).                              \tag{2}
$$
边权削弱到 $A_{ij}\sqrt{t_it_j}$，场为 $h_i\sqrt{t_i}$。当前点积由[全对齐比较](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)及 Ginibre 放到硬钉。直接项是非负加权的 $Z(ts)/Z(t)$，其中 $s$ 仅削弱内点；由[相位 Rayleigh](../../lee/phase/rayleigh.md)及 Ginibre，此比在硬钉时最小。若某个 $t_j=0$，可直接用正值的极限。故 $R/Z$ 不超过硬钉时的对应余项。后者在首次到达 $H$ 后留下的另一个磁端至多为 $d_k(t)$，走到 $H$ 的总质量是 $d_v(t)$，得 (2)。特别对 $v,k\in H$ 只是点积上界。若 $R$ 很负，不能以 (2) 控制其模。

## 精确式

令 $\mathcal E$ 为[直接项下界 (7)–(8)](../aperture/gram.md#到达边界以前)的交叠项。则有
$$
 \boxed{\begin{aligned}
 Z(\mathbf 1)\mathcal E
   &=\sum_{i\in U,\,k\in V} A_{ik}
       \iint R_{ik}(ts)\,\mu_i(dt)\mu_i(ds)\\
   &\quad+\sum_{i,z\in U,\,k,v\in V} A_{ik} A_{zv}
      \iint (1-t_z)(1-s_i)\,R_{vk}(ts)\,\mu_i(dt)\mu_z(ds).
 \end{aligned}}                                                     \tag{3}
$$
两项的系数都非负。第一项的两条路有同一末点 $i$，第二项的两条路各自访问另一条的末点；这里以 $f$ 为出发端。路测度 $\mu_i$ 不含 $Z$，具体为所有从 $f$ 出发到 $i$ 的路径之和，每条取起点 $f$、沿路 $A$ 之积及 $\rho_\ell$，$\ell$ 对内路计**包括末点**的各点出现次数。路径可多次经过 $i$，始终留在 $U$。在 (3) 中两条路的径向削弱合成同一个 $ts$，并未将配分因子拆为独立两份。

## 两次分路

对任意连续函数 $\phi$ 有
$$
 \begin{aligned}
      (1-s_i)\rho_\ell(ds)&=\ell_i \rho_{\ell+e_i}(ds),\\
       \int\phi(s)\rho_{a+b}(ds)
          &=\iint r^b\phi(r x)\rho_a(dr)\rho_b(dx).                 \tag{4}
 \end{aligned}
$$
第二式对 $\phi(s)=s^n$ 直接由
$\int s^n\rho_\ell(ds)=\prod_x n_x!/(n_x+\ell_x)!$ 相乘消去中间阶乘，再用多项式稠密性。第一式表示给一次 $i$ 访问作标记，额外加一次同点削弱；第二式允许在该访问处分成两段。涉及的路径和均绝对收敛。在固定图上按各点访问次数记 $l$ 步路的分母，至少有 $\lfloor l/|V|\rfloor!$；就算另付固定次数多项式、路径数和键权的指数增长，对 $l$ 仍可和。核 $K$ 在紧立方体上有界。

上游 (8) 右端对第一条路 $\mu_i(dt)$ 固定后，要算
$$
                 B_{ik}(t)=\sum_{j\in H}
                 \int (1-s_i)K_{kj}(ts)\nu_j(ds).
$$
$\nu_j$ 中的路由 $f$ 走到 $j\in H$。用 (4) 第一式给一次 $i$ 访问作标记，在标记处切成从 $f$ 到 $i$ 的内路和从 $i$ 到 $j$ 的出界路 $c$。标记点在两段各算一次，所以总次数正好增加 $e_i$。由第二式，
$$
 B_{ik}(t)=\int\mu_i(dr)\sum_{j\in H}\sum_{c:i\to j}
       a(c)\,r^{\ell(c)}
                   \int K_{kj}(tr x)\rho_{\ell(c)}(dx).             \tag{5}
$$
若把 $r^{\ell(c)}$ 换成 $(tr)^{\ell(c)}$，内和就是 $R_{ik}(tr)$。差额须保留，不能先按绝对值估计再用 (2)。

按 $c$ 的步序，对各步出发点 $z$ 展开
$$
          1=t^{\ell(c)}+\sum_{\text{步 }z\to v\text{ 在 }c}
                                  (1-t_z)t^{\ell(c_{\rm 后})},
                                                                    \tag{6}
$$
$c_{\rm 后}$ 从该步的到达点 $v$ 开始。代入 (5)，第一项已得。从第二项逐步读取 $c$ 的前段 $b$，它从 $i$ 到 $z$，包括 $z$ 的次数，故 $\ell(c)=\ell(b)+\ell(c_{\rm 后})$。按 (4) 第二式再分开前后两段。若 $y$ 是前段的剩余径向因子，则后段的权有 $(try)^{\ell(c_{\rm 后})}$，连同核恰能用 (1)。因此第二项为
$$
   \sum_{z\in U,v\in V}(1-t_z)A_{zv}
      \int \mu_i(dr)\sum_{b:i\to z} a(b)\,r^{\ell(b)}
                      \int R_{vk}(try)\rho_{\ell(b)}(dy).
$$
最后用 (4) 合回 $\mu_i$ 的路和 $b$，两段的连接点 $i$ 在原路上可作任一次标记，且额外记了一次削弱，故合回的测度恰为 $(1-s_i)\mu_z(ds)$。这给
$$
   B_{ik}(t)=\int R_{ik}(ts)\mu_i(ds)
             +\sum_{z,v}(1-t_z) A_{zv}\int(1-s_i)R_{vk}(ts)\mu_z(ds).
$$
乘 $A_{ik}\mu_i(dt)$ 并求和即为 (3)。

## 非负的充分条件

令 $b_i(q)=\sum_{k\in V} A_{ik}d_k(q)$，$W(q)=Z(q)/Z(\mathbf1)$。由 (2)–(3)，有
$$
 \begin{aligned}
 \mathcal E
  &\le \sum_i\iint W(ts)d_i(ts)b_i(ts)\,\mu_i(dt)\mu_i(ds)\\
  &\quad+\sum_{i,z}\iint W(ts)(1-t_z)(1-s_i)b_i(ts)b_z(ts)
                                                  \,\mu_i(dt)\mu_z(ds).
                                                                    \tag{7}
 \end{aligned}
$$
若 $f$ 取[小盒磁窗](test.md)，$\operatorname{dist}(\operatorname{supp} f,H)\ge K R$，上游 (7)、(9) 表明只须 (7) 右侧为 $o_K(1)$，或相对大的直接项保留上游 (7) 分式所许的余量，即可下估磁二次矩。此处 $K$ 为距离比，核 $K_{ij}$ 始终带下标。$W$ 是实际任意外角的配分比，(7) 仍未消去它在两条路重叠下的放大，也未证明所求阶。若另有迹象表明负的 $R$ 本身很大，(3) 允许保留这种抵偿。
