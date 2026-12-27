# 中性和二荷磁双点在高自旋的初级扭度重心

**研究推导，待复核。** 固定一份三维临界自由 XY 的共形聚点。用[磁双点频率](light.md)的 $q=2\Delta\in(1,3/2)$，把一荷磁场的两实分量取单位二点定标。按自旋 $l$ 取 $\|X\|=1,\ X^t=(-1)^l X$，$\sigma_X=2\det X$。记 $b^{\rm pr}_{\lambda,l}(X)$ 为[对称两点准备](matrix.md)的三维初级权，归一使用磁双点的 $(4r)^q$。令
$$
       \pi_l^{M}= h_l\, l^{3/2-q}
          \sum_\lambda b^{\rm pr}_{\lambda,l}(X)\,\delta_{\lambda-l},
       \quad h_l=4^{-l}\binom{2l}l,\quad
       K_s=\frac{2\Gamma(1+s/2)}{\Gamma((s+1)/2)}\quad(s>-1).
$$
任取固定 $0<a<\min(q-1,2-q)$，$I=(q-a,q+a)$。则有 $\gamma>0$，使
$$
 \boxed{\begin{aligned}
       \pi_l^{M}(I)&=\frac{2\cdot4^q}{\Gamma(q)}K_{q-1}
                                            +O(l^{-1/2}),\\
    \frac{\int_I(\tau-q)d\pi_l^{M}}{\pi_l^{M}(I)}
           &=-\frac{\Gamma(\Delta)^2}
                    {\pi^3\Gamma(\Delta-1/2)^2\,l}
                \left(\frac{3\Delta^2}{C_T}
                              +\frac{\sigma_X}{2 C_J}\right)
                                          +O(l^{-1-\gamma}),\\
       \int_I(\tau-q)^2d\pi_l^{M}
          +\pi_l^{M}([1,q-a])&=O(l^{-1-\gamma}).
 \end{aligned}}                                                     \tag{1}
$$
误差对本场的单位 $X$ 一致。不要求谱无简并、全格距磁场极限或初级能量预有展开。以下给出负次数的反演和误差估计。

**两个比较。** 偶自旋的中性单态和奇自旋的内部行列式表示均取 $\sigma_X=1$，所以高自旋在两类中都严格向 $2\Delta$ 以下偏移。每个充分大相应 $l$ 都有一份三维初级满足
$$
              2\Delta-l^{-\gamma'}<\lambda-l<2\Delta-c/l
$$
其中 $0<\gamma'<\min(\gamma,1)$，$c>0$ 可取小于 (1) 第二行负项系数的任意数，理由同[从均值到秩](primary.md#从均值到每个自旋的秩)。偶自旋的二荷表示取 $\sigma_X=-1$。令相同偶 $l$ 的中性、二荷重心分别为 $T_0(l),T_2(l)$。则
$$
         \lim_{l\to\infty,\ l\ \mathrm{偶}}
                      l\{T_2(l)-T_0(l)\}
                    =\frac{\Gamma(\Delta)^2}
                           {\pi^3\Gamma(\Delta-1/2)^2 C_J}>0 .
                                                                    \tag{2}
$$
所以两者在充分大自旋上严格分离，二者平均值的一阶偏移给出 $C_T$。这里比较的是带内 OPE 权重心，未证明二荷每个初级的扭度都大于 $2\Delta$。

## 需要对负次数作分部

用[平面三角逆](plane.md#三角逆)，以 $m=l,\ b_*=m+q/2$，设 $d_n^*=d_n(b_*)$。由该文 (2)、(3)，
$$
 \begin{gathered}
           \left|\sum_{2n\le m}d_n^*\right|\le C m^{-1/2},\\
           |d_n^*|\le C n^{-3/2},\qquad
           |d_n^*|\le C m^{-5/2}(m-2n+1)
                                     \quad(m/4\le n\le m/2).
 \end{gathered}                                                       \tag{3}
$$
第一条单项上盖取 $n\ge1$。令 $s>-1$，只保留正的 $m-2n$，有
$$
      \sum_{2n<m}d_n^*(m-2n)^s
                     =m^{s-1/2}\{K_s+O_s(m^{-1/2})\}.              \tag{4}
$$
$s>0$ 时同[冻结权的半幂抵消](plane.md#冻结权与半幂抵消)可直接求极限。给出同时覆盖负 $s$ 的论证。左侧除以 $m^s$ 后先取常数一，再对 $(1-2n/m)^s-1$ 求和。乘以 $\sqrt m$，常数项给 $2/\sqrt\pi+O(1/m)$，由 $d_n^*$ 的望远镜和 Gamma 比。$m$ 为偶时删去的末项也满足 (3)。

对 $1\le n<m/2$ 取 $x=n/m$，有
$$
          d_n^*=-\frac1{2\sqrt\pi\,n^{3/2}}
               \left\{\frac{1-2x}{(1-x)^{3/2}}+O(1/n)\right\}.
$$
按 $n\le m/4$ 与其余两段，误差乘 $\sqrt m\,|(1-2x)^s-1|$ 求和至多 $C_s m^{-1/2}$。第一段用 $O(x)$，第二段用 $s>-1$。于是 (4) 常数为
$$
       \frac2{\sqrt\pi}
          -\frac1{2\sqrt\pi}\int_0^{1/2}
             \frac{(1-2x)\{(1-2x)^s-1\}}{x^{3/2}(1-x)^{3/2}}dx .
$$
Riemann 误差至多 $O_s(m^{-1/2})$，因为零点有 $O(x^{-1/2})$ 奇性，导数为 $O(x^{-3/2})$，另一端的导数可积。积分关于 $s$ 在 $\operatorname{Re}s>-1$ 解析。$s>0$ 时分部或使用该文 (4) 的 Beta 积分给 $K_s$，故所有 $s>-1$ 相同。

## 频率余量的抵消

令 $p=q-2\in(-1,-1/2)$，$R_k$ 为[磁频率余量 (2)](light.md#低奇性幂的系数与一阶差分)。则
$$
                \left|\sum_{2n<m}d_n^* R_{m-2n}\right|
                      \le C r^{-C} m^{p-1/2-\delta'} .             \tag{5}
$$
先提出共同的 $R_m$，由 (3) 第一行有该上盖。对 $n\le m/4$ 的差用 $n$ 次二步望远镜，多得 $C n/m$，而 $\sum_{1\le n\le m/4} n^{-1/2}/m=O(m^{-1/2})$。在余下范围用 (3) 末式，求和只需
$\sum_{1\le k\le m} k^{1+p-\delta'}\le C m^{2+p-\delta'}$。这就说明了为何小于一的边界奇性指数仍能留下正确主阶。

## 冻结后再转回正测度

由[磁频率 (3)](light.md#低奇性幂的系数与一阶差分)、(4)、(5)，定义
$$
           \widehat\mu_m=m^{3/2-q}\sum_{2n\le m} d_n^*
                                                     \mathfrak a_{m-2n}.
$$
则
$$
    \int r^\tau d\widehat\mu_m =
        \sum_{j\ge0} r^{q+2j}
            \left\{P_{m,j}+\frac{K_p}{m}(\alpha_j-\beta_j\log r)\right\}
                               +O(m^{-1-\kappa} r^{-C}),            \tag{6}
$$
其中某个 $\kappa>0$ 可取小于 $\min(1/2,\delta',q-1)$，且
$$
          P_{m,j}=\frac{2\cdot4^q}{\Gamma(q)}
                   \frac{(q)_j}{j!}K_{q-1}
                          +O((1+j)^C m^{-1/2}) .
$$
确实断开项在 $k=m-2n\ge1$ 处用
$(q)_{k+j}/(k+j)!=k^{q-1}/\Gamma(q)+O((1+j)^C k^{q-2})$。余量按 (3) 分两段至多为 $C(1+j)^C m^{q-2}$，再归一即得。$k=0$ 处的整个贡献由 (3) 及固定半径上界为 $O(m^{-q-1})$，可计入 (6) 的误差。

按[平面最低谱窗](window.md)的三个双零测试，改根为 $q+2j$，同样取 $N=\lceil M\sqrt{\log m}\rceil$。在该文的固定小 $r_0<r_1$ 下，[磁频率式 (3)](light.md#低奇性幂的系数与一阶差分)给 $0\le k\le m$ 时
$$
 \begin{aligned}
        \int r_1^\tau d\mathfrak a_k&\le C(1+k)^{q-1},\\
        \int r_1^\tau P_N(e^{-\tau})d\mathfrak a_k
                    &\le e^{CN}(1+k)^{q-2-\kappa}.
 \end{aligned}
$$
第二式因 $P_N$ 和导数在前 $N+1$ 根皆为零，剩余根的代价至多 $e^{-cN^2}$。在 $2n\le m$ 的逆系数将 $b_*$ 换回 $m+\tau/2$，由[同一导数界](plane.md#冻结权与半幂抵消)及 Cauchy，误差至多
$$
      C e^{CN}m^{3/2-q-2}
            \sum_{1\le n\le m/2} n^{-1/2}
                           (1+m-2n)^{q-3/2-\kappa/2}
                      = e^{CN} O(m^{-3/2-\kappa/2}).
$$
可再减小 $\kappa$ 令求和末端的指数大于 $-1$。负频率的额外项由 $|d_n|\le Cn^{-3/2}$ 与 $\int r_1^\tau d\mathfrak a_{-k}=r_1^{2k}\int r_1^\tau d\mathfrak a_k$ 给 $e^{CN} O(m^{-q})$。因此 (6) 在三个测试上给真实正测度 $m^{3/2-q}\mathfrak u_m$ 同样的主项和 $O(m^{-1-\gamma})$ 误差，$\gamma>0$ 适当缩小。照[局部化到首窗](window.md#局部化到六)，其质量、相对首矩、二阶矩的主项分别为 $P_{m,0}+K_p\alpha_0/m,\ -K_p\beta_0/m,\ 0$，且 $[1,q-a]$ 上的质量也为 $O(m^{-1-\gamma})$。

最后，由[频率升轴的商](primary.md#平面最低态中只剩有限几级)，$\ker K$ 内来自自旋 $j$ 初级塔的频率 $m$ 必有 $j\ge m$。若 $j>m$ 或平移级数 $N\ge1$，平面扭度至少为 $1+j-m+N\ge2$。所以 $I$ 和 $[1,q-a]$ 中的 $\mathfrak u_m$ 恰为三维初级极端频率的谱权。首矩除以质量，使用
$$
         \frac{(q-1)K_{q-2}}{2K_{q-1}}
                          =\frac{\Gamma(\Delta)^2}
                                  {\Gamma(\Delta-1/2)^2} ,
$$
即得 (1)。
