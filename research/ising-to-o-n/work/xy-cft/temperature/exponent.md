# 全格距选择后的临界指数

**研究推导，待复核。** 本页是[磁场唯一性 X1462](../uniqueness.md)的推论，不作为其输入。三维零场最近邻自由 XY 在 $\beta_\chi$ 的唯一归一磁场记为 $Q$，磁维数和首磁单态能量记为 $\Delta,e$。取点积单位，
$$
 v_n^2=X_n/n^3,\quad T_n=n^3p_n,\quad B_n=n^3v_n,\quad
                  y=3-e,\qquad y_h=3-\Delta ,
$$
$X_n$ 为临界格盒内点积和，$p_n$ 见[真实最近邻热键](unit.md)。用正实数 $\tau=\beta_\chi-\beta$ 从高温侧趋零。$\xi=1/m(\beta)$ 是轴向指数相关长度，$\chi(\beta)$ 是点积磁化率，$\alpha_\beta$ 是原格热力学李杨边。$M_{\rm mag}(h)$ 是临界齐次正外场的单色磁化。

## 指数表

表中幂次是正规变化指数，允许慢变因子。即把自变量乘固定 $\lambda>0$，量之比趋于 $\lambda$ 的该次幂。

| 量 | 极限 | 幂次 |
|---|---|---|
| $G(ne_1)$ | $n\to\infty$ | $-2\Delta=-(1+\eta_{\rm mag})$ |
| 临界平行键的横向协方差 $p_n^2$ | $n\to\infty$ | $-2e$ |
| $\xi(\beta_\chi-\tau)$ | $\tau\downarrow0$ | $-\nu=-1/y$ |
| $\chi(\beta_\chi-\tau)$ | $\tau\downarrow0$ | $-\gamma_{\rm mag}=-(3-2\Delta)/y$ |
| $\alpha_{\beta_\chi-\tau}$ | $\tau\downarrow0$ | $y_h/y$ |
| $M_{\rm mag}(h)$ | $h\downarrow0$ | $1/\delta=\Delta/y_h$ |

特别，$\gamma_{\rm mag}=(2-\eta_{\rm mag})\nu>1$，$3<\delta<5$，$0<\eta_{\rm mag}<1/2$。用的是[谱界](crossing.md) $1/2<\Delta<3/4$ 和 $2\Delta<e<\min(4\Delta,11/4)$。这里的 $\gamma_{\rm mag}$ 与[多簇幂](../risk/bands.md)的 $\gamma$ 无关。

## 热侧取整和极限系数

由全列二点、[标度换元](../normalization.md#标度和指数)和最近邻热键，$G(ne_1)/v_n^2$ 收敛到有限正数，
$$
    \frac{v_{\lfloor\lambda n\rfloor}}{v_n}\to\lambda^{-\Delta},
         \qquad \frac{p_{\lfloor\lambda n\rfloor}}{p_n}\to\lambda^{-e}
$$
在正紧区间一致。因此 $T_n,B_n$ 趋于无穷且各自相邻比趋一。取 $n=n(\tau)$ 为 $T_n\ge1/\tau$ 的最小下标，则 $n\to\infty,\ \tau T_n\to1$。无需 $T_n$ 先有单调性。事实上对每个小的 $\epsilon>0$，二进逐步比较再填入 $[1,2]$ 给 $k\ge l$ 时
$$
           c_\epsilon (k/l)^{y-\epsilon}
            \le T_k/T_l\le C_\epsilon (k/l)^{y+\epsilon}.
$$
故 $n(\lambda\tau)/n(\tau)$ 在正紧区间，每一聚值 $u$ 满足 $u^y=1/\lambda$。对 $B_n$ 同理。

由[移动质量](../dose/mass.md)、[严格正质量](../uniqueness.md#真质量不能在热单位下消失)及[磁增压和李杨边](../dose/pressure.md#原格端点)，在上述 $n(\tau)$ 有
$$
     n\,m(\beta_\chi-\tau)\to M,\qquad
     \frac{\chi(\beta_\chi-\tau)}{X_n}\to\chi_1,\qquad
     B_n\alpha_{\beta_\chi-\tau}\to\mathcal A_1 .
$$
三个常数均有限严格正。于是得表中的热侧幂次，并有 $\tau T_{\lfloor\xi\rfloor}\to M^{-y}$。若再用[真实质量的单侧斜率](../dose/slope.md)，两侧都满足
$$
                 -\tau m'_\pm(\beta_\chi-\tau)/m(\beta_\chi-\tau)
                             \longrightarrow\nu .
$$
这里每次取导固定原格下标，$n(\tau)$ 只在导数公式中选评价点。

## 临界等温线

记 $\Psi_{n,0}(H)$ 为格点场强 $H/B_n$ 给出的临界压强增量乘 $n^3$。按[磁增压](../dose/pressure.md#先取体积和先取格距)，实紧区间上一致有
$$
           \Psi_{n,0}(H)\to\Psi_0(1)|H|^{3/y_h},
                             \qquad 0<\Psi_0(1)<\infty .
$$
取 $n=n_h$ 为 $h B_n\ge1$ 的最小下标。$hB_n\to1$。由凸性，在 $h B_n$ 处任一单侧导数夹在两条固定短割线之间。先送 $h$ 再缩割线即得
$$
             \frac{M_{\rm mag}(h)}{v_{n_h}}
                       \longrightarrow(3/y_h)\Psi_0(1).
$$
用 $n_{\lambda h}/n_h\to\lambda^{-1/y_h}$ 证得最后一行。

## 二阶矩与指数长度的严格比值

另记
$$
       \xi_{\rm 2nd}^2(\beta)
          =\frac{\sum_x |x|_2^2 G_\beta(x)}{6\sum_x G_\beta(x)}
$$
为二阶矩相关长度的平方，$G_1$ 为点积盒单位的剂量一磁核。对所有固定 $k\ge0$，
$$
     \frac{\sum_x |x|_2^k G_{\beta_\chi-\tau}(x)}{n(\tau)^k X_{n(\tau)}}
           \longrightarrow\int_{\mathbb R^3}|z|_2^k G_1(z)\,dz .
$$
定距收敛用[移动热律](../dose/whole.md)。小球由补边至临界及普通盒和下幂控制，$|x|_\infty\ge n$ 时以最长坐标和正转移上盖
$G_\beta(x)\le C v_n^2\exp[-c(|x|_\infty/n-1)]$。故可按环带求和。于是
$$
       \lim_{\tau\downarrow0}\frac{\xi_{\rm 2nd}^2}{\xi^2}
              = M^2 \frac{\int |z|^2 G_1(z)\,dz}{6\int G_1(z)\,dz}
              \quad\in(0,1).
$$

严格上界可由[轴谱转为质量谱](../../non-gaussianity/spectrum/rank.md#从格点轴谱到质量谱)直接看出。此处每行可和，下标 $n(\tau)$ 处的当温普通盒和与 $X_n$ 可比（固定环上有正极限，反向用增边）。极限欧氏旋转不变，无原点接触。写
$$
              G_1(z)=\int_{[M,\infty)}
                     \frac{e^{-u|z|}}{4\pi |z|}\,d\rho(u) .
$$
核中最小质量是支撑下端，等于轴向衰减率 $M$。逐个球壳积分，长度平方比的极限等于
$$
          M^2\,\frac{\int u^{-4}\,d\rho(u)}{\int u^{-2}\,d\rho(u)}.
$$
它至多为一，等号要求谱集中在 $M$。但 $r^{2\Delta}G_1(r)=G_{r^y}(1)\to G_0(1)>0$，而单质量时因 $2\Delta>1$ 左侧趋零。这也迫使该谱在高质量端无界。未由此证明真实最低质量处有原子，亦未给出任何临界指数的数值。
