# 整张随机角时间表上的条件矩比较

研究推导，待复核。普通零场 XY 的每条边按[完整半径路径](cable.md)换成圆周热核，给定每边的角时间后只剩一份非齐次 Villain 图。下面把**这个条件图中的任意固定正阶增益**换成普通 XY 的升温度参数。所用条件律是按物理真空加权后的整张表，不是独立边的先验。

## 结论

任意有限连通铁磁 XY 图，所有普通边强均为 $\beta$。令 $P_\beta$ 为[角时间律 (4)](cable.md#先读角时间)，取 $u_e=\exp(-\tau_e/2)$，以 $G_u(p)$ 记给定全部角时间后的整数荷矩，$G_\beta(p)$ 记普通 XY 荷矩。取任意有限个整数荷表 $p$，均有总和零、正荷总量至多 $k$。赋非负权 $w_p$，记
$$
                 F(u)=\sum_p w_p G_u(p) .
$$
固定 $0<\beta_-<\beta_+<\infty$ 及 $1<q_*<\infty$。存在 $c=c(\beta_-,\beta_+,k,q_*)>0$，使
$$
 \boxed{\qquad
       \big(\mathbb E_{P_\beta} F(u)^q\big)^{1/q}
           \le\sum_p w_p G_{\beta'}(p),
       \qquad
       1\le q\le q_*,\quad q-1\le c(\beta'-\beta)
          \quad(\beta_-\le\beta\le\beta'\le\beta_+).
       \qquad}                                                       \tag{1}
$$
常数与图、两端距离、权重和表数无关。边强不齐时只需各边同时增加 $\beta'-\beta$ 且全程留在正紧区间。将左边改成只看任意部分半径路径的条件矩也成立，由条件 Jensen 即可。

证明分两步。首先用一维扩散证明单边角时间的似然比单调，并在 $u$ 靠近一时保留足够的增长。其次对完整的条件矩逐边读出，用格条件把熵控制为普通温度方向的导数。第二步与[非负半径矩比较](../axis/power.md)的思路有关，这里的单边条件密度没有相对于先验的一致上界，需要处理这个尾部。

## 角时间的单边先验

记 $\rho_J$ 为[半径路径先验](cable.md#先读角时间)在 $u$ 上的像。它来自时长 $1/J$ 的单位半径至单位半径的平面 Brownian 运动，只固定初角，不固定终角。对 $J'>J$，存在不减的密度比
$$
                R(u)=d\rho_{J'}/d\rho_J(u).
                                                                    \tag{2}
$$

### 任意实次的矩

对 $\nu\ge0$ 有
$$
   \int u^{\nu^2}\,d\rho_J(u)=I_\nu(J)/I_0(J),\qquad
    I_\nu(y)=\sum_{m\ge0}
       \frac{(y/2)^{2m+\nu}}{m!\,\Gamma(m+\nu+1)} .                   \tag{3}
$$
以下补上非整数的论证，因为只用整数次的平方没有在这里说明分布唯一。取平面 Brownian 半径 $r_s$，起始为一。写 $A_s=\int_0^s r_v^{-2}dv$，令 $t>0,\lambda\ge0$。由 Itô 公式，
$$
  r_s^\nu e^{-\nu^2 A_s/2}
     [1+2\lambda(t-s)]^{-1-\nu}
    \exp\left\{-\frac{\lambda r_s^2}{1+2\lambda(t-s)}\right\}
                     \quad(0\le s\le t)
$$
为鞅。事实上半径生成元是 $\tfrac12(\partial_r^2+r^{-1}\partial_r)$，提出 $r^\nu$ 并减去 $\nu^2/(2r^2)$ 后作用在 $y=r^2$ 上成为 $2y\partial_y^2+2(1+\nu)\partial_y$。先停在紧环带内，再用 $\sup_{s\le t}r_s^\nu$ 的可积性及不碰零。

于是用 $r_t^\nu e^{-\nu^2 A_t/2}$ 加权后，$r_t^2$ 的 Laplace 变换为
$$
       (1+2\lambda t)^{-1-\nu}
                 \exp\{-\lambda/(1+2\lambda t)\}.
$$
在指数中写成 $-1/(2t)+(2t)^{-1}/(1+2\lambda t)$，即为权重 $\operatorname{Poisson}(1/(2t))$ 的 Gamma 混合。故加权后 $r_t$ 在 $r>0$ 的密度为
$t^{-1}r^{1+\nu}e^{-(1+r^2)/(2t)} I_\nu(r/t)$。约掉 $r^\nu$ 和 $\nu=0$ 的密度，取 $r=1,\ t=1/J$，得 (3)。条件均值关于固定终半径的连续性可由平面桥随两端点的连续耦合及不碰零得到，参看[平面桥与时钟](../../../ising-to-o-n/work/embedding/association/cable.md#平面桥和时钟)。

### 一维的首次到达时间

令 $h(x)=I_0(e^x)$。考虑实线上生成元
$$
                \mathscr L=\tfrac12\partial_x^2+
                                      \frac{h'(x)}{h(x)}\partial_x
$$
的扩散，初点 $x$，记首次到达 $z>x$ 的时间为 $T_z$。在 $z$ 以下漂移光滑有界且非负，向下不爆炸，比较驱动它的同一支 Brownian 运动就知 $T_z<\infty$ 几乎必然。由幂级数可得
$$
        (\partial_x^2-e^{2x})I_\nu(e^x)=\nu^2 I_\nu(e^x).
$$
故对 $l_\nu(x)=I_\nu(e^x)/h(x)$ 有 $\mathscr L l_\nu=(\nu^2/2)l_\nu$。由 (3) 它在 $[0,1]$ 内，用贴现鞅停在 $T_z$ 即得
$$
              \mathbb E_x e^{-\nu^2 T_z/2}=l_\nu(x)/l_\nu(z).
$$
当 $z\to\infty$ 时，(3) 中的时长趋零，终角集中在初角，连接两个端点的平面桥偏离直线的最大值趋于零，故 $l_\nu(z)\to1$。于是 $T_\infty=\lim_z T_z$ 几乎必然有限，$e^{-T_\infty/2}$ 的律正好是 $\rho_{e^x}$。可先由所有 $\nu>0$ 的变换，再由 (3) 送 $\nu\downarrow0$ 核对无穷值的概率为零。

取独立的两个初点 $x<y$。若从 $x$ 出发者先到 $z>y$，两条连续路在较早的到达前必相交。交换首次相交后的两段，由独立性和强 Markov 性得到另一次同权的取样。故对时间上的任意严格分离区间 $I<J$，
$$
          \Pr_x(T_z\in I)\Pr_y(T_z\in J)
                   \le \Pr_x(T_z\in J)\Pr_y(T_z\in I).
$$
各分布有严格正的密度，按几乎处处理解。确实在 $z$ 之前对每个有限时间，扩散相对于实 Brownian 运动停止路径的密度为
$$
          \frac{h(X_{s\wedge T_z})}{h(x)}
               \exp\left(-\tfrac12
                  \int_0^{s\wedge T_z} e^{2 X_v}\,dv\right),
$$
由生成元换元或 Itô 公式即可，严格正且有界。Brownian 首达时间密度严格正。再由强 Markov 性，$T_\infty$ 是 $T_z$ 加独立的从 $z$ 出发的爆炸时间，后者在任意 $(0,a)$ 内有正质量，由 (3) 和[单边支撑](cable.md#整张表的耦合)即可。因此爆炸时间也在整个正半轴有几乎处处正的密度。送 $z\to\infty$，对缩小区间作密度微分，再由 $u=e^{-T_\infty/2}$ 的反序性得到 (2)。

## 两个温度之间的定量分离

以下 $J,J'=J+\delta$ 都在固定正紧区间，$0<\delta\le1$。简记 $\rho=\rho_J$，置
$$
                  D(u)=\sum_{n\in\mathbb Z} u^{n^2}.
$$
有一致常数使
$$
 \int |R-1| D\,d\rho\le C\delta,\qquad
        R(u)-1\ge c\delta(-\log u)^{-1/2}\qquad(u\ge u_0),          \tag{4}
$$
$u_0<1$ 固定充分接近一。以下所用点态界可均取几乎处处版本。

先用 (2) 和[双侧质量 (8)](cable.md#整张表的耦合)后的单变量比较，
$$
     \int|R-1|\,d\rho\le C\int (R-1)u\,d\rho
           =C\left[\frac{I_1(J')}{I_0(J')}-\frac{I_1(J)}{I_0(J)}\right]
                                  \asymp \delta
$$
其中末项对 $\delta$ 的双边比较用单边角余弦的方差连续且严格正。$(1-R)_+$ 不增而 $D$ 不减，故乘 $D$ 的负部仍有 $C\delta$ 的上界。$\int D\,d\rho=e^J/I_0(J)$ 也有一致有界导数，得 (4) 首式。

令 $a_n(J)=I_n(J)/I_0(J)$，$d\rho_n=u^{n^2}d\rho/a_n(J)$。对所有充分大整数 $n$，
$$
       c n\delta\le \log\!\frac{a_n(J')}{a_n(J)}\le C n\delta .
$$
这由级数微分 $I_n'=n I_n/J+I_{n+1}$ 及 $I_{n+1}/I_n\le J/(2n+2)$ 得到。故 $\int(R-1)\,d\rho_n\ge c n\delta$，且
$$
         \int(R-1)_+\,d\rho_{2n}\le C n\delta e^{C n\delta}
$$
因为负部的积分至多是未倾斜时的 $C\delta$。对 $s$ 很小取 $n=\lfloor s^{-1/2}\rfloor$，则
$$
     \int_{u>e^{-s}}(R-1)_+\,d\rho_n
        \le e^{3n^2s}\frac{a_{2n}(J)}{a_n(J)}\,
                              C n\delta e^{C n\delta}=o(n\delta).
$$
最后一步由 Bessel 级数的阶乘衰减，一致于 $\delta$。余下区间的被积函数 $R-1$ 不超过 $R(e^{-s})-1$，这就证明了 (4) 末式。

## 一步读出

设 $1\le q\le q_*$，$g=F^q$。可假设某个权严格正。由[角时间导数 (2)](cable.md#结论)，$g$ 不减，且若只把某个 $u_e$ 由 $v$ 改为 $w$，$0<v<w<1$，则
$$
                  g(w)/g(v)\le (w/v)^{q_* k^2}.
$$
依次读出各条边的 $u$。固定任一步的过去记录，写 $\mu$ 为本边条件律，
$$
         \psi(u)=\frac{\mathbb E[g\mid\text{过去},u]}
                           {\mathbb E[g\mid\text{过去}]} .
$$
$\psi$ 不减且 $\mu\psi=1$，前者由 $P_\beta$ 的格条件得到。还有
$$
                  c\,d\rho\le d\mu\le D\,d\rho,\qquad
                             \psi(u)\le C D(u) .                    \tag{5}
$$
前两条先条件于全部其它边，按[删去本边的比较](cable.md#整张表的耦合)即可。最后一条把其它边暂固定，则 $Z_0(u)g(u)$ 至多为 $D(u)Z_{\rm del}g(1)$，这里 $g(1)$ 取左极限。沿本边先验积分所得至少为 $c Z_{\rm del}g(1)$，因为可只保留 $u\ge1/2$。对未读边积分后，再除以本边未加权的条件密度，使用 $d\mu\ge c d\rho$ 即得。

现在证明一致的单步熵界
$$
               \int\psi\log\psi\,d\mu
                        \le C\delta^{-1}\operatorname{Cov}_\mu(\psi,R).
                                                                    \tag{6}
$$
首先，若 $U,V$ 独立同律为 $\mu$，有
$$
        \mathbb E|R(U)-R(V)|
             \ge c\int\!\!\int (R(u)-R(v))(u-v)\,d\rho(u)d\rho(v)
             \ge c'\delta
$$
由 (2)、(5) 及一阶矩的严格分离。任意阈值将 $U$ 分成两组，$R$ 在高低两组下的条件均值之差至少为 $\mathbb E|R(U)-R(V)|/2$。确实将 $R$ 减去阈值处的数，先用两份各自的绝对值求和，再用两侧的符号。将 $\psi$ 写成上集指标的正叠加，便有
$$
              \int|\psi-1|\,d\mu
                   \le C\delta^{-1}\operatorname{Cov}_\mu(\psi,R).
$$
若 $\psi$ 有一致上界，已足够证明 (6)。一般先估 $\psi\log\psi-\psi+1$，只剩 $\psi\ge2$ 且 $u\ge u_0$ 上的 $(\psi-1)\log(CD(u))$ 需要估计。固定 $u_1<1$ 在 (5) 两侧均有先验正质量。由 (4) 和单调性可取 $R(u_1)\le1+C\delta$。将 $u_0$ 再向一移，有
$$
       R(u)-R(u_1)\ge c\delta\log(CD(u))\qquad(u\ge u_0)
$$
因为 $D(u)\le1+C(-\log u)^{-1/2}$。在协方差的两份差表示中取首份在该尾部、第二份 $v\le u_1$ 的部分。后者概率有正下界，且 $\psi(v)$ 在这组的均值不超过一，故所剩的尾部也被 (6) 右侧控制。

## 沿普通温度积分

将 (6) 乘 $\mathbb E[g\mid\text{过去}]$ 后取均值。所需的条件协方差均值至多为无条件协方差，因为两项条件均值都随过去不减。用熵的链式法则，
$$
   \operatorname{Ent}_{P_\beta}g
       \le \frac C\delta\sum_e \operatorname{Cov}_{P_\beta}
                                     (g,R(u_e)).                    \tag{7}
$$
在一条边上把先验 $\rho_J$ 换成 $\rho_{J'}$ 对 $\mathbb E g$ 的影响恰为该协方差除以 $\mathbb E R(u_e)$，分母在统一正常数之间，由 (5) 得到。全部边同时换时，一阶项仍然相加。具体地，在固定有限图上令 $a(\beta)=\mathbb E_{P_\beta} g$，用 $0\le Z_0(u)\le\prod_e D(u_e)$、$g$ 有界及 (4) 首式，在两份积分中分别将乘积展开到一次，余项为 $O_{\rm 图}(\delta^2)$。分母展开后得
$$
    a(\beta+\delta)-a(\beta)
       =\sum_e \operatorname{Cov}_{P_\beta}(g,R(u_e))
                                      +O_{\rm 图}(\delta^2).
$$
因此 $a$ 局部 Lipschitz，几乎处处 $a'(\beta)\ge c\,\operatorname{Ent}_{P_\beta} g$。常数与图有关的余项只在取导数前出现。

取 $B(\beta,q)=q^{-1}\log\mathbb E_{P_\beta}F^q$。于是
$$
             \partial_q B
               =\frac{\operatorname{Ent}_{P_\beta}(F^q)}
                                {q^2\mathbb E_{P_\beta}F^q}
                                      \le C\,\partial_\beta B .
$$
沿 $\beta$ 增加、$q$ 缓慢减小的线段积分。为避免沿指定线段使用二维几乎处处的结论，可先用 Fubini 对几乎每条平行线段积分，再用连续性移回指定线段。有限图上联合局部 Lipschitz 由 (4) 首式及 $F$ 有界、$\mathbb E F^q>0$ 即得。最后用 $\mathbb E_{P_{\beta'}}F=\sum_p w_p G_{\beta'}(p)$ 便证得 (1)。

## 全格与条件磁化率

取三维最近邻全格自由态。由有限图取极限，对 $0<\beta<\beta'\le\beta_c$，(1) 同样控制给定全部角时间后 $\sum_p w_p\cos(p\cdot\theta)$ 的条件均值。事实上先投影到任意有限组半径的连续有界测试上，使用对偶和有限图联合弱收敛，再由稠密性和条件期望的鞅收敛放开所有边。有限窗的条件均值在给出完整半径路径与只给时间时相同，由 (4) 的逐边核即可。特别有
$$
 \left\|\sum_{x\in Q_R}
     \mathbb E[\cos(\theta_o-\theta_x)\mid (\tau_e)_e]\right\|_{L^q(P_\beta)}
                 \le X_R(\beta'),\qquad
                 X_R(\beta')=\sum_{x\in Q_R}G_{\beta'}(o,x).
$$
左侧的各个被加项非负。在 $\beta'<\beta_\chi$ 时可取到全格磁化率。对 $\beta_\chi\le\beta<\beta_c$，可令 $\beta'=\beta_c$，由[严格幂次](endpoint.md#结论)得到实际的 $L^{1+c(\beta_c-\beta)}$ 上界 $C R^{2-p_0}$，$p_0>1$，其中 $c$ 可缩小。单个远点也有同次幂的矩范数至多 $C(1+|x|)^{-p_0}$。还没有由此给出假设温带内各个条件图的相分类。
