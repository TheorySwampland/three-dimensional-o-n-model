# 只留一轴时逐块确定整数桥数

**研究推导，待复核。** 沿用[实磁窗鞍点](saddle.md)及[分组局部极限](blockcount.md)的三维最近邻零场球面、固定有限 $N\ge3$、偶周期磁化率端点的周期热力学极限、W、可积二荷纪录及共同子列。这里允许 $1\le k<N$，包括 $N=3$ 取一个平面。按[多块的读法](erase.md#读数与结论)，取 $b$ 块，每块 $k_i$ 为一或二，$k=\sum_i k_i$，未读 $n=N-k$ 轴。给定确定的 $m_i$，$2\tau m_i\to s_i>0$，置
$$
                     m=\sum_i m_i,\qquad s=\sum_i s_i.
$$
按 $\mathcal P_{m+j}$ 抽全部指定桥，在前 $m$ 条中按各块条数分组。实轴打乱本块所有端点，平面将本块的起点和终点分别打乱。所得表记为 $I$，表律为 $\Lambda_{\mathbf m;j}$，没有保留伙伴。$j=0$ 时以同位置数的独立 $\pi$ 抽样为 $\sigma$，记 $L_{\mathbf m}=d\Lambda_{\mathbf m;0}/d\sigma$。

## 结论

各块分别构造[单块的经验量和前缀函数](saddle.md#表与噪声的共同密度)，用该块条数 $m_i$ 归一，将所有块的前缀函数相乘记为 $\Psi_J$。有
$$
     \boxed{\qquad
       \lim_{J\to\infty}\lim_{B\to\infty}\limsup_R
                   \mathbb E_\sigma |L_{\mathbf m}-\Psi_J\wedge B|=0.
        \qquad}                                                   \tag{1}
$$
特别是对任意 $0<c<C$ 及 $L<\infty$，
$$
    \boxed{\qquad
       \sup_{\substack{c\le\tau m_i\le C\ \forall i\\
                                      0\le j\le L/\tau}}
           \left\|\Lambda_{\mathbf m;j}
                      -\bigotimes_i\Lambda^{(i)}_{m_i;0}\right\|_1
                               \longrightarrow0 .
           \qquad}                                               \tag{2}
$$
$\Lambda^{(i)}_{m_i;0}$ 是从初图只抽本块 $m_i$ 条桥，并按本块读法打乱的位置表。故可以把旧表各块分开独立抽样，仍允许在它们的全部真实位置上选择有界检验。追加 $j$ 条的旧表影响也一致趋零。

## 带一个环形测试的平方逼近

取非负连续径向 $\chi$，支在离零有正距离的紧环。若 $n\ge2$，还可取 $\chi=1$。以 $D_{\mathbf m},C_{\mathbf m}$ 为[块内的两个阶乘因子](erase.md#只在一侧读实际位置)，其余轴沿用[条件报告](catalog.md)及平面的扩展。对固定 $\beta\ge0$，有
$$
 \begin{aligned}
  \lim_{J\to\infty}\lim_{B\to\infty}\limsup_R\mathbb E_\sigma
       \int \chi(y)\big| L_{\mathbf m}F_{I,\beta}(y,w)
             -(\Psi_J\wedge B)(1+\beta)^{-n/2}R_s(y)L_0(w)\big|^2
                                         \,dy\,d\gamma(w)=0 .
 \end{aligned}                                                     \tag{3}
$$
给出多块计算。实际项的平方积分为
$$
    \frac{D_{\mathbf m}}{C_{\mathbf m}^2 p_m^2}
      \left(\frac{\pi}{1+\beta}\right)^{n/2}
       \eta^n
       \mathbb E\left[
         \prod_i \frac{H_i^{2m_i}}{(2m_i)!}
                     e^{W-H+(1-\beta)|\Delta^B|^2/4}\chi_R\right],
$$
$\chi_R$ 及其中的高斯变量见[分组计数](blockcount.md#结论)。这是逐块使用[平方积分 (2)](saddle.md#平方积分)，给定两份自旋后，$y$ 积分的中心为 $\eta\overline M^B$，协方差为 $\tau I/(2(1+\beta))$。由[分组局部极限 (1)](blockcount.md#结论)，结合每个实轴的阶乘比 $\sim\sqrt{\pi m_i}$、每个平面的比为一、$p_m\to\mathcal L(\sqrt s)$，得到极限
$$
                     D^N(1+\beta)^{-n}\int\chi(y)R_s(y)^2\,dy .
                                                                    \tag{4}
$$
这仍是目标函数的平方积分极限，因为独立位置下每个块的经验向量各自收敛到标准高斯，各块独立。

## 同时移动多根磁窗

取每块的经验测试 $f_i,g_i$，单轴 $g_i=0$，沿用[实鞍点 (4)](saddle.md#确定幂的鞍点)。各组的 $r_i=\sqrt{2m_i}$，$M_{*,i}$ 用本组的坐标。按位置积分后，分子中的旧轴因子为 $\prod_i M_{*,i}^{2m_i}$，分母为 $p_m\prod_i (2m_i-1)!!$。
对每个块分别整体反号，限于所有 $M_{*,i}>0$，乘 $2^b$。同时在各块第一坐标沿主窗加 $r_i$ 场，在余轴加 $y/\eta$ 场。这是逐点方向相同的单根合场，模长乘 $\eta$ 仍在固定紧区。故[原场联合极限](../largefield/pressure.md#初始强场的重叠)适用，各块的中心主模、有限余模以及未读轴的读数在极限相互独立。每块的二次展开即为[鞍点 (5)](saddle.md#确定幂的鞍点)，全部指数误差仍由[有号实场](../continuation/response/ising.md#单层与实场)控制，因为块数固定，每一块的净流方向若存在就与真实合场正交。系数除以 $r_i$ 时只与本块的场发生主模配对。

所以在[该页 (6)](saddle.md#确定幂的鞍点)中，经验测试的指数逐块相加，而根剖面仍只用 $s$。有限维变换唯一性及截断逼近同该页，得到 (3) 所需的内积极限。结合 (4) 即证 (3)。

## 只留端点

在任意满足 $0<\delta<1$ 的固定环 $\delta/2\le |y|\le\delta$ 上，取一个在此环为一且支撑仍与零点分离的连续测试。用 $\beta=0$，先积 $w$，再按该小环均匀平均。由 (3) 及[原点附近短步 (4)–(5)](attach.md#在原点附近去掉其余轴)，与单块相同，在格距极限后令 $\delta\downarrow0$ 即得 (1)。短步中只用全部旧桥的总条数，未读的一根轴用来追加真实磁腿。

在任意固定的正半径紧环上，(1) 和 (3) 也像[旧表报告 (2)](attach.md#端点密度)一样，给出 $\Lambda_{\mathbf m;0}$ 下平均的 $L^2(dy\,d\gamma)$ 范数收敛。故[任意确定数量的追加](attach.md#任何确定数量的追加)中 (7)–(8) 可在每个正半径点使用，趋于零的半径直接用短步。由此得到 (2) 中与 $\Lambda_{\mathbf m;0}$ 的变差趋零，对所取区间一致。

最后对 $\bigotimes_i\Lambda^{(i)}_{m_i;0}$ 用各自的 (1)，乘积与逐块截断前缀的乘积在一次均值趋同，由独立位置下各块独立、每块密度均值一及伸缩求和即可。先逐块截断再乘与先乘再截断的差，在固定前缀上先取格距极限，再放开截断，按独立高斯前缀的可积性趋零。于是所得独立抽样律也由同一份 (1) 逼近，完成 (2)。
