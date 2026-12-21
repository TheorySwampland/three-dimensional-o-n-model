# 只在一个远点比较开链的继续与终止

沿用[弱场开链](occupation.md)的记号，$N\ge2$，$m_\beta=m_*(\beta)$。在有限偶环面上取 $h>0$。按从一枚场腿出发的有向开链律取样，起点平移到零。记 $K$ 为整图格边副本数，$x_i$ 为链上顶点，$x_\ell$ 为终点。此页在有限图用环面位置，先取体极限。对格点 $x$ 定义
$$
  C_x=\sum_{i=0}^{\ell-1}\mathbf1_{\{x_i=x\}},\qquad
  E_x=\mathbf1_{\{x_\ell=x\}}.
$$
用 $\mathbb E_C,\mathbb E_E$ 表示再按这两项各自乘权、归一后的整图期望。$C_x$ 计每一次由此继续走步，$E_x$ 只计在此终止。支持图连通，两个归一因子都严格正。

## 一个点的温度积分

取 $R=h^{-1/2}$，$x=x_h$ 满足 $x_h/R\to z\ne0$。令 $a,b$ 是任意两个有序点，$0<a<b$，不要求中间有序。则
$$
 \boxed{\quad
  \lim_{h\downarrow0}\lim_{n\to\infty}
   \int_a^b(\mathbb E_E K-\mathbb E_C K)\frac{d\beta}{\beta}
                 =\log\frac{\alpha_b}{\alpha_a},
      \qquad \alpha_\beta=\frac{m_\beta}{2d_\beta}.
  \quad}                                                            \tag{1}
$$
这里 $n$ 为偶环面边长。因 $1/\alpha_b\le6b m_b$，若有序分支有有限右端 $r$，固定该分支中的 $a$，则右边随 $b\uparrow r$ 至少按 $\log(1/m_b)-O_{a,r}(1)$ 发散。一列 $b\uparrow r$ 上的单侧常数上界即可排除该右端，且只需一列观察点，例如 $h=L^{-2},\,x=L e_1$。与[固定链长](../../phase-diagram/slice.md)相比，两组样本均在同一远点读一条开链，长度完全自由，也不再减去无标记图的平均能量。

## 普通自旋的两个局部读数

下文 $Y$ 只取一个单位横向分量。定义
$$
 G_{\beta,h}(x)=\langle Y_0Y_x\rangle,\qquad
 F_{\beta,h}(x)=\beta\sum_{y\sim x}\langle Y_0Y_x X_y\rangle .
$$
对固定有序点，在正场无限体积有
$$
 \boxed{\qquad
 R\binom{F_{\beta,h}(x_h)}{G_{\beta,h}(x_h)}
      \longrightarrow
  \frac {m e^{-\sqrt{\alpha/D}|z|}}{4\pi D |z|}
                          \binom{1}{\alpha}.
 \qquad}                                                            \tag{2}
$$
在 $z$ 离零的任意紧集上一致。特别地，(1) 可完全写成自旋式。记 $U=\sum_{ij}s_i\cdot s_j$ 为每条近邻边计一次的总点积，
$A_x=Y_0Y_x,\ B_x=Y_0Y_x\sum_{y\sim x}X_y$，则其积分为
$$
    \int_a^b\left[
       \frac{\langle U A_x\rangle}{\langle A_x\rangle}
        -\frac{\langle U B_x\rangle}{\langle B_x\rangle}\right]d\beta
                -\log(b/a).                                         \tag{3}
$$
所给比值来自非负配对和。没有用 $A_x,B_x$ 在自旋构形上逐点非负的假设。

**开链计数。** 有限图的磁化记作 $M$。有精确等式
$$
       M\mathbb E^\circ C_x=F_{\beta,h}(x),\qquad
       M\mathbb E^\circ E_x=hG_{\beta,h}(x).                         \tag{4}
$$
第二式见[有向链位移](../../periodic-threshold/chain.md#正比例的远端和开链长度)。第一式从原点选出起始场腿，选出从 $x$ 到 $y$ 的一次有向副本。删去该副本和原点起始场腿，将起点至 $x$ 段染成 $Y$，其后从 $y$ 起仍用 $X$，得到 $Y_0,Y_x,X_y$ 三个外标签。反向时两枚 $Y$ 必相接，而 $X_y$ 必接到某枚场腿。把两段用新副本接回，恰恢复有向标记。这允许两段相交、零步段和同点反复访问。原点选腿和抽取副本抵消相应阶乘，贡献 $h\beta$，再除原点平均腿数 $hM$ 得第一式。

在固定 $h$ 传到体极限可由[开链尾界](occupation.md#未改权的开链)式 (8) 截断。两个极限归一因子仍严格正，例如指定从原点到 $x$ 的固定格路，再任选停止或继续一步后停止，删链配分比由有限支撑重权有固定正下界。

**由占用到指定点。** 对紧支光滑实函数 $f$，由 (4) 和[布朗占用式 (1)](occupation.md#定理)，
$$
 \begin{aligned}
 \lim h\sum_x f(x/R)F_{\beta,h}(x)&=m\mathbb E\int_0^T f(B_u)\,du,\\
 \lim h\sum_x f(x/R)G_{\beta,h}(x)&=m\mathbb E f(B_T).
 \end{aligned}
$$
边中点换成步子起点的误差至多 $C_f \mathbb E^\circ T_R/R$。布朗热核对时间乘 $e^{-\alpha u}$ 积分得 $(\alpha-D\Delta)^{-1}$，即 (2) 的核，终点还多一个 $\alpha$。

两种读数都是固定有界局部函数的平移协方差。正场态纯、平移混合且具有坐标和面对角反射正性，见[正场谱](../../continuity/crossover.md#一谱的局部紧性)。由[块最大相关界](../../continuity/maximal.md)式 (1)、(7) 和其后的三方向取基，对 $H=F,G$ 有一致估计
$$
 |H(x)|\le\frac C{1+|x|},\qquad
 |H(x+e_i)-H(x)|\le\frac C{(1+|x|)^2}.
$$
确切地说，远距离 $l$ 的基方向一步差至多 $C/l$ 乘距离至少 $c_0l$ 时的同样局部块最大相关，故是 $O(l^{-2})$，坐标步只是有界个这样的步。于是放大后的两核在离零紧集上一致有界、线性插值后等度连续。刚刚得到的分布极限唯一，给出 (2)。

**温度积分。** 固定 $n,h$ 对 $\log(\mathbb E^\circ E_x/\mathbb E^\circ C_x)$ 求对数逆温导数，原始图的权含 $\beta^K$，其余所有因子保持不动，故导数为 $\mathbb E_E K-\mathbb E_C K$。按 (4) 用自旋求导则得 (3)。先积后取两端极限，按 (2) 公共核严格正且抵消，给 (1)。这一步不需对趋向零的两个读数交换导数与极限。

## 停止后删掉这一条链

还有一个不再比较两种事件的等价式。在 $\mathbb E_E$ 下记停在 $x$ 的链为 $\gamma$，访问表 $v$ 包括起点和终点，每次到访计一次。记 $m_y^{[v]}$ 为各点升至 $N+2v_i$ 维、仍只用前 $N$ 个坐标作原作用的纵向磁化。则
$$
       \frac{F_{\beta,h}(x)}{G_{\beta,h}(x)}
            =\beta\mathbb E_E\sum_{y\sim x}m_y^{[v]} .              \tag{5}
$$
确实在 (4) 两种计数中按从零走到所标记访问的有向前缀分组。给定前缀，立即停止的权为公共因子乘 $h$，继续的权为同一因子乘 $\beta\sum_{y\sim x}m_y^{[v]}$，见[逐步终止式 (9)](../../phase-diagram/recolor.md#四条件于已走路径的尾界)。每一个继续的访问都只在对应长度的前缀中被计一次，汇总即得 (5)。特别在 (2) 的极限中，删链后六邻磁化的平均趋于 $1/(6\beta\alpha)=d/(3\beta m)$，严格为正且至多为 $m$。若有序分支有有限右端，(1) 的发散可只用这一个删链后的局部均值检测。式 (5) 保留停止条件对整条前缀的重权，未将该条件换成无标记的典型配对图。

## 限制球内的访问

还有一个不限终点的检验。固定物理半径 $l>0$，取
$$
       H_l=h\sum_{i<\ell}\mathbf1_{\{|x_i|<lR\}} .
$$
以 $\mathbb E_q$ 表示在 $\mathbb E^\circ$ 上按 $H_l^q$ 乘权归一，整数 $q\ge1$。设 $u_\beta\in(\pi/2,\pi)$ 是 $u_\beta\cot u_\beta=-l\sqrt{\alpha_\beta/D_\beta}$ 的唯一根，令
$$
                \Lambda_\beta(l)=\alpha_\beta+D_\beta u_\beta^2/l^2 .
$$
则对同样的两个温度有
$$
 \lim_{q\to\infty}\lim_{h\downarrow0}\lim_{n\to\infty}
 \frac1q\int_a^b(\mathbb E^\circ K-\mathbb E_q K)\frac{d\beta}{\beta}
                     =\log\frac{\Lambda_b(l)}{\Lambda_a(l)} .       \tag{6}
$$
这里球外允许任意行走并再次进入。每个 $l$ 都有 $\Lambda_b(l)\ge1/(6b m_b)+\pi^2 D_b/(4l^2)$，故重入要求每个固定半径的 (6) 都在分支右端发散。

事实上，先积分仍得到端点处 $\mathbb E^\circ H_l^q$ 的对数比。由 (1) 的占用极限（见[上一页](occupation.md#定理)），矩除以 $q!$ 后趋向
$$
                  (K_l^q\mathbf1)(0),\qquad
         K_l=\mathbf1_{\{|z|<l\}}(\alpha-D\Delta)^{-1}
                           \mathbf1_{\{|z|<l\}} .
$$
球面在极限占用下质量几乎必为零，离散步子改用起点无影响，矩有一致可积性。公式按布朗时刻排序后用独立增量和指数生存率即可。$K_l$ 是球上的紧正自伴算子，核严格正且平方可积，故首值简单、首函数正且径向。原点取值在作用一次 $K_l$ 后是有界 $L^2$ 泛函，且对首函数严格正，所以 $q$ 次根极限等于首值。将首函数按核积分延拓至全空间，乘常数使其满足球内 $-D\Delta v=(\Lambda-\alpha)v$、球外 $-D\Delta v=-\alpha v$，其中 $\Lambda=1/\|K_l\|>\alpha$。严格性来自全空间预解式的 Fourier 乘子仅在零点达到 $1/\alpha$。延拓在 $H^2$ 中，球面上径向值和一阶导数相接。$|z|v$ 在内正比于 $\sin(\sqrt{(\Lambda-\alpha)/D}\,|z|)$，在外正比于 $e^{-\sqrt{\alpha/D}|z|}$。取对数导数并用内区正性得到所列根及 (6)。以上给出两个热响应的精确检验，尚未证明排除重入所需的单侧界。
