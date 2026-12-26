# 确定桥数的实磁窗鞍点与全部端点

**研究推导，待复核。** 取[整数局部极限](integer.md)的三维最近邻零场单位球面、固定有限 $N\ge3$、偶周期磁化率端点的周期热力学极限、W 及可积二荷纪录。确定 $m$ 使 $2\tau m\to s\in(0,\infty)$。这里不对 $m$ 取平均。主窗、指定桥和实际位置都用[再加同阶条数的桥](erase.md)的单位。以下只用一个旧块。

## 表与噪声的共同密度

取下列一种读法，已用轴数记为 $k$，剩余轴数 $n=N-k$。

* $k=1$。把全部 $2m$ 个实际端点均匀打乱。
* $k=2$，要求 $N\ge4$。用 $z=(Y^1+\mathrm iY^2)/\sqrt2$ 和共轭的两个标签，将 $m$ 个起点和 $m$ 个终点分别独立打乱。

以 $I$ 表读出的表，$\sigma$ 表同样多的位置都按 $\pi_i=v_i^2$ 独立抽取的概率。单层乘积标号写作 $V_I$，$p_m$ 为 $m$ 条指定桥的总质量，置
$$
          L_m(I)=\frac{\mathbb E V_I}{c_m p_m\prod_{i\in I}v_i},
         \qquad c_m=
           \begin{cases}
              (2m-1)!!&k=1,\\
              m!&k=2 .
           \end{cases}
$$
这是 $\mathcal P_m$ 下该表相对于 $\sigma$ 的密度，按[标号匹配](erase.md#只在一侧读实际位置)。旧轴记为 $A$，其余为 $B$。
给定 $I$，用 $\nu_I$ 及 [报告 $F_{I,\beta}(y,w)$](catalog.md#端点和条件概率)，对平面使用[两种荷](erase.md#允许平面标签的条件报告)的版本。$\beta\ge0$ 固定，$\gamma$ 为余模报告的标准高斯。写
$$
                 R_s(y)=\mathcal L((\sqrt s,y))/\mathcal L(\sqrt s).
$$

取单层的空间正交本征列 $v_j$，$\ell_j$ 为对应极限特征值。在 $j\ge2,\ \ell_j>0$ 上设 $h_j(i)=v_{j,i}/v_i$。这些函数在 $\pi$ 下中心化、正交归一，每个固定 $j$ 都一致有界。置
$$
      C_j=\frac1{\sqrt{2m}}\sum_{i\in I}h_j(i),\qquad
      D_j=\frac1{\sqrt{2m}}\!
             \left(\sum_{i\in I_+}h_j(i)-\sum_{i\in I_-}h_j(i)\right).
$$
$D_j$ 只在 $k=2$ 定义。沿用[全图的有限前缀](../largefield/list.md#只读有限个经验坐标)，设
$$
  \begin{gathered}
    f_\lambda(z)=(1+\lambda)^{-1/2}
                    \exp\bigl(\lambda z^2/(2(1+\lambda))\bigr),\\
    \Psi_J=\prod_{\substack{2\le j\le J\\ \ell_j>0}}
                        f_{\ell_j}(C_j)
              \prod_{\substack{2\le j\le J\\ \ell_j>0,\ k=2}}
                        f_{-\ell_j}(D_j) .
  \end{gathered}
$$
则
$$
 \boxed{\quad
    \lim_{J\to\infty}\lim_{b\to\infty}\limsup_R
        \mathbb E_{\sigma}\int
      \left|L_m(I)F_{I,\beta}(y,w)
           -(\Psi_J\wedge b)(1+\beta)^{-n/2}R_s(y)L_0(w)\right|^2
                              dy\,d\gamma(w)=0 .
      \quad}                                                       \tag{1}
$$
$L_0$ 是[余模高斯密度](catalog.md#条数以外的信息消失)，只含后 $n$ 轴。这里 $\sigma$ 是固定条数的独立抽样。故 (1) 也给两层在全耦合下固定第一组总条数为 $2m$ 后，读取全部旧端点和其余轴共同报告时的总变差逼近，用 $\beta=1$、两份密度各自平方再归一即可。

## 平方积分

按[整数局部极限](integer.md#指定一个整数)记 $H,W,Z_N,\Delta$。置 $a_m=(2m)!$ 当 $k=1$，$a_m=(m!)^2$ 当 $k=2$。则
$$
  \begin{aligned}
   &\mathbb E_\sigma\int |L_m F_{I,\beta}|^2\,dy\,d\gamma\\
   &\quad=\frac{a_m}{c_m^2p_m^2}
       \left(\frac\pi{1+\beta}\right)^{n/2}\eta^n\,
        \mathbb E\left[\frac{H^{2m}}{(2m)!}
                       e^{W-H+(1-\beta)|\Delta^B|^2/4}\right].
  \end{aligned}                                                     \tag{2}
$$
确实两份 $L_m$ 消去给定 $I$ 的分母，两侧的额外位置权正好消去 $\sigma$ 的 $\prod v_i^2$。余模噪声和 $y$ 按[报告平方](catalog.md#归一常数与平方)积分。$k=2$ 时 $H^{2m}$ 展开只留两种荷各 $m$ 枚的项，给 $a_m$。

由[不重号概率 (7)](../largefield/remainder.md#停在第-m-条桥)，$p_m\to\mathcal L(\sqrt s)$。$k=1$ 时 $a_m/c_m^2\sim\sqrt{\pi m}$，$k=2$ 时该比值为一。连同
$\eta^N Z_N\to (2\pi)^{-N/2}D^N I_N^*$ 和[整数局部极限 (1)](integer.md#指定一个整数)，(2) 的极限为
$$
                    D^N(1+\beta)^{-n}
                                    \int_{\mathbb R^n} R_s(y)^2dy .
                                                                    \tag{3}
$$
另一方面，$C_j,D_j$ 的任一固定前缀在 $\sigma$ 下趋于独立标准正态，因 $\pi$ 下的正交性和有界性。故 $\Psi_J\wedge b$ 先送格距再送 $b$ 及 $J$，平方均值趋于 $D^k$，由每个 $f_\lambda$ 的高斯平方积分 $(1-\lambda^2)^{-1/2}$。于是 (3) 也是 (1) 的目标函数的平方积分极限。

## 确定幂的鞍点

取 $f,g$ 为上述前缀 $h_j$ 的固定实线性组合，$k=1$ 时令 $g=0$。以 $r=\sqrt{2m}$，用 $C(f)+\mathrm iD(g)$ 表同样的经验组合，取实指数和特征函数的乘积。在 $\sigma$ 下将位置积掉，$L_m F_{I,\beta}$ 乘 $e^{C(f)+\mathrm iD(g)}$ 后得到单层期望。具体地，再对 $w$ 用有界连续前缀测试 $\phi$，记 $\bar\phi(x)=\int\phi(w+x)\,d\gamma(w)$。则
$$
 \begin{aligned}
   &\mathbb E_\sigma e^{C(f)+\mathrm i D(g)}
                           \int L_m F_{I,\beta}(y,w)\phi(w)\,d\gamma\\
   &\qquad=
       \frac{\mathbb E\left[
           M_*^{2m} e^{h\cdot M^B-|h|^2/2-\beta |M^B-h|^2/2}
                                            \bar\phi(X^B)\right]}
                                 {(2m-1)!!\,p_m},
                 \qquad h=y/\eta,\\
   &M_*=\sum_i v_i e^{f(i)/r}
                      [Y_i^1\cos(g(i)/r)-Y_i^2\sin(g(i)/r)] .
 \end{aligned}                                                     \tag{4}
$$
在 $k=2$，两个相反荷的窗为 $v e^{(f+\mathrm i g)/r}$ 和它的共轭。$M_*$ 是所得复窗读数与共轭之和除以 $\sqrt2$，$2m$ 次幂按总荷平衡只留中间项，其系数 $\binom{2m}m/2^m$ 恰给上式的换算。$k=1$ 时方括号只使用第一轴。

给定 $y$，将 $A$ 轴共同反号，(4) 的分子等于限于 $M_*>0$ 再乘二。在此区域写
$$
        M_*^{2m}=r^{2m} e^{-r^2} e^{r M_*}
              \exp\{r^2[\log(1+(M_*-r)/r)-(M_*-r)/r]\}.
$$
最后因子至多一。先在初图加实场 $r M^1+h\cdot M^B$。在此律下
$$
 \begin{aligned}
       M_*-r &= M^1-r+o_{\Pr}(1),\\
       r(M_*-M^1)
         &=Y^1_{v f}-Y^2_{v g}
                      +\tfrac12\int(f^2-g^2)d\pi+o_{\Pr}(1).
 \end{aligned}                                                     \tag{5}
$$
由 [有号实场 (1)–(2)](../continuation/response/ising.md#单层与实场) 或[强场中心读数](../largefield/pressure.md#初始强场的重叠)，各个 $v$ 乘有界表的中心项均紧，均值用 $r v,h v$ 预报的误差趋零。将三角函数和实指数到二次项展开即得 (5)。且 $e^{r(M_*-M^1)}$ 的任一固定阶矩一致有界，因为两根新窗的系数均受常数倍 $v$ 支配，第一轴新窗的 $r v$ 配对有界，第二轴新窗若非零则未加场。应用同一实场公式，先把总场转到一轴即可。

写 $f=\sum_j f_j h_j,\ g=\sum_j g_j h_j$。$Y^1_{v f},Y^2_{v g}$ 是已读轴的余模，在极限中独立于 $M^1-r$ 和 $B$ 全部有限模式，给 (5) 的线性项方差 $\sum_j\ell_j(f_j^2+g_j^2)$。$M_*-r$ 有标准正态极限，故鞍点最后因子的积分给 $1/\sqrt2$，恰消去 $2 r^{2m}e^{-r^2/2}/(2m-1)!!\to\sqrt2$ 的常数。按 (4) 给出的极限为
$$
 \begin{aligned}
       &(1+\beta)^{-n/2}R_s(y)
         \exp\left\{\tfrac12\sum_j[(1+\ell_j)f_j^2
                                           -(1-\ell_j)g_j^2]\right\}
                           \int \phi(w)L_0(w)\,d\gamma(w).
 \end{aligned}                                                     \tag{6}
$$
其中单层磁根乘积以参数 $(\eta r,y)$ 取限，再除以 $p_m$。所有估计对 $y$ 紧集一致。

## 逼近目标函数

(6) 是固定 $J$ 时联合有限测度的 Laplace 与 Fourier 变换。先乘任何 $y$ 的非负紧支连续测试并积分。$f$ 在任意实紧集的界保证这些指数可过弱极限。计数变量的紧性由取各方向正负两号实指数得到，净流变量的紧性由 $f=0$ 时特征函数的连续极限得到。故也可测试任意有界连续的经验前缀读数。极限是标准正态前缀乘 $\Psi_J$，与 (6) 中的其余因子独立。可先用非负 $\phi$，再取线性组合。

特别可以用 $\Psi_J\wedge b$，另把 $R_s(y)L_0(w)$ 在二次均值下用紧支 $y$ 和有界连续 $w$ 前缀逼近，误差由 (2) 控制。得到 (1) 中实际与目标的内积在所列三重极限中恰趋于 (3)。结合两边的平方均值极限，证明 (1)。[只看旧端点和再开新桥](attach.md)给出不再读取 $B$ 轴报告时的推论。
