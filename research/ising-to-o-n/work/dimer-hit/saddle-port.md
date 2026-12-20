# 指定外场方向下的有符号比较与秩一增边

## 结论

给每个零场有限铁磁单位球面模型指定一个非负窗口 $U$，$S_U=\sum_i U_i s_i$。使用[层次构造](cubic/hierarchy.md#构造与结论)的两种操作。

* 取不交并，每个原窗口可各自乘非负常数，再相加作为新窗口。
* 在同一窗口上乘 $\exp(t|S_U|^2/2)$，$t\ge0$，窗口不变。

允许任意多个起始块和任意有限次操作。最后加一个新的单位自旋 $s_p$，作用为 $r s_p\cdot S_U$，$r\ge0$。对任意原图顶点 $a$，以及**支撑可含全部顶点的任意实列** $w$，有
$$
  \boxed{\quad
    \operatorname{Cov}(s_p\cdot s_a,|S_w|^2)
      \le \frac{1-g}{N+g}\langle S_w\cdot V_+\rangle^2
           -\frac{1+g}{N-g}\langle S_w\cdot V_-\rangle^2,\qquad
   V_\pm=\frac{s_p\pm s_a}{\sqrt2},\quad
                    g=\langle s_p\cdot s_a\rangle .
       \quad}                                                       \tag{1}
$$
允许下列任一种起点和分量数。

1. 每个起始块只有一个自旋，$N\ge2$ 任意。
2. 各起始块有至多 $n$ 点，边强非负且完全任意，$N\ge N_1(n+3)$，阈值来自[固定顶点数的有符号比较](saddle-signed.md#定理)，取为单调不减。

第一种起点也与[高斯树](tree-heat.md)和单点角度证明有关。第二种容许大块内部有任意回路，而总点数和层次数不限制。结论只指定一个外端，未主张对不同起始块中的任意两个内部点均有 (1)。允许有限强度极限，因为 (1) 没有在 $g=0$ 处除以 $g$。若 $g>0$，(1) 等价于[两端增广条件](glue.md#等价的二点端部修正)。

## 只增广外端

固定 $s_p=e$，其中 $e$ 为单位轴。这等价于实场 $r e\cdot S_U$。暂时只测试内部列 $w$，置
$$
 m_a=\langle e\cdot s_a\rangle,\quad
 R_{aw}=\operatorname{Cov}(e'\cdot s_a,e'\cdot S_w),\quad
 L_{aw}=\operatorname{Cov}(e\cdot s_a,e\cdot S_w),\quad
 V_w=\langle|S_w|^2\rangle-|\langle S_w\rangle|^2 ,
$$
$e'$ 为任一垂直单位轴。记 $d=N-1$。若 $m_a>0$，只在 $p$ 一侧增广的条件恰为
$$
          -\partial_{h_a} V_w \ \ge\
                          d\,\frac{(R_{aw}-L_{aw})^2}{m_a},           \tag{2}
$$
其中 $\partial_{h_a}$ 表示只给 $s_a$ 另加纵向场再取零点导数。

为证，按[增广矩阵的定义](glue.md)，只取 $Z_p$ 附加列。将该列和对应行减去原来的 $p$ 列与行，新增交叉列成为 $-2\langle s_p\cdot s_i\rangle$，新对角为 $4N/(N+1)$。Schur 补即
$$
 N\operatorname{Cov}(s_p\cdot s_a,|S|^2)
        \le 2\langle s_p\cdot S\rangle\langle s_a\cdot S\rangle
                   -\frac{N+1}{N}m_a\langle s_p\cdot S\rangle^2 .
$$
允许 $S=S_w+c s_p$，写 $y=\langle s_p\cdot S\rangle$，它可任取实数。此时
$\langle s_a\cdot S\rangle=m_a y+L_{aw}+dR_{aw}$，协方差为
$\partial_{h_a}V_w+2yL_{aw}$。对所得二次式在 $y$ 上取最小值，即得 (2)。

## 保持非负的纵向响应

同时保持所有 $m_a(r)$ 在 $r\ge0$ 上非负不减。起始块若有外端两键正关联，对 $r$ 的导数为各条 $s_p\cdot s_j$ 与 $s_p\cdot s_a$ 的协方差的非负组合，故此性质成立。不交并显然保持性质和 (2)，因为各块在固定场下独立。缩放一个窗口只需相应改变外场大小。

取秩一增边操作。对 $t>0$，把
$\exp(t|S_U|^2/2+r e\cdot S_U)$
写成高斯均值为 $r e$、协方差为 $tI$ 的实场 $y$ 的混合。归一化后，$\rho=|y|$ 的密度正比于
$$
      \rho^{N-1}e^{-\rho^2/(2t)} Z_0(\rho)\Phi_N(r\rho/t),\qquad
       \Phi_N(u)=\int e^{u s^1}\,d\sigma(s),
$$
其中 $Z_0(\rho)$ 是增边前场为 $\rho e$ 时的配分。给定 $\rho$ 后，$m_a$ 的条件读数是旧 $m_a(\rho)$ 乘 $(\log\Phi_N)'(r\rho/t)$。两个因子均非负不减，后一个因子的单调性由单点方差得到。并且 $\partial_r\log\Phi_N(r\rho/t)$ 随 $\rho$ 不减，所以 $\rho$ 的分布随 $r$ 按似然比序不减。故所需单调性保持。

下文先取所用各窗口的倍数严格正，且每个连通分量都有至少一个正窗口点。这样 $m_a(r)>0$ 于 $r>0$，在零点的一阶导数也严格正。后一个断言由正路径得到，前者再用单调性。任意零倍数和零窗口可在最终 (1) 中取极限；必要时先把开头的图用小的正边连通。

## 热流保持单端增广

设 $z=r^2/2$，撇号表示 $z$ 导数，点表示 $t$ 导数。对每个 $a$ 和任意实列 $w$，令
$$
 \begin{gathered}
 f=\langle e\cdot S_U\rangle/r,\quad k_a=m_a/r,\quad
        p_a=\partial_r m_a=k_a+2zk_a',\quad
 G_w=\langle e\cdot S_w\rangle/r,\qquad
      \ell_w=\partial_r\langle e\cdot S_w\rangle,\\
 b_a[w]=\frac{R_{aw}-L_{aw}}{2z},\qquad
 D_a[w]=-\frac{\partial_{h_a}V_w}{2r},\qquad
     K[w]=-\tfrac12 V_w'=\sum_a U_a D_a[w],\\
 H_a[w]=D_a[w]-d z\,b_a[w]^2/k_a,\qquad
 \mathcal L=z\partial_z^2+(N/2+2zf)\partial_z,\qquad
 \mathcal L_1=\mathcal L+\partial_z+f .
 \end{gathered}
$$
零点都由解析延拓取值。$H_a\succeq0$ 即 (2)，同一实列上的二次型极化记为 $H_a[u,w]$。有热方程
$$
 \begin{aligned}
 \dot H_a[w]={}&\mathcal L_1 H_a[w]
              +2\ell_w H_a[U,w]+p_a K[w]\\
 &+\frac d{k_a}\left[
        \frac{N+1}{2} b_a[w]^2+
       2\left(z\left(b_a[w]'-b_a[w] k_a'/k_a\right)
                                      +\tfrac12 b_a[w]\right)^2
       \right].
 \end{aligned}                                                       \tag{3}
$$

这里说明为什么[高斯标记热流 (6)、(7)](tree-heat.md#热方程)的计算适用。写 $\Lambda$ 为有场 $y\cdot S_U$ 和每点额外向量场时的对数配分。增边恰有
$$
         \dot\Lambda=\tfrac12\Delta_y\Lambda+
                                   \tfrac12|\nabla_y\Lambda|^2.
$$
令 $\nabla_a$ 为第 $a$ 点的额外场导数，$\nabla_w=\sum w_a\nabla_a$，最后才将全部额外场设为零。现在 $\nabla_a$ 本身不随时间改变，所以该文由 $\dot a$ 产生的单位阵项全部去掉，$k$ 也从 $1+g_a$ 改成 $k_a$。具体地，$\nabla_a\Lambda=y k_a$，$\nabla_a\nabla_y\Lambda$ 的纵横特征值为 $p_a,k_a$，而 $\nabla_w\nabla_y\Lambda$ 的为 $\ell_w,G_w$。置 $h_a^*=-k_a'$，$c_w=-G_w'$，逐次微分给
$$
 \begin{aligned}
 \dot k_a&=\mathcal L_1 k_a,\\
 \dot b_a[w]&=\mathcal L_1 b_a[w]+ b_a[w]'+ f b_a[w]
                                      +p_a c_w+h_a^* G_w,\\
 \dot D_a[w]&=\mathcal L_1 D_a[w]+2\ell_w D_a[U,w]
                                      +p_a K[w]+2dz\,b_a[w] c_w .
 \end{aligned}
$$
在第二式中用 $\Delta_y(ee^{\mathsf T})=(I-Nee^{\mathsf T})/z$，第三式用
$2D_a[U,w]=-L_{aw}'+d b_a[w]$，来自先对 $\nabla_a\nabla_w\Lambda$ 取向量场 $y$ 的散度。又 $b_a[U]=h_a^*$，因为共同场的横纵响应分别是 $k_a,p_a$。这样三式正好与所引热方程同形，按该文的二次比值求导并配方即得 (3)。

需要同时对所有 $a$ 用最大值原理，而不预先假定 $K$ 有符号。固定任意时间紧区间。$p_a\ge0$ 已证明，且各 $p_a,\ell_w,f$ 在 $\|w\|\le1$ 上一致有界，因为自旋有界，零点处用解析性。$k_a$ 在零点附近有统一正下界，在 $r\ge1$ 时至少为常数乘 $1/r$，由前一节的正性和单调性得到。故当 $r\to\infty$ 时 $H_a$ 一致趋零，直接用 $D_a=O(1/r), b_a=O(r^{-2})$ 即可。

对每个 $a$ 加上相同的 $\epsilon e^{C t} I$，记新矩阵为 $\widetilde H_a$。若首次有一处出现单位零向量 $w$，则当时对所有点均有 $\widetilde H_j\succeq0$，且在该点
$\widetilde H_a[U,w]=0$。于是
$$
                K[w]\ge-\epsilon e^{Ct}\sum_j U_j .
$$
在空间最小处，$\mathcal L_1\widetilde H_a[w]\ge0$；若 $z=0$，只需右侧一阶导数非负。由 (3) 在首次接触处的时间导数至少为
$$
        \epsilon e^{Ct}
         \left(C-f-2|\ell_w|\|U\|-p_a\sum_j U_j\right).
$$
选 $C$ 充分大得到严格正值，矛盾。因无穷远的界保证首次接触只能在有界位置，送 $\epsilon\downarrow0$ 即证 (2) 保持。

## 另一端的恢复

对于第二类起始块，(2) 来自在该块添加外端 $p$ 后的单端增广。为了同时验证下一步，在任一指定起始块中的 $a$ 处另接一条任意强度悬边 $aa'$，新点 $a'$ 的窗口权规定为零。加外端后至多 $n+2$ 点，只在 $p$ 再接一条强悬边即可由[固定点数的未增广比较](saddle-signed.md#定理)恢复单端增广。此处只要 $N\ge N_1(n+3)$。单端悬边的论证就是[两条悬边的计算](glue.md#两条悬边恢复增广条件)去掉另一条边及相应向量。

对于单点起始块，添加 $a'$ 和外端后的图只是两边路径。其增广条件对一切 $N\ge2$ 由[单边与割点拼合](glue.md#单边)成立。$a'$ 不带场，但经正强度悬边与正窗口相连，故不影响热流证明。

在上述加一条悬边的起点上作原有全部操作。因为 $a'$ 的窗口权恒为零，结果恰好是在最终图上附加同一条悬边。前文给出了对 $p,a'$ 的单端 $p$ 增广。保留该增广向量，同时对 $aa'$ 用[悬边极限](glue.md#两条悬边恢复增广条件)，就得到 $p,a$ 的两端增广。等价地，对每个有限 $aa'$ 先在 $p$ 的加边极限中取第一个向量，再送 $aa'$ 的强度到无穷，两个向量的交叉读数仍由割点公式给出。由[增广条件的端点写法](cubic/cycle-matrix.md#端点修正)即得 (1)。

## 辅助高斯树的表述

取任意有限树上的中心高斯向量场，各列独立，单列协方差 $\Gamma$，精度正定且树边的非对角元为负，其余非对角元为零。在每个树点 $j$ 可接任意多个上述起始块，附加作用是该点高斯向量与各块指定窗口的点积。把同点的窗口总和记为 $T_j$，消去高斯场后增加的作用是
$$
                         \tfrac12\sum_{j,k}\Gamma_{jk} T_j\cdot T_k.
$$
保留 $j=k$ 项。若 $p$ 是任意一个单点起始块，则它与其余任意一个点 $a$ 满足 (1)。这里 $w$ 可测试任意起始块内的自旋。

事实上以 $p$ 所接的树点 $o$ 为根。令
$$
       V_j=\frac{\Gamma_{jo}}{\sqrt{\Gamma_{oo}}}T_j,\qquad
       v_j=\frac{\Gamma_{jj}\Gamma_{oo}}{\Gamma_{jo}^2}.
$$
树上的条件独立性给
$\Gamma_{jk}\Gamma_{oo}/(\Gamma_{jo}\Gamma_{ko})=v_{j\wedge k}$，其中 $j\wedge k$ 是最近公共祖先。$v_o=1$，且 $v$ 沿树离根严格增加，由相邻两点主子式正定即可。删去 $p$ 后，从叶到根依次合并窗口，在每个节点对该节点子树的总窗口作强度 $v_j-v_{\operatorname{parent}(j)}$ 的秩一增边，在根用强度一。被删去的单点恢复时，因它原接在根，只须与末端的整个窗口以一个非负倍数相耦合。这正是本页构造。零权由连续性处理。

在第一种起点中所有点都是单点，故辅助高斯树消元产生的任意可见点对都有两端增广，包括 $N=2$。在第二种起点中，内部块可完全任意，但这里仍要求至少一个测量端是单点起始块。给定这种构造的耦合后，也可以对可见自旋的全部权作任意非负对角合同，因为只须同时调整各窗口和初始块的内部耦合。
