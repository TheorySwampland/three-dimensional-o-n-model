# 一枚磁端删除时的反向增量

**研究推导，待复核。** [逐根的正向增量](deletion.md)用 $U_h$ 读取。以下给出 $V_h$ 的反向增量。在磁端抽样的平均下，两种增量在同一格点上都有同一确定极限，反向项在一阶绝对均值中收敛。关键是用强场条件下的真实横向坐标，把两种对数导数的和预测到下一阶。

## 结论

采用[删除一枚磁端](deletion.md#结论)的设定，三维最近邻、固定有限 $N\ge3$、周期磁化率端点、W 及可积二荷牛顿纪录。记 $p=G*f$，$Ph=G*(fh)/p$，$d\nu=fp\,dx$。全篇采用[单侧实源](deletion.md#单侧实磁源)的约定，把 $b_i$ 固定成
$$
                b_i=\frac{r_i f(i/R)}{R^3\sqrt{g_R}},
$$
因此 $A$ 及 $V_h$ 在这里已去除原来的 $\tau$ 倍率。对每个实光滑测试 $h$，有
$$
  \boxed{\quad
     \lim_{m\to\infty}\limsup_R
       \mathbb E_m\sum_j
          \left|\sum_i h_i A_{ij}(n)-\mu_j(n) Ph(j/R)\right|=0 .
        \quad}                                                      \tag{1}
$$
这里 $R$ 之前先取偶周期热力学极限。$h_i=h(i/R)$，$\mu_j=u_j/m$。在双向正的定向分配下，$m\ge1$ 时和式也就是
$$
          B(n)=\sum_j\mu_j(n)
             \left|m[V_h(n-e_j)-V_h(n)]-Ph(j/R)\right|.
$$
等价性由[反读 (2)–(3)](coupling.md#两种转移)得到。取 $h=1$ 特别给出列质量和磁端位置概率的总变差逼近。

## 实源预测

先用 $tZ_f$ 的单侧波函数，$n$ 的总电荷 $m$ 在格距极限后有均值 $t^2$ 的 Poisson 分布。按[单侧实源](deletion.md#单侧实磁源)记电荷律、自旋律、取像为 $\mathbb P_t,\langle\ \rangle_t,\mathcal U_t$。源仅改变读数的背景，不改变 $U,V,A$ 中采用的 $b$。置 $g=fh$，并记
$$
 \begin{aligned}
    \widehat Z_g&=Z_g-tG(f,g),\qquad
    \widehat Z^-_g=Z_g^--tG(f,g),\\
    X_g&=\mathcal U_t\widehat Z_g=U_h/t-tG(f,g),\\
    Y_g&=\mathcal U_t\widehat Z^-_g=t(V_h-G(f,g)).
 \end{aligned}
$$
以下先送格距，再送 $t$ 到无穷。$X_g,Y_g$ 的二阶矩一致有界，由取像收缩及固定 $t$ 的磁高斯极限即可。对支于 $\mathcal O=\{f>0\}$ 的光滑紧支窗 $a$ 同样写 $X_a,Y_a$，只须在上式中取 $h=a/f$。

先令 $g$ 支于 $\mathcal O$ 的紧子集，取 $v=g/p$。由[平面平方与真实乘法](curvature.md#用真实变量乘法)，有只读平面外真实坐标 $y$ 的 $H_{R,\epsilon}(v)$ 使
$$
   t(\widehat Z_g+\widehat Z_g^-)=
        H_{R,\epsilon}(v)-Q_{v,\epsilon}+o_{R,\epsilon}(1),\qquad
   Q_{v,\epsilon}=\int v(x)
       \left[\widehat Z_{\varphi_{\epsilon,x}}\,
             \widehat Z^-_{\varphi_{\epsilon,x}}
              -G(\varphi_{\epsilon,x},\varphi_{\epsilon,x})\right]dx .  \tag{2}
$$
$\varphi_{\epsilon,x}$ 是支在 $\mathcal O$ 的实光滑近似单位。和[真二荷两步](jump.md#消去一次项)相同，固定 $t$ 先送格距再送 $\epsilon\downarrow0$ 时误差在任意固定阶矩下消失。$Q_{v,\epsilon}$ 在该极限中有不依赖 $t$ 的任意固定阶矩上界。因为真实的平面磁场去掉外场的平移后仍为同一份零均值复高斯，核平方局部可积。平面外的秩一权不改这项极限。

因而对每个固定的 $a$，可以选只读 $y$ 的 $S_a$，使
$$
             \widehat Z_a+\widehat Z_a^-=
                            S_a+O_{L^4(\langle\ \rangle_t)}(t^{-1}).
                                                                    \tag{3}
$$
只须在 (2) 用 $a/p$ 取 $v$，固定 $t$ 选足够小的平滑度后，将 $H$ 除以 $t$。$S_a$ 可以依赖 $R,t$，在所用的极限中四阶矩有界。

取像后，乘 $S_a$ 可直接移到外面。于是由[正荷两阶式 (2)](deletion.md#正荷的多次导数与一枚负荷)，写 $a=fl$，
$$
 \begin{aligned}
     \mathcal U_t(\widehat Z_a\widehat Z^-_a)
             &= S_a X_a-\mathcal U_t(\widehat Z_a^2)+O_{L^2}(t^{-1})\\
             &= S_a X_a-X_a^2+\frac m{t^2}D(l,l)+O_{L^2}(t^{-1}),\\
     \frac m{t^2}D(l,l)&\longrightarrow G(a,a)
                                          \quad\text{依概率}.
 \end{aligned}                                                       \tag{4}
$$
第一行的误差由 (3)、Hölder 及二阶收缩得到。特别，不需要先有 $Y_a$ 的高阶矩或两枚负荷导数的界。

## 一步以前和以后

用 [插入权](coupling.md#固定一张表) 取有限测度
$$
                 dI(i,n,y)=v_i(n)\,d\mathbb P_t(n,y).
$$
其起点表边缘相对 $\mathbb P_t$ 的密度是 $V_1$，终点 $n+e_i$ 的边缘密度是 $m/t^2$，此时 $m$ 取终点总电荷。后者是[单步移位](deletion.md#取回删除时的条件方差)的精确等式。这两份密度在所用极限下都于二阶均方趋到一，因 $Y_f$ 的二阶矩有界且 $V_1=1+Y_f/t$。不特别区分有限测度或将它按总质量归一后所说的依概率收敛。

记 $\Delta_i F=F(n+e_i,y)-F(n,y)$。我们先得到
$$
                         t\Delta_i(X_g+Y_g)\to0
                                \quad\text{于 }I\text{ 依概率}.      \tag{5}
$$
在 (2) 两边取像，并比较一步前后。$H_{R,\epsilon}(v)$ 在该步不变。先固定 $t$ 时，(2) 的误差可取到任意小，故只须处理 $\mathcal U_t Q_{v,\epsilon}$。可在此项先把平滑度换成固定的小值，再用有限点求积，最后送 $t$ 到无穷。理由是任意两份平滑度下的差及求积误差，均在真实自旋上的定心磁窗空间用二阶范数估计。固定平滑度及求积网格取格距极限后，这些界与 $t$ 无关。取像收缩和两端边缘密度的一致二阶界，允许将它们同时传到两端。此步不需要 $H_{R,\epsilon}$ 自身有与 $t$ 无关的界。

故只需逐份处理 (4) 的第一项。$S_a$ 在一步不变。$X_a$ 的变化至多为 $\|l\|_\infty/t$，因为插入一枚时 $u_j$ 的总增加是一且各处非负。最后一项 $\frac m{t^2}D(l,l)$ 在两端都趋于同一个常数。其余读数在两端均紧，这就给出 (5)。

而 $t\Delta_i X_g=\Delta_i U_h$ 按[正向增量 (1)](deletion.md#结论)于 $I$ 下与 $Ph(i/R)$ 之差趋零。确切地说，这里只需该页的 Poisson 版本 (5)，在终点用 $m/t^2$ 密度即可。因此
$$
                  t^2[V_h(n)-V_h(n+e_i)]-Ph(i/R)
                                     \to0 \quad\text{于 }I\text{ 依概率}.
                                                                    \tag{6}
$$

对 $h\ge0$，(6) 中的第一项非负，积分精确等于
$$
       \mathbb E_t\left[\mathbf1_{m>0}\sum_{i,j} h_i A_{ij}(n)\right]
                    =\mathbb E_t[\mathbf1_{m>0} V_h]\longrightarrow a_h.
$$
这里用终点密度及 $A_{ij}(n)=u_j(n)[v_i(n-e_j)-v_i(n)]$，$m=0$ 的质量趋零。另一方面 $Ph(i/R)$ 有界，其积分等于 $\mathbb E_t V_{Ph}\to a_h$，因为 $\nu$ 是 $P$ 的不变律。于是两者较小者的积分也趋到 $a_h$，得到 (6) 的一阶绝对均值版本。改用终点表后，用 $m/t^2\to1$ 去掉 $Ph$ 前的该因子，得到
$$
                  \mathbb E_t[\mathbf1_{m>0} B(n)]\longrightarrow0 .  \tag{7}
$$
带号 $h$ 用两个非负窗相减。若不要求 $g$ 支在 $\mathcal O$ 的紧子集，用内部紧支截断逼近。对所遗漏的非负部分 $l$，$\mathbb E_t B$ 的对应误差至多为 $\mathbb E_t[V_l+\sum_i\mu_i Pl(i/R)]$，第二项在零枚取零。极限为 $2\int l\,d\nu$，可趋零。

## 相邻编号数

为了由 (7) 回到 (1)，证明
$$
            \limsup_R|\mathbb E_m B-\mathbb E_{m-1} B|
                                       \le C_h/\sqrt m \qquad(m\ge2).
                                                                    \tag{8}
$$
$B\le\|h\|_\infty(V_1+1)$，故固定 $m$ 的格距极限中有与 $m$ 无关的二阶矩上界。
按[删除一枚的密度](deletion.md#去掉磁端数的随机化)，将 $\mathbb E_{m-1}$ 换成先抽 $m$ 枚再按 $\mu_l$ 删一枚时，密度是 $V_1/\mathbb E_{m-1}V_1$，其与一的二阶距离为 $O(1/\sqrt m)$。因此只须控制同一表的一步变化。

在 $m$ 枚表 $n$ 定义行概率
$$
           d_j^i(n)=u_j(n+e_i)-u_j(n),\qquad A_{ij}=v_i d_j^i .
$$
有逐表的一致上界
$$
     \sum_l\mu_l(n)\sum_j |d_j^i(n)-d_j^i(n-e_l)|\le C/\sqrt m .
                                                                    \tag{9}
$$
事实上在 $m+1$ 枚表 $n'=n+e_i$ 取[相邻阶比较](deletion.md#去掉磁端数的随机化)的
$$
       q_{il}=\frac{C_{n'} C_{n'-e_i-e_l}}
                    {C_{n'-e_i} C_{n'-e_l}},\qquad
       \mu_l(n)=\frac{m+1}m\mu_l(n') q_{il}.
$$
所引页的对数导数估计对每一份逐点模至多一的方向有相同的常数。因为只用了该方向的上确界控制实根及导数，在固定 $n',i,l$ 后可沿差值的符号取导，得
$$
        q_{il}\sum_j |d_j^i(n)-d_j^i(n-e_l)|
                                         \le C\sqrt{1-q_{il}} .
$$
再用 $\sum_l\mu_l(n')(1-q_{il})=1/(m+1)$ 即为 (9)。

删去 $l$ 时 $v_i$ 增加，按[反向鞅 (3)](coupling.md#两种转移)以 $\mu_l$ 平均后的增加量为 $v_i/(m-1)$。故由 (9) 得
$$
       \sum_l\mu_l(n)\sum_{ij}
               |A_{ij}(n)-A_{ij}(n-e_l)|\le C V_1/\sqrt m .
$$
并且 $\sum_j|\mu_j(n)-\mu_j(n-e_l)|\le2/m$，因为 $u_j$ 逐点不增且只减掉一份总量。因此比较 $B$ 中两份表后得到 (8)。

现在如[去掉磁端数的随机化](deletion.md#去掉磁端数的随机化)，在均值 $m=t^2$ 的 Poisson 分布中取宽度 $c\sqrt m$ 的区间，(7)、(8) 给出 (1)。任意定向时仍可取双向正的逼近，由于 (1) 的形式只需读取 $A,\mu$ 而不要求所有删一枚的格点都可达，固定图用非负积分的 Fatou 即够。
