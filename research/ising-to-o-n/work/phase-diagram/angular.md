# Q1　在指定半径上精确检测磁化

[三次谐波式 (5)](cubic.md)对两组典型半径给出均值极限。本页改用一个固定的有界角函数，得到**任意指定半径列**上的指数概率阈值。每次局部观测只用同一直线的 $N$ 条连续格边，阈值由一个固定逆温下的配分函数给出。

## 一　同一个球面函数

固定 $b_0>0$。沿用[边差记录](cubic.md)的边表空间，把各正向格边的自旋差记为起点自旋减终点自旋。$L>2N$ 为偶数，$V=L^3$，单位球面概率为 $\sigma_L$。对 $r>0$ 定义
$$
 d\Gamma_{L,r}(\omega)=
 \frac{Z_{b_0}(r\sqrt V D^{\mathsf T}\omega)}
      {\int Z_{b_0}(r\sqrt V D^{\mathsf T}\omega')\,d\sigma_L(\omega')}
                       d\sigma_L(\omega).
$$
写 $P_x z$ 为从点 $x$ 起沿第一坐标连续 $N$ 条格边上的向量表，展平为 $N^2$ 维向量。令 $\gamma$ 是该空间的标准高斯概率。取同一个 $[0,1]$ 值函数
$$
    T_L(\omega)=\int\left(\frac1V\sum_x
                \sin(\xi\cdot P_x(\sqrt V\,\omega))\right)^2d\gamma(\xi).
$$
这也可以直接用实核计算。对两段记录 $v,w$，核为
$(e^{-|v-w|^2/2}-e^{-|v+w|^2/2})/2$，对所有起点对取平均即可。$T_L$ 不用 $b_0$、$r$ 或目标温度。

对 $0<t<b_0$ 置
$$
 \beta=b_0-t,\qquad
 r=\rho(t)=\sqrt{3Nt+6t^2(1-u_\beta)},\qquad
 u_\beta=\nu(s_0\cdot s_{e_1}),
$$
$\nu$ 为任一平移遍历 $\beta$ Gibbs 态。由[球面分类](../continuity/sphere.md)，$u_\beta$ 与方向无关，$\rho$ 连续严格递增。定义
$$
 \begin{aligned}
    \phi_\nu(\xi)&=
        e^{-t|\xi|^2/(2r^2)}\,
           \nu\left[\sin\left(\frac tr\,\xi\cdot P_0 Ds\right)\right],\\
    h(r)&=\|\phi_\nu\|_{L^2(\gamma)}^2 .
 \end{aligned}                                                       \tag{1}
$$
遍历态只差共同转动，故 $h$ 与所取方向无关。

**结论。** 对每个确定的 $r_L\to r$ 和 $\epsilon>0$，充分大体积有
$$
 \boxed{\begin{aligned}
   \Gamma_{L,r_L}(T_L>h(r)+\epsilon)&\le e^{-c_\epsilon V},\\
   \lim_{L\to\infty}\frac1V\log
           \Gamma_{L,r_L}(|T_L-h(r)|<\epsilon)&=0,\\
                  h(\rho(t))>0&\iff m_*(b_0-t)>0 .
 \end{aligned}}                                                      \tag{2}
$$
第二行只断言次体积代价，不要求每个指定半径上的均值收敛。特别地，$h$ 完全可以只从固定 $b_0$ 的角积分恢复，
$$
 h(r)=\lim_{\lambda\downarrow0}\limsup_L
      \frac1{\lambda V}\log\int e^{\lambda V T_L}\,d\Gamma_{L,r_L} .     \tag{3}
$$
内层换成下极限仍相同。确实 (2) 第二行给 $h-\epsilon$ 的下界，第一行把上界控制为 $h+\epsilon$，只须 $\lambda<c_\epsilon$。

## 二　为什么只用一条短线就够

记 $s_j=s_{je_1}$，$d_j=s_0-s_j$，$1\le j\le N$。各 $d_j$ 都由这条线上连续差的部分和得到。矩阵以 $d_j^{\mathsf T}$ 为行，几乎必然可逆。给定块外，块内 Gibbs 密度相对于乘积球面测度有界，独立球面点逐个落入前面各点的真仿射包的概率为零。由
$$
                     d_j\cdot s_0=\tfrac12|d_j|^2
$$
可恢复 $s_0$，同时给所有差反号时恢复值反号。若 $h(r)=0$，连续性和高斯满支撑使 $\phi_\nu$ 处处为零。除去从不为零的高斯因子，差表的特征函数为实，故差表分布与其反号相同，进而 $\nu(s_0)=0$。反之 $m_*=0$ 时唯一平移不变态反号不变，(1) 为零。这里不需要控制逆矩阵在接近奇异时的大小。

## 三　先证明联合记录的指数界

在原 $\beta$ 周期律独立加噪，$y=tDs+\sqrt t\,g$，$r'=|y|/\sqrt V$。先固定分母为 $r$，考虑
$$
  \widehat\phi(\xi)=\frac1V\sum_x\sin(\xi\cdot P_x y/r).
$$
给定自旋，其期望为 (1) 对应的自旋经验态读数。对任意固定 $\xi$，改变一个边噪声只改变至多 $N$ 项，每项至多 $2/V$，所以给定自旋的固定正误差尾一致为 $e^{-cV}$ 阶，由独立变量有界差分不等式即得。该结论也适用于 $L^2(\gamma)$ 范数的误差。事实上先截断 $\xi$ 于固定大球，尾部用二作界。除指数小事件外 $|y|/\sqrt V$ 有固定上界，由 $|Ds|^2\le12V$ 和高斯尾可见。在此事件上
$$
  \frac1V\sum_x |P_x y|\le\sqrt N\,|y|/\sqrt V,
$$
故关于 $\xi$ 的 Lipschitz 常数有界，条件均值也一样。取固定有限网即可。

为说明自旋经验态的上尾，记 $\mathcal G_\beta$ 为平移不变 Gibbs 态集。对每个 $\mu\in\mathcal G_\beta$，由遍历分解及范数凸性有
$\|\phi_\mu\|_{L^2(\gamma)}\le\sqrt{h(r)}$。周期自旋的平移经验态离开 $\mathcal G_\beta$ 的任意固定弱邻域的概率为体积指数小。可直接用有限个局部读数验证这一点。任何在邻域之外的平移不变概率与紧凸集 $\mathcal G_\beta$ 可由连续局部函数 $f$ 严格分离（连续分离后作一致局部逼近），再由紧性取有限覆盖。沿各 $f$ 的压强右导数是 $\max_{\mu\in\mathcal G_\beta}\mu(f)$，见[热力学支撑函数](../os/vector/trade.md#压强的方向导数)。小正参数的指数 Markov 界即得。映射 $\mu\mapsto\phi_\mu$ 由有界收敛在 $L^2(\gamma)$ 中连续。结合噪声估计，
$$
              \Pr(\|\widehat\phi\|_2^2>h(r)+\epsilon)
                          \le e^{-c_\epsilon V}.                     \tag{4}
$$

由相同经验态估计，$U/V$ 偏离 $3u_\beta$ 固定距离的概率为体积指数小。再用 $|y|^2$ 的高斯展开，其交叉项条件方差为 $O(V)$，纯噪声平方为卡方量乘常数，故 $r'$ 偏离 $r$ 固定距离也有同样的尾。在 $r'$ 接近 $r$ 时，把 $y/r$ 改成 $y/r'$，对 $\widehat\phi$ 的 $L^2(\gamma)$ 改变量至多
$$
        \frac1V\sum_x |P_x y|\,|1/r'-1/r|
                      \le\sqrt N\,|1-r'/r|.
$$
因此 (4) 也适用于 $T_L(y/|y|)$。

对下界，先从固定的平移遍历 $\nu$ 截取边长 $L$ 的自旋盒，在外边界接成周期，自旋本身不变，再加独立高斯噪声。由遍历定理及有限程读数的边界误差，$r'\to r$ 且 $\widehat\phi\to\phi_\nu$ 于概率，后者可用相同的有限网。因此任意固定 $\delta,\epsilon>0$，
$$
    |r'-r|<\delta,\qquad |T_L(y/|y|)-h(r)|<\epsilon                   \tag{5}
$$
在此抽法下同时成立的概率趋一。给定盒外后，原 Gibbs 盒内密度与周期密度之比至多 $e^{CL^2}$，因为只改动边界项。积分盒外和同律噪声，知在周期模型下 (5) 的联合概率至少 $e^{-CL^2}(1-o(1))$。

## 四　去掉半径平均

联合律中给定 $r'=v$ 后角分布就是 $\Gamma_{L,v}$。对同一个角事件 $E$ 和任意正半径 $v,w$，
$$
        \Gamma_{L,v}(E)\le
          \exp(2\sqrt{12}V|v-w|)\,\Gamma_{L,w}(E),                    \tag{6}
$$
因为 $\sqrt V|\omega\cdot Ds|\le\sqrt{12}V$，未归一化密度和归一化常数分别比较即可。对 (4) 的角事件，取 $|v-r|<\delta$ 并对该区间的半径律平均。其概率趋一。用 (6) 比较到 $r_L$，取足够小的固定 $\delta$ 即保留严格正的指数率。对 (5) 的角事件，反向用 (6)，得到在 $r_L$ 的对数概率除以体积的下极限至少 $-2\sqrt{12}\delta$。令 $\delta\downarrow0$，完成 (2)。

**尚需的方向。** 令 $0<\alpha<\theta<b_0$，则 $\rho(b_0-\theta)<\rho(b_0-\alpha)$。Q1 等价于在 $\rho((0,b_0))$ 内，(3) 的零集向右保持，即较小半径上为零就不能在更大半径变正。此表述只需要确定半径，角函数有界且完全相同。式 (6) 的代价仍是体积乘半径差，在 (3) 除以 $\lambda V$ 后不足以传递零值。
