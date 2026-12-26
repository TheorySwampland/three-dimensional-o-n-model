# 一张三维半阶差分报告不传递远端信息

**原格推导，待复核。** 三维零场自由 XY，$\beta_\chi$，假定 W、H。沿用[分档响应](basis.md)的 $\Lambda,T,D,R$ 和指数。以下格长 $R$ 可先取二幂，$\Lambda$ 为固定个边长 $R$ 立方体的并。允许把有余量的观测区装进固定个边长为 $R$ 固定小倍的二幂立方体，令多出的列为零；这可处理有正间隔的壳及取整。先给一张精度算子至多 $C/\chi_R$ 的线性高斯表 $Y$，再加一张与之独立用噪声的表 $V=L s_\Lambda+N$。

对 $\Lambda$ 上的向量 $u$ 延零到全格。记 $-\Delta_{\rm lat}$ 为最近邻正拉普拉斯。若有二次型界
$$
       \|Lu\|^2\le C\left(
           R^{-1}\langle u,\sqrt{-\Delta_{\rm lat}}u\rangle
                    +R^{-2}\|u\|_2^2\right),                        \tag{1}
$$
则对某个 $\epsilon>0$ 一致有
$$
              \boxed{\qquad I(T:V\mid Y,D)\le C R^{-\epsilon} .\qquad}
                                                                    \tag{2}
$$
右边不含 $\dim T,\dim V$。给定 $(Y,D)$ 后把 $V$ 按自身后验独立重抽，连同 $T$ 的联合律只改动 $O(R^{-\epsilon/2})$ 总变差。精度在格点高频上允许为 $O(1/R)$，比磁化率单位大正幂。若另给固定物理强度的完整基础白表，(2) 仍成立。

## 三维分档表可同时增读

在每个立方体取二进格网，按[仿射投影](basis.md#尺度和线性表)记
$$
              Q_h=P_h-P_{2h}\quad(1\le h<R),\qquad Q_R=P_R .
$$
这些投影互相正交，和为一。$Q_h$ 的值域逐个 $h$ 胞为仿射函数，同时与每个 $2h$ 胞的仿射函数正交。先考虑每档都独立给出一张精度算子为 $u_h Q_h/\chi_h$ 的表。可从粗到细依次给出。

若
$$
            u_h\le C(h/R)^\alpha,\qquad 3/p<\alpha\le1 ,
$$
则所有 $h\le H_0$ 的附加表，在给定 $Y,D$ 和所有更粗表后提供的条件互信息至多
$$
                            C(H_0/R)^{p\alpha-3}.                   \tag{3}
$$
事实上 $Q_h\preceq 1-P_{2h}$，$\chi_{2h}\asymp\chi_h$。已有各档精度之和至多 $C(h/R)^\alpha/\chi_h$，由[两尺度 (1)](basis.md#尺度和线性表)和 $\alpha<3-2\nu$ 即可。用[新增报告 (6)](basis.md#一次新增报告的信息)再按链式法则求和，最高档用该文末句。此处 $p>3$，故 $\alpha$ 可以严格小于一。

取任意固定 $0<\eta<2\delta-1$，若
$$
                     u_h\le C \chi_h h^{-1+\eta}/R                  \tag{4}
$$
则 $u_h\le C(h/R)h^{-(2\delta-1-\eta)}$。这次在 (6) 仍用 $v=C'(h/R)$ 的上界，保留实际新增强度。每档至多付
$$
                       C(h/R)^{p-3}h^{-(2\delta-1-\eta)} .
$$
其二进和为 $O(R^{-\epsilon})$。这也控制任何精度算子受这些整表精度之和支配的单个线性高斯报告。确实由矩阵二次型序，可在已读信号的像上定义收缩把它变成较弱信号，在正交补延零，再按所需协方差补独立噪声。条件于 $Y,D$ 后仍是私有降级。

## 半阶形式

写 $\tau_{l e}$ 为沿一根坐标轴平移 $l$ 格。对全格零延拓有
$$
  \mathcal H_R(u)=R^{-1}\|u\|_2^2+
        \sum_{e,\ l\le R} l^{-1}\|\tau_{le}u-u\|_2^2
     \asymp R^{-1}\|u\|_2^2+
                   \langle u,\sqrt{-\Delta_{\rm lat}}u\rangle ,     \tag{5}
$$
$l$ 遍二幂。用 Fourier 符号，单轴每档至多 $C l^{-1}\min\{1,(l k_e)^2\}$。对 $1/R\le |k_e|\le\pi$ 取一档使 $l|k_e|$ 在固定远离零及 $2\pi$ 的区间，得相反界。更低频用质量项即够。

若 $w=Q_h u$，在 $h$ 胞内平移 $l\le h$ 的平方差总和至多 $C(l/h)^2\|w\|_2^2$，跨胞处至多 $C(l/h)\|w\|_2^2$。后者由仿射函数在胞内的最大值平方至多 $C h^{-3}$ 乘胞内平方和及沿面计数得到，外边界同样。故
$$
           \mathcal H_R(Q_h u)
                   \le C h^{-1}\log(2h)\|Q_h u\|_2^2 .
$$
在 $\sqrt{\mathcal H_R}$ 的三角不等式后按权 $h^{-\eta/2}$ 用 Cauchy，得
$$
         R^{-1}\mathcal H_R(u)\le
              \frac{C_\eta}{R}\sum_{h\le R}h^{-1+\eta}\|Q_h u\|_2^2 .
$$
这正是 (4) 的精度。由 (5) 得 (2)。上述估计也适用于固定个立方体分别延零再求和。

## 最近邻转角

以 $B_0$ 表二维自旋的原格最近邻耦合矩阵。$U$ 为逐点旋转角 $\varphi(x/R)$ 的正交变换，$\varphi$ 光滑，变化边及邻点在 $\Lambda$ 内。则
$$
 \left|\langle u,(U^{\mathsf T}B_0 U-B_0)u\rangle\right|
                       \le C R^{-1}\mathcal H_R(u).                \tag{6}
$$
同一式适用于[无穷小转角矩阵](twist.md#转角矩阵和终端)。确实邻边的矩阵增量是
$$
      \beta_\chi\left[(\cos(\varphi_j-\varphi_i)-1)I_2+
                              \sin(\varphi_j-\varphi_i)J_0\right].
$$
第一项由 $C R^{-2}\|u\|_2^2$ 支付。第二项按正方向选边后，是 $1/R$ 倍的固定数个
$\langle c\,u,J_0(\tau_e-1)u\rangle$，其中 $c$ 及 $R$ 倍格差有界，已用 $u_i\cdot J_0 u_i=0$。由 (5)，
$$
      \mathcal H_R(cu)\le C\mathcal H_R(u),\qquad
      |\langle v,(\tau_e-1)u\rangle|
                         \le C\mathcal H_R(v)^{1/2}\mathcal H_R(u)^{1/2}.
$$
第一式逐档用 $|c(x+le)-c(x)|\le C l/R$，第二式是 Fourier Cauchy。于是得到 (6)。

取 $M_0$ 为 (5) 的二次型乘 $C/R$ 在 $\Lambda$ 上的压缩，$C$ 充分大。于是
$$
                  M_\pm=M_0\pm(U^{\mathsf T}B_0 U-B_0)
$$
都是实际正半定精度，且均满足 (1)。给出精度 $M_\pm$ 的高斯报告后，作用的二次部分分别变为 $B_0-M_\pm$，一次项是真实高斯报告产生的外场。按 (2) 这两种额外试验对两端联合记录的信息都趋零。

(6) 允许在真实试验的二次作用中放入整套转角改动。不同精度的实际外场分布也会改变，(2) 只比较随报告平均的终端信息，尚未证明在相同一次外场下两个条件律相近。
