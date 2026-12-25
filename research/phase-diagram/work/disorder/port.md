# 由相同位置的长路连接相邻盒的红外界

研究推导，待复核。取 $N\ge3$。在三维偶周期格上，每个格点 $x$ 放相同的一张有限铁磁球面图，称为胞。胞内边可为任意非负强度，不加外场。给三种格方向各选 $K$ 个端点，记它们的自旋为 $s_{x,d,a}$，$1\le d\le3,1\le a\le K$。沿第 $d$ 个正方向，以独立的长路连接 $s_{x,d,a}$ 和 $s_{x+e_d,d,a}$，路长均为 $l\ge1$，路上边强均为 $t>0$。一根端点自旋同时接本方向前后两条路。各方向的端点组可以不同。记
$$
      Q_x^d=\frac1K\sum_{a=1}^K s_{x,d,a},\qquad
      \omega_d(k)=2(1-\cos k_d).
$$
Fourier 变换按 $\ell^2$ 等距归一。以下只用格点指标 $x$ 上的平移和反射，胞内图不要求空间对称。

## 结论

令 $r(t)$ 为[单步转移的一次球谐](comb.md#一条长路)，$q=r(t)^l$。有
$$
           \boxed{\quad
              \mathbb E|\widehat Q^d(k)|^2
                 \le \frac{A_N(l,t)}{K\omega_d(k)}
                           \qquad(\omega_d(k)>0) .
                \quad}                                               \tag{1}
$$
这里的常数不依赖胞内图和胞数。下文给出 $A_N$ 的公式。只需两种范围。

* 当 $t\to\infty$ 且 $q\to q_*\in(0,1/2)$，有 $\limsup A_N(l,t)\le C_N/q_*$。这里 $l$ 可随 $t$ 改动，$C_N$ 不依赖 $q_*$。
* 固定 $l$，当 $t\to\infty$，有 $A_N(l,t)=O_{N,l}(1/t)$。

单步核的相应二阶反射代价见[原单元的球谐反射](../../../ising-to-o-n/work/embedding/association/port-rp.md#边上的反射代价)。下面直接对积分后的长路核放入正交算子，保留整张胞内图，并分别估计两种路长范围。这把[相同温度的长路模拟](comb.md)用于[周期图的有序判别](reentry.md)。沿一条路作估计时需保留积分后的真实角核。把它直接替换成指数点积核，逐胞的小误差无法在无穷图上直接用总变差吸收。

## 在角核的两个自变量间插入正交算子

用 $\sigma$ 表示均匀球面概率。选一组实球谐正交归一基 $Y_b$，次数为 $n$ 的空间记为 $\mathcal H_n$，维数为 $d_n\asymp_N(n+1)^{N-2}$。令 $r_n(t)$ 为归一化单步核的本征值，$\lambda_n=r_n(t)^l$，特别 $\lambda_0=1,\lambda_1=q$。由[球谐次序 (2)](../../../ising-to-o-n/work/longitudinal-zero/terminal.md#任意两端图的角核与球谐次序)，$r_n>0$ 且相邻比不增。路核是
$$
          W(s,u)=\sum_b \lambda_{n(b)}Y_b(s)Y_b(u)
                      =\langle\phi(s),\phi(u)\rangle,
       \qquad \phi_b(s)=\sqrt{\lambda_{n(b)}}Y_b(s).
$$
因 $\sum_{b\in\mathcal H_n}Y_b(s)^2=d_n$、$\lambda_n\le q^n$，级数绝对一致收敛。

取一个坐标 $X=s^1$，$B$ 为乘 $X$ 的矩阵。它的算子范数不大于一，只连接相邻的两个次数。后者由球谐齐次多项式乘一个坐标后分为 $n+1$ 次及模平方乘 $n-1$ 次调和多项式得到。记 $\Lambda$ 为以 $\lambda_{n(b)}$ 作对角元的矩阵，$P_m$ 为次数不超过 $m$ 的投影。令
$$
  D_m=P_m\Lambda^{-1/2}(B\Lambda-\Lambda B)\Lambda^{-1/2}P_m,
       \qquad W_a(s,u)=\langle\phi(s),e^{aD_m}\phi(u)\rangle ,
                                                          \quad a\in\mathbb R .
$$
$D_m$ 有限秩且实反对称，故中间指数正交。特别 $W_{-a}(s,u)=W_a(u,s)$。记点表示在 $a=0$ 微分，依次取 $m\to\infty$ 时有
$$
           \dot W(s,u)\longrightarrow (X(s)-X(u))W(s,u)
                                                                    \tag{2}
$$
一致成立。事实上每对相邻次数的块在右端相差的绝对值至多
$2(\lambda_n+\lambda_{n+1})\sqrt{d_n d_{n+1}}$，可逐阶求和。

## 反射及二阶代价

给每条路指定一个实数 $a$，用 $W_a$ 替换其原核。全部积分为 $Z(\mathbf a)$。有
$$
                         |Z(\mathbf a)|\le Z(\mathbf0).
$$
取胞格的一对相对的键反射面。跨面的每个因子是两个实向量间插入正交算子，故两半各自积分成张量后用 Cauchy，结果是两种反射配分的几何平均。每个反射配分保留相应一半内部参数，镜像到另一半，跨面参数全置零。若镜像颠倒边的方向，取相反参数。可直接固定所有给定参数及其相反数和零组成的有限集合，取配分绝对值最大的配置，再使非零参数数目最少。有非零参数时取经过它的反射面，两种反射配置也都达到最大，但至少一种的非零数目严格减少。这给出矛盾。胞内积分取完全相同的权，跨胞的两个端点在各自胞内有相同标号，所以反射确实如上配对。

在 $\mathbf a=0$ 处，沿任意给定的参数表 $b_e$ 求二阶导数，$e$ 只遍历跨胞的路。由最大值以及一阶导数为零，得到
$$
       \mathbb E\left(\sum_e b_e\dot W_e/W_e\right)^2
           \le\sum_e b_e^2\,\mathbb E
                  \left[(\dot W_e/W_e)^2-\ddot W_e/W_e\right].        \tag{3}
$$
固定 $l,t$ 时 $W$ 处处严格正，由 (2) 可在 (3) 左侧和右侧第一项传极限。

为控制另一项，单独去掉一条路。剩余图在这两个端点上的角密度记为 $H(s,u)$，常数归一化不重要。它是铁磁球面两端核，故球谐本征值 $h_n$ 非负且不增。两个点不连通时只有 $h_0>0$。整个分母为 $\sum_n d_n h_n\lambda_n$。由 $\ddot W$ 的矩阵为 $\Lambda^{1/2}D_m^2\Lambda^{1/2}$，有
$$
 \begin{aligned}
   -\mathbb E[\ddot W_e/W_e]
     &=\frac{\sum_n h_n\lambda_n
            \operatorname{tr}_{\mathcal H_n}(D_m^*D_m)}
                 {\sum_n d_n h_n\lambda_n}\\
     &\le 2\frac{\sum_n d_n h_n\lambda_n c_n}{\sum_n d_n h_n\lambda_n}
      \le 2\frac{\sum_n d_n\lambda_n c_n}{\sum_n d_n\lambda_n},\\
    c_n&=\frac{(\lambda_n-\lambda_{n+1})^2}{\lambda_n\lambda_{n+1}} .
 \end{aligned}                                                       \tag{4}
$$
第一步上界用到乘坐标算子的两个相邻块范数都至多一，且 $c_n$ 不减，因为 $\lambda_{n+1}/\lambda_n$ 不增。末步用 $h_n$ 和 $c_n$ 的相反单调性。算子迹可以直接在有限个次数上计算，分母只用连续核的积分。

对 (2) 给出的坐标差平方，均值至多 $2(1-q)$。确实它逐点至多 $2(1-s\cdot u)$，而 $H$ 随点积不减，见所引[两端角核](../../../ising-to-o-n/work/longitudinal-zero/terminal.md)。所以恢复 $H$ 后，点积均值至少是仅有该路时的 $q$。合并后可取
$$
            A_N(l,t)=2N\left(1-q+
                    \frac{\sum_n d_n\lambda_n c_n}
                         {\sum_n d_n\lambda_n}\right).               \tag{5}
$$
在 (3) 中对固定方向的 $K$ 条平行路各给同一系数除以 $K$，对坐标求和。用实、虚两部取模一 Fourier 系数再按体积归一，就得到 (1)。

## 球谐和的两个范围

为明确常数，写 $\nu=N/2-1$。由单边球谐公式有
$$
        r_n(t)= I_{\nu+n}(t)/I_\nu(t),\qquad
        \frac{r_n}{r_{n+1}}=\frac{2(n+1+\nu)}t+\frac{r_{n+2}}{r_{n+1}}
                             \le1+\frac{2(n+1+\nu)}t .             \tag{6}
$$
首式见[球谐的一元公式](../../../ising-to-o-n/work/dimer-hit/bridge-index.md#球谐的一元公式)，递推直接由 $I$ 的幂级数得到。另对每个固定 $n$，
$$
           -\log r_n(t)=\frac{n(n+N-2)}{2t}+O_{N,n}(t^{-2}),
                                                                    \tag{7}
$$
例如 $r_n/r_{n-1}$ 是 $N+2n-2$ 维的一次本征值，应用[单步渐近](comb.md#一条长路)后相加。

先取第一种范围，此时 $l/t\to 2\log(1/q_*)/(N-1)$。对有限个低次，
$$
      \lambda_n c_n\le \lambda_n^2/\lambda_{n+1}
       \longrightarrow
          q_*^{[n^2+(N-4)n-(N-1)]/(N-1)}\le q_*^{-1}.
$$
最后一步恰用到 $N\ge3$。对 $n\ge10$，用相邻比不增给出 $r_n\le r_{10}^{n/10}$，再用 (6)、(7)，当 $t$ 充分大时，
$$
       \frac{r_n^2}{r_{n+1}}
            \le \exp\!\left(\frac{-(N+8)n/2+2(n+1+\nu)+n/4}t\right)
            \le e^{-n/t}.
$$
所以这段求和至多 $\sum_{n\ge10}d_n e^{-n l/t}$，对给定 $N$ 有统一上界，分母至少为一。故有第一项结论。

再取 $l$ 固定，$t\to\infty$。由 (6) 得
$$
         c_n\le C_{N,l}\frac{(1+n)^2}{t^2}(1+n/t)^{2l}.
$$
同一递推给 $r_{n+1}\le r_{n-1}/(1+2(n+\nu)/t)$。隔一项迭代得到 $r_n\le C_N\exp[-c_N\min(n^2/t,n)]$。另一方面将 (6) 的上界取倒数连乘，得到 $r_n\ge c_N$ 于 $n\le\sqrt t$。故 (5) 中分母至少 $c_{N,l}t^{(N-1)/2}$，分子至多 $C_{N,l}t^{(N-1)/2-1}$。再用 $1-q=O_{N,l}(1/t)$ 得第二项结论。
