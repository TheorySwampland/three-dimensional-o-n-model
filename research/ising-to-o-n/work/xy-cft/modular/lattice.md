# 在正欧氏时间的格点上测末端分数差分

**研究推导，待复核。** 固定三维自由 XY 在 $\beta_\chi$ 的同一条磁场收敛列，假设其极限精确尺度协变，$1/2<\Delta<1$。本页把[一条光线上的检验](packet.md)改写成只用普通零场自旋相关的有限和。每次只测一张固定表，其余限制是一个正性的估计，尚未取得。

## 所需的一个实数

令 $\alpha=1-\Delta$，取实时间磁词，字母可限到
$$
         A_j=\int g_j(t)\phi^{c_j}(t,y_j)\,dt,
     \qquad g_j\in C_c^\infty((|y_j|,\infty),\mathbb R).
$$
即每枚字母都在开放未来锥内。形式自伴多项式 $P$ 的末端读数是
$$
    \mathcal L(P)=\Im\left(i e^{i\pi\Delta/2}
                   \langle P\Omega,H^\alpha\phi^1(0,0)\Omega\rangle\right).
                                                                         \tag{1}
$$
配对用光滑能量向量对逐带点向量，$H$ 是物理时间生成元。**只须对每个有限复多项式 $B$ 有 $\mathcal L(B^*B)\ge0$**，就能推出全词共形。事实上 $\mathcal L(1)=0$，用 $B=1+tP$ 取两种实 $t\to0$ 得 $\mathcal L(P)=0$。支撑在未来锥内的一次时间平移保持测试类，所以这正是[时间轴反演式 (5)–(6)](packet.md#还原类时相位)的条件。反向，时间轴相位亦给 $\mathcal L(P)=0$。只测奇次数 $P$ 即可，内旋转使其余次数自动消失。

由[点二次型及能量带界](local.md#两端留白)，在空间固定一点后涂抹时间，仍有那里逐带任意次幂衰减的估计，常数只用时间测试。空间变量的平移由能量带上的酉群连续作用。故每个字母可用空间近似单位在任意光滑能量向量上逐个逼近，所有有限词亦然。反过来，一般紧支测试可将空间分割足够细，按相同带界用 Riemann 和逼近。以上字母已足够。

## 有限原格公式

记格距为 $a$，格点点腿 $S_a^c(z)=s_{z/a}^c/b(a)$，$z\in a\mathbb Z^3$，用[同一方差单位](../normalization.md)。给 $P=B^*B$，取 $n$ 不小于其中最长词的次数且 $n\ge1$。固定整数 $m\ge2$，令
$$
  \epsilon=(1+\log m)^{-1},\qquad n_a=\lfloor\epsilon/a\rfloor .
$$
先固定 $m$ 再沿原列取 $a\downarrow0$，因而 $n_a>0$。定义普通多项式
$$
 \begin{aligned}
      b_{m,\tau}(u)
        &=\sum_{\ell=1}^m {m\choose\ell}u^\ell(1-u)^{m-\ell}
                                (\ell/m)^{-i\tau/\epsilon},\\
      d_m(u)&=\epsilon^{-\alpha}\sum_{k=0}^m
                                (-1)^k{\alpha\choose k}u^k .
 \end{aligned}                                                         \tag{2}
$$

对长度 $l\ge1$ 的一个词 $A_1\cdots A_l$，写 $t_{l+1}=0$。展开下式取系数
$$
 \prod_{j=1}^{l}\big[u_j b_{m,t_{j+1}-t_j}(u_j)\big]\,d_m(u_l)
              =\sum_{\mathbf r} c_{\mathbf r}(t)
                               \prod_{j=1}^l u_j^{r_j}.               \tag{3}
$$
每个 $r_j\ge1$。取空间点 $y_j$ 的任意最近格点 $y_{j,a}$，令 $k_1=0,\ k_{j+1}=k_j+r_j n_a$。以这个词的读数为

$$
 V_{a,m}(A_1\cdots A_l)=\sum_{\mathbf r}
    \left(\int c_{\mathbf r}(t)\prod_{j=1}^l g_j(t_j)\,dt_j\right)
    \mathbb E\!\left[\left(\prod_{j=1}^l
               S_a^{c_j}(a k_j,y_{j,a})\right)
                     S_a^1(a k_{l+1},0)\right].                        \tag{4}
$$

空词读数取零。系数积分只涉及 $g_j$ 的有限个已知 Fourier 值。按 $P$ 的词系数复线性相加。**格点充分条件**为
$$
       \liminf_{m\to\infty}\lim_{a\downarrow0}
          \Im\{i e^{i\pi\Delta/2}V_{a,m}(B^*B)\}\ \ge0
                         \qquad(\text{每个固定 }B).                    \tag{5}
$$
格距极限只取原列。外层亦可沿任意无界整数子集。这里正时间间隙没有一次需要负步转移。系数有符号且绝对和可能很大，未把它们当成原格正权重。

## 为什么外层极限存在

[分离磁矩的局部一致收敛](../../ward/flux/chart.md)给 (4) 的内层极限，即依次用 $\phi^{c_j}(0,y_j)$ 插入，间以 $e^{-\epsilon r_jH}$，最后一腿 $\phi^1(0,0)$ 接真空，最左也与真空配对。每一步普通多项式代入 $u=e^{-\epsilon H}$。与之比较的精确表达把每个 $b_{m,\tau}(u)$ 换成 $e^{i\tau H}$，将 $d_m(u)$ 换成 $H^\alpha$。仍保留 (3) 每个间隙的 $e^{-\epsilon H}$。此时积分给
$$
  \langle\Omega,A_1 e^{-\epsilon H} A_2 e^{-\epsilon H}\cdots
                         A_l e^{-\epsilon H}H^\alpha\phi^1(0,0)\Omega\rangle .
$$
从左往右在真空一侧依次应用伴随字母与热算子，光滑能量范数下收敛到 $P^*\Omega$ 的对应词，故去掉 $\epsilon$ 后求和给 (1) 中的复配对。

剩下只需证明多项式替代的误差趋零。标量上 $|b_{m,\tau}(u)|\le1$ 在 $0\le u\le1$ 成立，并且
$$
 \sup_{0<u\le1}\sqrt u\,|b_{m,\tau}(u)-u^{-i\tau/\epsilon}|
       \le C(1+|\tau|/\epsilon)m^{-1/2}.                              \tag{6}
$$
令 $Z$ 为二项比例，均值 $u$。事件 $|Z-u|\le u/2$ 上用相位差不超过 $2|\tau||Z-u|/(\epsilon u)$，其余用 $2$ 乘概率，应用 $\mathbb E|Z-u|\le\sqrt{u/m}$。这也涵盖零次数项被舍掉的情形。再有
$$
 \sup_{0\le u\le1}
    |d_m(u)-\epsilon^{-\alpha}(1-u)^\alpha|
                  \le C_\alpha\epsilon^{-\alpha}m^{-\alpha},           \tag{7}
$$
因为 $|{\alpha\choose k}|=O_\alpha(k^{-1-\alpha})$，由逐项比值或 Gamma 商可得。

先替换 $b_{m,\tau}$，再应用 (7)。每条链路把 $u^{1/4}$ 留给左右相邻两枚点场，余下的 $u^{1/2}$ 支付 (6)。[两端热因子估计](local.md#两端留白)给每枚点场的代价 $C\epsilon^{-\Delta}$，两端可在真空上补热因子。于是 $l\le n$ 时这两步的总代价至多
$$
 C_P\epsilon^{-(n+1)\Delta-\alpha}
                 \big[(1+\epsilon^{-1})m^{-1/2}+m^{-\alpha}\big]=o(1).
$$
最后 $\epsilon^{-\alpha}(1-e^{-\epsilon H})^\alpha\to H^\alpha$，受 $H^\alpha$ 控制。此时所有实时间相位已精确，先做时间涂抹，左侧词向量在各光滑能量范数一致有界，故逐能带支配收敛即可。这一步若只用粗糙热界会产生额外发散因子。

结论是 (5) 左侧总有极限，恰为 $\mathcal L(B^*B)$。该推导还可将时间间隙固定成一套有理数并取向量测试稠密子族。它没有使用格点逆转移的空间局域性，也没有允许格距与 $m$ 在没有误差界时任意联动。
