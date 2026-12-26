# 负裸质量时的标量占时方程

**研究推导，待复核。** 本页与[六步回路配对](vein.md)、[占时不动点和局部作用](bellman.md)、[刚度等式的扩大区间](gain.md)相接。固定一层，先只看给定任意真实圆周键 $b$ 的复标量。把标量占时均值写成一个只涉及增加非负质量的积分方程。目标是在所有键表上一致控制角响应及其空间尾。

## 条件和读数

在边长 $n$ 的三维偶环面上，$G_*=[(-\Delta_{\rm lat})^{-1}]_{00}$ 用无限格。固定 $0<\eta<8G_*$，取充分小的 $\lambda>0$，令
$$
                    \nu\ge-(8G_*-\eta)\lambda .                  \tag{1}
$$
参考[站点权的定义](hop.md#参数和目标)。另给任意非负站表 $m$，写
$$
 \begin{aligned}
       S_{b,m}(\phi)&=\tfrac12\sum_{xy}
             |\phi_x-e^{ib_{xy}}\phi_y|^2
           +\sum_x[(\nu+m_x)|\phi_x|^2+\lambda|\phi_x|^4],\\
       Z(b,m)&=\int e^{-S_{b,m}}d\phi,\qquad
       u_x(b,m)=-\partial_{m_x}\log Z(b,m)=E_{b,m}|\phi_x|^2 .
 \end{aligned}
$$
每条无向键计一次，$\phi$ 有两个实分量。$\nu$ 的正部可并入 $m$，故以下只需 $-(8G_*-\eta)\lambda\le\nu\le0$。在模长二阶矩最大的站点，沿 $\phi_x$ 缩放分部积分，邻站交叉项用同一个最大值，有
$4\lambda(\max u_x)^2\le2+2|\nu|\max u_x$。特别 $\sup u_x\le C/\sqrt\lambda$，不依赖 $m$ 的上界。

## 标记一次访问

取从 $x$ 出发的普通最近邻等概率游走 $S_i$，每步前附一枚独立率三的指数时间 $s_i$，两者期望记 $\mathbb E_x$。长度 $l\ge1$ 时写
$$
       L_y=\sum_{0\le i<l} s_i\mathbf1_{\{S_i=y\}},\qquad
                  T=\sum_y L_y,\qquad \vartheta_\gamma=\oint_\gamma b
$$
用于闭路。对给定站均值表 $v(m)$ 定义
$$
 W(L,m;v)=\exp\left\{-\nu T-(L,m)-\lambda\|L\|^2
            -2\lambda\int_0^1 (L,v(m+2\tau\lambda L))\,d\tau\right\}.
$$
那么
$$
 \boxed{\quad
 u_x(b,m)=
       \int_0^\infty e^{-3s} W(s\delta_x,m;u)\,ds
       +\sum_{l\ge1}
          \mathbb E_x\big[\mathbf1_{\{S_l=x\}} s_0
                           \cos(\vartheta_\gamma)\, W(L,m;u)\big].
 \quad}                                                            \tag{2}
$$
保留全部绕行。这里 $s_0$ 是首个时间，已无 $1/l$。给出理由以便在负二次系数下使用。

将[闭游走站点配对](../gauge/coulomb.md#闭游走的充分条件)中的站权写为
$J_k=\int_0^\infty y^k e^{-(3+\nu+m_x)y-\lambda y^2}\,dy/k!$。
一枚标记圈在此站增加 $r$ 次访问时，$J_{k+r}$ 等于用 $k$ 的因子和另 $r$ 段正时间作单纯形积分，把实变量 $y$ 在势能中换成 $y+\sum s_i$。这是[给定标记圈的占时公式 (3)](../gauge/bridge.md#标记有向圈的强度)。求和未标记部分后，剩下 $e^{-\nu T-(L,m)-\lambda\|L\|^2}$ 乘
$$
       Z(b,m+2\lambda L)/Z(b,m)
           =\exp\left[-2\lambda\int_0^1
                       (L,u(b,m+2\tau\lambda L))\,d\tau\right] .
$$
跳跃的 $1/2$ 和停留时间的率三给 $1/6$。模长平方插入分成有步圈各次访问的时间与无步圈的时间。具体地在已有 $k$ 次访问的站，$y$ 积分可等价拆为 $k+1$ 段时间对总和的函数积分。前 $k$ 段分给各次访问，剩余一段的时间插入等价于再加一段 $s$、测度 $ds$ 且无步，给 (2) 的首项。对有步圈，求和被标记的访问位置后按循环平移把它移到起点，抵消闭游走的 $1/l$。取实部得到 (2)。有限环面上跳跃级数及有限阶模长插入取绝对值时被零角的四次势积分控制。故以上重排对 $\nu<0$ 亦合法，没有在负质量处要求自由圈总强度有限。

## 小曲率邻域内的确定下界

先固定充分小的 $\delta>0$，只依赖 $\eta$。令实面表为 $X$，在真实键上满足 $X_p\equiv (db)_p/(2\pi)\bmod1$。定义缺陷
$$
   d_p=\sin^2(\pi X_p),\qquad
   r_x=\sum_{p:\,\operatorname{dist}(p,x)\le R}d_p
        +\sum_{y:\,\operatorname{dist}(y,x)\le R}\frac{m_y}{1+m_y}.
$$
距离按最大范数，面取其最近顶点。存在固定 $R$ 和 $r_0>0$，当 $r_x\le r_0$ 时
$$
                        u_x(b,m)\ge 2G_*-\delta .                   \tag{3}
$$
取以 $x$ 为中心的有限 Dirichlet 盒，其自由 Green 对角离 $G_*$ 小于 $\delta/8$。把 $R$ 取到包住它和全部邻面。盒内取树规范，每条剩余键的角可按固定有限张方片的和读取，故 $1-\cos b_e\le C_R r_0$。沿一个实分量取该 Green 列作方向 $v$，延零到全格。由上节的模长界
$$
       E_{b,m}\partial_v^2 S_{b,m}
             \le v_x+C_R(r_0+\sqrt\lambda).
$$
按[方向分部积分 (5)](../gauge/occupation.md#真实背景下的局部下界)，该分量的二阶矩至少为 $v_x^2/E\partial_v^2 S_{b,m}$。两个分量求和，先取小 $r_0$ 再取小 $\lambda$ 得 (3)。只用真实角存在时的局部规范，未要求任意实面表有键原像。

## 改写为有统一上界的核

取 $0\le\chi\le1$ 光滑，在 $[0,r_0/2]$ 上为一，在 $[r_0,\infty)$ 上为零。置
$$
             h_x(X,m)=(2G_*-\delta)\chi(r_x).
$$
取光滑实函数 $\psi$ 在 $[0,\infty)$ 恒等，在 $(-\infty,-\delta]$ 为常数，$0\le\psi'\le1$，$\psi\ge-\delta$。在 $W$ 的最后一项把 $v$ 换为
$$
        (\mathscr C v)_x(X,m)=h_x(X,m)+
                          \psi\big(v_x(m)-h_x(X,m)\big) .
$$
真实 $u$ 在任何非负增量下均满足 (3) 和非负性，所以完全不改变 (2)。人工延拓时，对任意实 $v$ 有
$$
     (\mathscr C v)_x(X,m+2\tau\lambda L)\ge
             2G_*-2\delta-C r_x
                  - C\lambda\sum_{y:\,d(y,x)\le R} L_y .
$$
$r_x$ 此处用**未增加**的 $m$。事实上 $z/(1+z)$ 是 Lipschitz 的，且 $1-\chi(r)\le C r$。因此对 $W_c=W(L,m;\mathscr C v)$，有
$$
 \begin{aligned}
      0<W_c
       &\le\exp\left\{
       (4G_*-\eta+4\delta)\lambda T
       -(1-C\lambda)\lambda\|L\|^2
       -(L,m)+C\lambda\sum_x L_x r_x\right\}.
 \end{aligned}                                                      \tag{4}
$$
邻域双和由 $C_R\|L\|^2$ 控制。$h$ 对 $X$ 的各固定阶偏导只涉及固定邻域且有界。$\psi$ 的所有正阶导数也有界。这里 $4G_*$ 的正项将由每段内部的平均自交吸收，保留 $\eta$ 的一部分。剩下含 $r_x$ 的正项由[保持占时表的相位配对](vein.md#六步交换)处理。

在 (2) 右端取 $W_c$ 得作用于 $v$ 的映射 $\mathscr T_b$。它在每一项对真实 $u$ 不变，即 $u=\mathscr T_b u$。下一步同时构造截断有步圈长度、将角相位换成整数填面后的映射 $\mathscr T_X$，并证明两者在所有非负质量表上一致压缩。这里的 $v$ 是标量均值函数，与给定外施角方向无关。
