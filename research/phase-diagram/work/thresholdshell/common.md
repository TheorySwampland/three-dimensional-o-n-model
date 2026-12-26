# 同一张四倍周期图及同一个有号积分

研究推导，待复核。三维最近邻铁磁单位球面，任意固定有限 $N\ge2$。这里统一[阈值差的两种情形](../response/alternative.md)与[有序退去](period.md)。统一所付的代价是增加长键的系数，并在全段发散时允许只取正下密度的二进尺度。温度积分一律没有额外的权，不用判断某个发散点附近是否还有发散点。

## 有限检验

取 $R=2^j$，普通偶立方周期边长 $n=4R$，
$$
        u_j=R^{-9/5},\qquad u_{j+1}\le u\le u_j.
$$
用[两处薄壳](../response/channel.md#同时检验最近邻与长键)及[不读温度和磁场的核](../response/parameter.md)，取任意固定内半径幂 $0<c<1/3$，精度六，并用[两个对称小盒](../response/offset.md#结论)的位移 $z$。只把测试中长键的系数改为 $R^{-2/3}$，即
$$
   W_{R,z}=3\left(R^{-2/3} B_0\cdot B_z-C_0\right).
$$
对预定正紧温区中的 $a<b$，用有限周期每点增压 $P_n(\beta,h)=u$ 定场 $h=b_{\beta,n}(u)$，$M_n=\partial_h P_n$。设
$$
   J_j(a,b)=\frac1{\log(u_j/u_{j+1})}
      \int_{u_{j+1}}^{u_j}\mathbb E_z\int_a^b
       \frac{\langle W_{R,z}\rangle_{\beta,h,n}
                     -\langle W_{R,z}\rangle_{\beta,0,n}}{hM_n}
                                        \,d\beta\,\frac{du}{u}.
$$
有以下三个结论。

1. $a\in\mathcal D_N$、$b\notin\mathcal D_N$ 时，
   $\liminf_j J_j(a,b)/\log(1/u_j)\ge 3/16$。
2. $m_*(a)>0$、$m_*(b)=0$、$N\ge3$ 时，
   $\liminf_j J_j(a,b)/\log(1/u_j)\ge 7/142$。
3. 若 $m_*(\beta)=0$ 且 $\beta\in\mathcal D_N$ 在 $[a,b]$ 内具有正测度的共同解集，则某个 $c_{a,b}>0$ 满足
   $$
         \boxed{\qquad
            J_j(a,b)\ge c_{a,b} R^{1/120}
                       \quad\text{在正下密度的二进尺度上}.
              \qquad}                                             \tag{1}
   $$

第三项中允许区间内的其余温度有序。第一项和第二项也都只限两端。因此只在整个 $[a,b]$ 无磁化、左端发散时，若能给出 $\limsup_j J_j(a,b)/\log(1/u_j)<3/16$，就可排除这样的区间。确实若阈值分开，遇到可和点时以它为右端用第一项，否则用第三项。此检验中的增长在有序内部也会出现，不能把这种上界扩到每个正紧区间来排除重入。见末节。

## 带内一致的负部费用

记 $q=hM_n/u\in[1,2]$，$A=u/h$，$D_{z,n}$ 是原图点积在位移 $z$ 的真实增量。由[有限周期公式 (3)](../response/finite.md#有限体积导数)更换系数后的版本，内层温度被积量在位移平均后为
$$
       \partial_\beta\log b_{\beta,n}(u)
              +\frac{3\,\mathbb E_z D_{z,n}}{R^{2/3}hM_n}
              +O(R^{-6}/u).
$$
由[周期压强误差 (2)](../rootwave/strip.md#实场中两张相隔的整层与周期压强的绝对误差)，
$$
               b_{\beta,n}(u)/b_\beta(u)=1+o(1)
$$
在带内及所用温区一致，因 $n^{-2}\log^2 n=o(u)$。这一步只比较反函数。对数导数的温度积分精确给两端相减，因此一般至多损失 $O(\log R)$。对第一和第二项的端点，按[四倍周期的两端估计](period.md#两端检验)给出相应的对数下界。

在 $B=Q_{R/8}$ 上按[球面网](period.md#两端检验)积分，保留尾项的大小，得到
$$
          \langle|\bar s_B|^2\rangle_{\beta,0,n}
                 \le A^2\left(1+C\frac{\log R}{R^3 u}\right).
$$
此处网距取 $R^{-2}$，网点数 $O_N(R^{2N})$，于 $t-1=(2N+2)\log R/(|B|u)$ 分开积分。两盒的有场平均点积至少为 $M_n^2$，故
$$
 \begin{aligned}
   \frac{3\,\mathbb E_z D_{z,n}}{R^{2/3}hM_n}
      &\ge \frac{3M_n^2}{R^{2/3} hM_n}(1-q^{-2})
                          -C\frac{\log R}{R^{11/3}u^2}\\
      &\ge \frac{3u}{R^{2/3}h^2}\,
                         \partial_{\log u}\log\frac{u}{b_{\beta,n}(u)}
                          -C R^{-1/15}\log R.                      \tag{2}
 \end{aligned}
$$
用 $A\le1$、$q-q^{-1}\ge 1-1/q$。最后的导数非负，故两端情况均已得证。

## 留下发散点的正斜率

设第三项的共同解集为 $E$。对 $\beta\in E$，由[全分量弱场下界](../disorder/average.md)有 $h\lesssim u^{11/16}$，在 (2) 得到
$$
                 u/(R^{2/3}h^2)\gtrsim R^{27/40-2/3}=R^{1/120}.
$$
只在此集保留正项，先对 $\log u$ 积分，再取 $\beta$ 积分。与[斜率相加](slope.md#在压强反函数上换周期)相同，记
$$
   L_j=\frac1{\log(u_j/u_{j+1})}
            \int_E \log\frac{u_j/b_\beta(u_j)}
                              {u_{j+1}/b_\beta(u_{j+1})}\,d\beta .
$$
有 $0\le L_j\le |E|/2$，$J_j(a,b)\ge cR^{1/120}(L_j-o(1))-C\log R$。在 $E$ 上有一致弱场幂 $u/b_\beta(u)\lesssim u^{3/64}$，三分量起由[终点幂](../anisotropy/combine.md)，二分量用无磁化点不超过磁化起点及[起点幂 (3)](../response/cut.md#结论)。因而逐项相消后 $L_j$ 的算术平均下极限至少为 $3|E|/64$。取 $L_j\ge3|E|/128$ 的各档即得 (1)。

选两指数的条件为，若改用 $u_j=R^{-p}$、长键系数 $R^{-s}$，则 $p<2$、$2p-3<s<3p/8$ 即可，另取 $s>0$。前两条分别使周期误差与负部无影响，最后一条使正斜率留下严格幂。
## 有序内点的干扰

若 $[a,b]$ 是有序集的非退化紧子区间，则
$$
                         J_j(a,b)\gtrsim_{a,b} R^{7/30}.
$$
确实在本页的增压带内，$h\asymp u\asymp R^{-9/5}$。由[有序压强修正 (2)](../thermal/correction.md#结论)，$P_\beta(h)\ge m h+c h^{3/2}$，其中 $m=m_*(\beta)$。周期 $n=4R$ 是二的幂，[零场周期偏差 (1)](../thermal/casimir.md#结论)给 $p_n(0)-p(0)\lesssim n^{-3}\log n$ 及零场整盒磁化平方均值 $\le m^2+C/n$。由[实场周期压强 (2)](../rootwave/strip.md#实场中两张相隔的整层与周期压强的绝对误差)，$p_n(h)\ge p(h)$。故
$$
         M_n\ge P_n(h)/h\ge m+c\sqrt h-C n^{-3} h^{-1}\log n
                                              \ge m+c'\sqrt h .
$$
按[周期小盒红外比较](../response/offset.md#对周期磁化长度作上界)，两个小盒的零场点积期望至多为 $m^2+C/R$。于是 $\mathbb E_z D_{z,n}\gtrsim\sqrt h$。长键项已至少为 $c R^{9/10-2/3}$，对数导数的温度积分在该紧区间有界。故上述增长确实还会来自有序内部的平方根场修正。
