# 归一热响应在虚频边界的值

**研究推导，待复核。** 用[实频与虚频判据](response.md)的全格 XY 记号。对固定 $0<\beta<\beta_\chi$，令 $L_\beta(s)=\sum_n e^{sn} H_n$，$0\le s<m=m(\beta)$，
$$
        D_\beta(s)=\frac{\dot L_\beta(s)}{L_\beta(s)^2},\qquad
        D_\beta(0)=\chi'/\chi^2 ,
        \qquad a(\beta)=\lim_{n\to\infty}e^{mn}H_n .
$$
点表示先在固定 $s$ 对逆温求导。本文中的 $D_\beta$ 为归一导数，与[实空间的倍增差](spread.md)有别。

## 无条件的边界公式

在任一紧逆温区间 $I\subset(0,\beta_\chi)$，有
$$
       \boxed{\qquad D_\beta(v m(\beta))
                  \ \xrightarrow[v\uparrow1]{\ w^*\ L^\infty(I)\ }\
                   -\frac{m'(\beta)}{a(\beta)} .\qquad}             \tag{1}
$$
例如对任意 $b<c$ 在 $I$ 中，右端在 $[b,c]$ 的积分为
$$
             \int_{m(c)}^{m(b)}\frac{dr}{a(m^{-1}(r))}.
$$
这里不假设质量原子与其余谱之间有空隙，也没有断言逐个温度的边界极限。

事实上 $H_n=\int u^{|n|}d\rho_\beta(u)$ 在 $[0,e^{-m}]$ 有上端质量 $a\ge1$。对 $s\uparrow m$，记 $d=m-s$，则
$$
 d L_\beta(s)\longrightarrow a,\qquad
 d^2\partial_s L_\beta(s)\longrightarrow a .
$$
用 $e^{mn}H_n\downarrow a$ 及两个几何和即得，负层贡献有界。比值 $\partial_s L_\beta/L_\beta^2$ 在 $I$ 上一致有界，因为 $H_n\le H_0 e^{-m|n|}$、$L_\beta(s)\ge a/(1-e^{-d})$。由[积分后求层导数](response.md#频率移动与热差)，对 $0<v<1$，
$$
     \frac{d}{d\beta}\frac1{L_\beta(v m)}
       = -D_\beta(v m)-v m'\frac{\partial_s L_\beta(v m)}
                                        {L_\beta(v m)^2}.
$$
左边原函数在 $I$ 上一致趋零，右边第二项由[磁质量局部 Lipschitz](inversion.md)有界并几乎处处趋于 $-m'/a$。又 $D_\beta(v m)$ 一致有界，由卷积上盖即得。先用紧支光滑测试，再用 $L^1$ 稠密性，得到 (1)。

## 一项弱比较及其后果

以下额外假设存在 $C$，对充分近临界的每对 $b<c<\beta_\chi$，
$$
 \boxed{\qquad
     \lim_{v\uparrow1}\int_b^c D_\beta(v m(\beta))\,d\beta
          \le C\left(\frac1{\chi(b)}-\frac1{\chi(c)}\right).
 \qquad}                                                           \tag{2}
$$
$\chi(b)$ 在本页以**逆温**为自变量。由 (1)，这等价于 $-m'/a\le C\chi'/\chi^2$ 几乎处处。任一固定列 $v_j\uparrow1$ 上的统一比较 $D_\beta(v_j m)\le C D_\beta(0)$ 已足够。输入尚未证明。与[单个加倍点的测试](response.md#命题)相比，此处要求延伸到边界，但只查加权平均，而不要求先证明 $s_\beta$ 处的比较。

若还假定[实频量](response.md#命题) $P_T\le C_1$ 在大二进 $T$ 上成立，则
$$
  \boxed{\qquad
    c X_T\le \chi(b(2T))-\chi(b(T))\le C' X_T\qquad}                \tag{3}
$$
对这些 $T$ 成立，$X_T$ 为临界盒和，$b(T)=m^{-1}(1/T)$。从而全体大实数 $T$ 上 $\chi(b(T))\asymp X_T$。确实，层谱中质量 $m$ 的原子在按磁化率归一后占 $a\coth(m/2)/\chi$，给
$$
       \frac{a}{m\chi}\lesssim m^2 \xi_2^2
                    \lesssim\chi P_T/X_T ,
        \qquad b(T)\le\beta\le b(2T).
$$
最后一步是[实频 (7)](response.md#一枚频率把磁化率加倍)。用 (2) 的逐温度等价式得
$-m'/m\lesssim P_T \chi'/X_T$，积分即得下界。上界由[整层尾](limit.md#同一格距和磁单位)。若从[局部热差](spread.md)等其它路径已有同列磁化率比较，则在下节中可以去掉实频假设。

## 每个参数处的可见质量

现在保留 (2)，在任意给定的格距列 $R\to\infty$ 上只再要求
$$
       \liminf_R \frac{\chi(b(R/\mu))}{X_R}>0
                  \qquad\text{对每个固定 }\mu>0 .                  \tag{4}
$$
不要求临界无接触项。记 $a_R(\mu)=a(b(R/\mu))$，$J_R(\mu)=X_R/\chi(b(R/\mu))$。在每段 $0<u<v<\infty$，(1)–(2) 给
$$
 \boxed{\qquad
        \int_u^v\frac{X_R}{R a_R(\mu)}\,d\mu
                         \le C \big(J_R(v)-J_R(u)\big).
 \qquad}                                                            \tag{5}
$$
$J_R$ 为不减函数。取移动温度时，$a_R$ 只是层谱原子，不先假设它也单调。

在每个 $u>0$ 处，即使只沿子列有热磁矩收敛，仍有**分离磁读数非零，且可见质量 $M_u=u$**。若对整个正参数轴同时有热磁矩收敛，写 $J=\lim J_R=1/\nu_\mu(\mathbb R^3)$ 为极限表，$\sigma_u$ 为[热层质量谱](limit.md#一个二阶矩与一个层谱检验)，则在每个 $u$ 的右下导数 $D_+J(u)=\liminf_{v\downarrow u}(J(v)-J(u))/(v-u)$ 有限处，
$$
          \boxed{\qquad
             \sigma_u(\{u\})\ \ge\ \frac{2}{C u\,D_+J(u)} .
          \qquad}                                                    \tag{6}
$$
右下导数实际上严格正。尤其几乎每个 $u$ 的极限层谱保留原子。不能由此推出原子在所有参数上都有一致下界。

证明取 $u<v$。令 $t>0$，对第 $\lceil Rt\rceil$ 层及其右边尾求和。由逆温次序和原子，对于 $u\le\mu\le v$，
$$
 \frac1{X_R}\sum_{n\ge\lceil Rt\rceil}H_n\big(b(R/u)\big)
       \ge \frac{a_R(\mu)}{X_R}\frac{\exp(-v\lceil Rt\rceil/R)}
                                             {1-\exp(-v/R)}.
$$
取 $\mu$ 上的上确界，用 (5) 以区间上的调和平均下盖。$R\to\infty$ 后左端收敛到
$\tfrac12\int_{[u,\infty)}e^{-Et}\,d\sigma_u(E)$，因为 $t>0$ 排除接触项，位移测度在非零层无原子。故
$$
    \frac12\int_{[u,\infty)}e^{-Et}\,d\sigma_u(E)
       \ge \frac{e^{-vt}}{C v}
              \liminf_R\frac{v-u}{J_R(v)-J_R(u)} .                   \tag{7}
$$
由 (4)，右侧对每个固定 $v>u$ 为正。先令 $t\to\infty$ 读指数率得 $M_u\le v$，再令 $v\downarrow u$ 及用 $M_u\ge u$ 得等号。若有共同极限，(7) 右端可直接写成 $e^{-vt}(v-u)/(Cv(J(v)-J(u)))$，且分母之差不能为零。先在固定 $t$ 令 $v\downarrow u$ 取右下导数，后乘 $e^{ut}$ 令 $t\to\infty$，得 (6)。单调函数的有限导数几乎处处存在。

这一步利用了比目标稍高的**整段原格质量**的谱权，不需要先把目标温度自己的原子留数下界做成点态估计。由[磁荷谱底](limit.md#不借用粒子极点的谱底)，磁记录中各非零电荷的谱底此时恰为 $|q|u$，两个中性去真空部分均为 $2u$。
