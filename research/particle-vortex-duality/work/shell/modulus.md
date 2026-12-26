# 球面一荷磁迹取模不改变平均能量的最优常数

**条件定理，研究推导待复核。** 采用[球面二次型](potential.md)的假设和一荷常数，$h=\Delta=L_1$，$\rho=3/(3-h)$。$M=M_1=\int Z\,d\omega$ 是单位球面概率平均，在真磁芽上取乘法算子。则
$$
    \boxed{\quad
       \sup_{\|v\|=1,\ \mathcal E(v)\le E} E_{\rm vac}(|v|^2 |M|)
                       \sim C_1^* E^{h/3}.
           \quad}                                                  \tag{1}
$$
于是 $P_m=\mathbf1_{\{Q=m\}}$，$E_D(E)=\mathbf1_{\{D\le E\}}$ 时，
$$
 \begin{gathered}
     \boxed{\quad
       \|E_D(E) P_{m+1} M P_m E_D(E)\|
                  =(C_1^*+o(1)) E^{h/3}
                         \quad (|m|=o(E^{2/3})).
     \quad}                                                        \tag{2}\\
         f_j\le(C_1^*+o(1)) L_j^{h/3}.
                                                                    \tag{3}
 \end{gathered}
$$
(2) 的上界对所有 $m$ 一致，等价的全压缩范数有同一渐近常数。下界允许同时限制两端都是标量。故在[由数值半径得到的上界 (2)](potential.md)中，一荷的因子二可以删去。未断言 (3) 的基态三点逐项逼近右端。

## 一列等距球面源

令 $\lambda\to\infty$，$r=(\lambda/(4\pi))^{-1/(3-h)}$，取步长 $d=d(\lambda)$ 满足
$$
                d/r\longrightarrow0,\qquad d/r^3\longrightarrow\infty .
$$
例如可取 $d=r^2$。在时刻 $u$ 写 $M(u)=\int Z_c(u,\omega)\,d\omega$。先证
$$
   \limsup_{\lambda\to\infty}\limsup_{N\to\infty}
      \frac1{Nd\lambda^\rho}
             \log E_{\rm vac}\exp\left\{\lambda d
                                \sum_{i=1}^N\Re M(id)\right\}
                           \le A_1 .                                \tag{4}
$$
任意固定的正倍数 $b\lambda$ 代入分子时右边乘 $b^\rho$。这一步需要在能量尺度上把离散时间压强与体压强对齐。仅以固定场强先令步长趋零不足以用于后面取模。

先看长度不超过一的段，允许任意起始偏移。按平移和正源 Ginibre，可移入 $[0,1]$ 并补齐该间隔中的等距层。换回欧氏图后 $1\le|x|\le e$，一次积分的源测度为
$$
        \frac{b\lambda d}{4\pi}
             \sum_{t_i} e^{(h-2)t_i}\,
                      d\mathcal H^2\big|_{\{|x|=e^{t_i}\}} .
$$
取固定 $0<\epsilon<1/4$ 和 $R\ge1$，用边长 $Rr$ 的立方网格，作一次共同均匀平移。每盒保留中心边长 $(1-\epsilon)Rr$ 的小盒，源乘 $p^{-1}$，$p=(1-\epsilon)^3$。逐点的平均源不变。对数配分为源的凸函数，故可用平移后对数配分的平均从上控制。此步可在原来各层的光滑薄体逼近上用 Jensen，或用磁迹的二点积分作二阶空间中的平均。

保留小盒的对数配分可以逐盒相加，每盒另付 $C_\epsilon$。确实其它盒与它至少相距 $\epsilon Rr$，按[固定间隙内的全正比较](bulk.md#强场的局部常数)及固定比例分片即可。此费用只读相对间距。对每个固定的 $\lambda,d$，可先取与各小盒支撑有任意小余量的薄体近似，相应费用不变，送到磁迹用 $h<1$ 和普通 Wick。

以盒心 $x_0$ 作 $x=x_0+r z$，在整个放大后的固定小盒上重写源，磁腿另乘尺度 $r^{-h}$。除边界截断外，源测度弱趋于
$$
                       (b/p)|x_0|^{h-3}\,dz .
$$
确实原图相邻球面的径向间距在放大后为 $(d/r)|x_0|(1+o(1))$，每层权为 $(b/p)(d/r)|x_0|^{h-2}(1+o(1))$，这是球坐标的 Riemann 和。对穿过大环带边缘的盒可先把球面列延长到覆盖整个盒，只增大读数。弱逼近可沿任意盒心和偏移的收敛列使用。放大后半径 $a\le1$ 球的质量至多 $C_{R,\epsilon,b}(a^3+(d/r)a^2)$，因为单层给 $O((d/r)a^2)$，相遇层数至多 $C(1+ar/d)$。故磁二点距离幂 $2h<2$ 在这些测度的乘积下统一可积，普通 Wick 也给指数矩。于是每盒的对数配分上界为
$$
             a_1 (b/p)^\rho |x_0|^{-3}\,p R^3+o(1).
$$
这里用[单个常向立方的上确界](bulk.md#强场的局部常数)，不需对小盒再取大场极限。

对所有相遇盒求和，用 $r^{-3}=(\lambda/(4\pi))^\rho$ 及
$\int_{1\le |x|\le e}|x|^{-3}dx=4\pi$，除以 $\lambda^\rho$ 的上极限至多
$$
                    A_1 b^\rho p^{1-\rho}+C_\epsilon' R^{-3}.
$$
先令 $R\to\infty$ 再令 $\epsilon\downarrow0$，得单位段上盖 $A_1 b^\rho$。

对任意长列，可用同一均匀平移法把实轴每个单位段中间留 $1-\epsilon$，源乘 $(1-\epsilon)^{-1}$。不同保留段有固定柱隙，按[无限柱](bulk.md#无限柱)的分片各付 $C_\epsilon$ 即可相加。每份都可补齐为长度一，因已有统一上盖。先令 $N\to\infty$，再送 $\lambda\to\infty$ 和 $\epsilon\downarrow0$ 即得 (4)。

## 逐层取模

给 $\epsilon>0$，选圆周上一张有限网使
$$
                |z|\le(1+\epsilon)\max_\nu\Re(e^{i\theta_\nu}z).
$$
把指数的最大值用和放大，在每一层分别选相位。任意相位表的联合配分至多为全同相位配分，因为展开正负磁腿后，各个普通核均非负。故 (4) 分子将每层 $\Re M(id)$ 换成 $|M(id)|$，右边只需乘 $(1+\epsilon)^\rho$，另付的网格数对数除以 $d\lambda^\rho$ 趋零。送 $\epsilon\downarrow0$，上盖仍为 $A_1$。

## 由单步算子控制切面乘法

写 $V=\min(|M|,K)$，$K$ 任意有限。取正自伴算子
$$
                    T=e^{-dD/2}e^{\lambda d V}e^{-dD/2}.
$$
按[球面芽分隔与反射幂](potential.md#实源转移)，$\|T\|$ 至多为上节长列取模配分的 $N$ 次根上极限。确实先对有界端向量，$T^N$ 就是相隔 $d$ 的同一切面乘法与两端半段热转移。末端只损失两个上确界，反射加倍或谱定理去掉它们即可。因此
$$
               d^{-1}\log\|T\|\le(A_1+o(1))\lambda^\rho
$$
对 $K$ 一致。

为消去有限步长，对有限能量单位态 $v$ 考虑条带 $0<\Re z<1$ 上的
$$
                  F(z)=(v,e^{-zdD/2}e^{z\lambda d V/2}v).
$$
左边界模至多一，右边界模至多 $\|T\|^{1/2}$，因为两个虚时因子分居整个乘积的两侧且均幺正。由三线定理，取实 $z\downarrow0$ 的右导数，得到
$$
             \lambda E_{\rm vac}(|v|^2V)-\mathcal E(v)
                              \le d^{-1}\log\|T\| .
$$
取导只需 $\mathcal E(v)<\infty$，先将有界的第二因子展开到一次，第一因子的对角导数由谱定理给出。让 $K\to\infty$，再按[平均能量的最优选参](potential.md#最优幂次与荷段)取 $\lambda$，即得 (1) 上界。下界用 $|\mathfrak m_1[v]|\le E_{\rm vac}(|v|^2|M|)$ 及该文 (1)。一荷的型与芽乘法相同，先在带严格间隙的有界型核上成立，再由刚得的界与极化延拓。

最后在概率空间以 $|M|$ 为权作 Cauchy，任意两枚单位向量各有能量均值不超过 $E$ 时，$\left|(w,Mv)\right|\le(C_1^*+o(1))E^{h/3}$。这给 (2) 的上界及 (3)。下界用[指定荷块 (2)](block.md)在 $(1-\epsilon)E$ 附近的相对窄带，随后送 $\epsilon\downarrow0$。
