# 两块振幅的旋转散度

有限零场单位球面铁磁图，任意非负耦合 $J$，记点积为 $C_{ij}$。取 $N=k+l$，其中 $k,l\ge1$。把每个自旋写成两块
$$
          s_i=(x_i,y_i),\qquad r_i=|x_i|^2=1-|y_i|^2.
$$
记振幅平方 $r$ 的联合律为 $\mu$。以下不要求图正则或边权相同。记
$$
 \begin{gathered}
 V_{ij}=\mathbb E[x_i\cdot x_j\mid r],\qquad
 W_{ij}=\mathbb E[y_i\cdot y_j\mid r],\qquad
 a_{ij}=V_{ij}W_{ij},\qquad Q_{ij}=V_{ij}+W_{ij}.
 \end{gathered}
$$
允许 $i=j$，故 $a_{ii}=r_i(1-r_i)$。给定 $r$ 后两块方向条件独立，在各自维数上取耦合 $J_{ij}\sqrt{r_i r_j}$ 及 $J_{ij}\sqrt{(1-r_i)(1-r_j)}$。对某一测试键 $e$ 写 $'=\partial_{J_e}$，求导时保持 $r$ 固定。

若两块维数的[两键正关联](../continuity/permanent.md#等价定理)已知，则处处有
$$
       V_{ij}, W_{ij}, V'_{ij}, W'_{ij}, a_{ij}, a'_{ij}\ \ge0.        \tag{1}
$$
特别 $N=3$ 可拆为 Ising 和 XY，$N=4$ 可拆为两个 XY。(1) 中前两个量由铁磁的非负矩展开，两个导数由相应块的两键条件协方差给出。边权为零时允许右导。所有振幅函数均在闭立方体上取连续延拓，事实上它们在邻域内实解析。对配分及其耦合导数的指数展开逐点作自旋反转，每点只留偶次方，根号全部消去，再用有限图绝对收敛与实配分严格为正即可。

## 一阶公式

给定任意 $C^1$ 向量场 $G=(G_i(r))$，定义
$$
 \begin{aligned}
       D G &=\sum_i(2N r_i-2k)G_i
                          -4\sum_{ij}a_{ij}\partial_j G_i,\\
       B_{ij}(G)&=\partial_j G_i+\partial_i G_j\qquad (i\ne j).
 \end{aligned}
$$
$\partial_j$ 表示振幅 $r_j$ 的偏导。则
$$
 \boxed{\quad
     \mu(D G)=0,\qquad
     \operatorname{Cov}(C_e,D G)
            =4\sum_{i<j}\mu\!\left(a'_{ij} B_{ij}(G)\right).
       \quad}                                                       \tag{2}
$$
第二式只含对称的非对角导数，不要求 $G$ 是梯度。

为证它，令 $L_{ab}$ 为所有自旋同时在第 $a$ 个 $x$ 分量与第 $b$ 个 $y$ 分量之间旋转的生成元。取号使得 $L_{ab}r_i=2x_i^a y_i^b$，则
$$
 \sum_{ab}L_{ab}^2 r_i=2k-2N r_i,\qquad
 \sum_{ab}(L_{ab}r_i)(L_{ab}r_j)=4(x_i\cdot x_j)(y_i\cdot y_j).
$$
共同旋转不改测度，故 $\sum_{abi}\mathbb E L_{ab}((L_{ab}r_i)G_i)=0$。条件独立给出 (2) 第一式。固定 $G$，按 $J_e$ 微分即得第二式。也可在同一旋转公式中插入 $C_e$，利用它对共同旋转不变。因此即使在给定图上按 $J$ 选择 $G$，也没有 $G$ 自身的导数。特别对于标量测试 $h$，
$$
              \mu(h D G)=4\sum_{ij}\mu(a_{ij}G_i\partial_j h).       \tag{3}
$$

## 两个应用目标

设 $f=ab$ 是另一条测试键。用 $\widehat h=h-\mu h$。若能找到向量场解
$$
        D G=\widehat{r_a r_b},\qquad B_{ij}(G)\ge0\quad(i\ne j),      \tag{4}
$$
则有 $\operatorname{Cov}(C_e,C_f^2)\ge0$。确实对 $s_a,s_b$ 作共同 Haar 旋转后，
$$
    \mathbb E_{\rm rot}r_a r_b=\frac{k^2}{N^2}
           +\frac{2kl}{N(N-1)(N+2)}\left(C_f^2-\frac1N\right).
$$
左边关于 $C_f$ 为偶二次式，在相同向量时是单点 Beta 律的二阶矩，独立方向平均时是 $k^2/N^2$。由这两点便得所给系数。再用 (2) 即得结论。若对所有图可如此做，则[用一枚弱叶](same-cycle.md#从二阶回到一阶)就给出原始两键正关联。

也可以直接只求一阶点积。对 $0\le t\le1$ 令
$$
            h_f=t V_{ab}/k+(1-t) W_{ab}/l .
$$
两部分按 $\mu$ 积分均为 $\mathbb E C_f/N$。如果 $D G=\widehat h_f$，则有精确式
$$
 \boxed{\quad
  \frac1N\operatorname{Cov}(C_e,C_f)
      =\mu\!\left(t V'_{ab}/k+(1-t)W'_{ab}/l\right)
        +4\sum_{i<j}\mu\!\left(a'_{ij} B_{ij}(G)\right).
       \quad}                                                       \tag{5}
$$
这是先求导再用 (2)。因此可允许 $B_{ij}(G)$ 有负部，并由同一式的第一项或其它位置的正贡献补偿。只要 $D G$ 在 $L^1(\mu)$ 中逼近指定右端，各项按整个和取极限也足够。

还可用
$$
       h_f=u(r_a)V_{ab}+v(r_a) W_{ab},\qquad
       u,v\ge0,\qquad \mu\big(r_a u(r_a)+(1-r_a)v(r_a)\big)=1/N .
$$
此时 (5) 首项改为 $\mu(u V'_{ab}+v W'_{ab})$。这是因为给定 $s_a$ 后，
$\mathbb E[s_b\mid s_a]=(\mathbb E C_f)s_a$。单点律不随耦合改变，故可把 $u,v$ 固定再微分。

## 确定的梯度解

取 $G=\nabla g$，则 $D\nabla g=-\mathcal H g$，其中
$$
   \mathcal H=\sum_i\left[(2k-2N r_i)\partial_i+
                     4r_i(1-r_i)\partial_{ii}\right]
                       +8\sum_{i<j}a_{ij}\partial_{ij}.              \tag{6}
$$
对每个光滑的 $h$，有唯一的零均值光滑解
$-\mathcal H g=\widehat h$。尤其 (5) 除了新选的参数外可以只用确定的梯度解。

具体地，把 $r_i$ 提升为独立拷贝的球面坐标平方和 $|x_i|^2$，在球面直积上用 Gibbs 振幅密度相对于先验的比作光滑权。写 $B_i$ 为第 $i$ 球面上的梯度，令 $R_i=B_i r_i$，则 $|R_i|^2=4r_i(1-r_i)$。在所有函数上取对称散度形式，主系数在各球面切空间上对角为恒等，非对角块为
$$
     A_{ij}=\frac{a_{ij}}{4r_i(1-r_i)r_j(1-r_j)}R_i\otimes R_j
                           \qquad(i\ne j).
$$
系数光滑，因为 $V_{ij}$ 含因子 $r_i r_j$，$W_{ij}$ 含因子 $(1-r_i)(1-r_j)$，由前述偶次展开可见。相对于局部径向单位向量的系数阵为
$$
    \left(\frac{a_{ij}}{\sqrt{r_i(1-r_i)r_j(1-r_j)}}\right)_{ij}.
$$
这是给定半径的两组单位方向二点阵的逐项积，也是各点张量积方向的期望 Gram 矩阵。各条件方向分布相对独立先验有一致正下界，独立先验的期望阵为恒等，故有严格正的一致椭圆下界。径向以外保持恒等，边界由连续性处理。

由此在紧连通流形上用通常的椭圆 Poisson 方程即可。系数和输入在每个点独立的 $O(k)\times O(l)$ 下不变，唯一的零均值解也不变，因而只依赖 $r$，且对 $r$ 光滑。在端点处可用横向坐标的偶光滑性看出这一点。对振幅函数限制散度形式，依 (3) 恰好得到 (6)。


## 二阶球谐目标的梯度限制过强

取 $N=3,k=1$，图为四点链 $1,2,3,4$，三条边强度全为 $\epsilon>0$。即使在这张图上，(4) 中的梯度解也没有处处非负的混合二阶导数。以下只反驳这一种充分条件。

记 $z_i=r_i-1/3$，$b(r)=r(1-r)$，先考虑 $h=z_1 z_4$。这与 $r_1r_4$ 只差单点项和常数，而 (6) 在单点坐标上固定。$\epsilon=0$ 的算子记为 $\mathcal H_0$，相应梯度解来自 $g_0=z_1z_4/12$。沿链给定振幅后，两个块的方向二点都是各单边二点之积再乘首尾半径。单边 Ising 二点为 $\tanh K=K+O(K^3)$，单边 XY 为 $K/2+O(K^3)$。于是
$$
             a_{14}=\frac{\epsilon^6}{8}\prod_{i=1}^4 b(r_i)
                                       +O(\epsilon^8).
$$
由 (6)，$\mathcal H g_0=-z_1z_4+2a_{14}/3$。从零均值解中忽略常数，得到
$$
       g_\epsilon=g_0+\frac{\epsilon^6}{12}
                     (-\mathcal H_0)^{-1}
            \left(\prod_i b(r_i)-\mu_0\prod_i b(r_i)\right)
                      +O(\epsilon^8).                               \tag{7}
$$
这里 $\mu_0$ 是独立 Beta 律的乘积。余项在任意固定阶光滑范数中成立，因提升后的算子是光滑系数的解析扰动，$\mathcal H-\mathcal H_0=O(\epsilon^2)$。给负算子加均值投影后可在球面直积的相邻二阶 Hölder 空间之间用有界逆的 Neumann 级数，再限制到振幅函数。限制到振幅的端点导数只需多取有限阶球面导数。

单坐标无耦合半群记 $S_t$，则
$$
           (S_t b)'(r)=e^{-20t}(1-2r)+\frac27(e^{-6t}-e^{-20t}),
$$
因为单点生成元作用于 $b$ 得 $-20b+4r+2$。在 $(r_2,r_3)=(0,1)$，对 $r_1,r_4$ 作独立先验平均。(7) 中逆算子那一项的 $\partial_{23}$ 导数的平均是
$$
   (\mu_0 b)^2\int_0^\infty(S_t b)'(0)(S_t b)'(1)\,dt
    =\frac{(\mu_0 b)^2}{49}
            \left(-\frac{45}{40}-\frac8{26}+\frac4{12}\right)<0 .
$$
所以充分小的正 $\epsilon$ 下，$\partial_{23}g_\epsilon$ 在某个内点严格负。这个反例未涉及 (5) 的一阶目标，也没有排除同一二阶目标使用非梯度的向量场。


## 一阶目标的梯度也可变号

仍取 $N=3,k=1$。顶点为 $a,b,p,q$，仅 $ap,aq,bp,bq$ 取耦合 $\epsilon>0$，其余为零。以下取 $f=ab$。对 (5) 的任意 $t\in[0,1]$，令 $G=\nabla g$ 为 (6) 的梯度解。则充分小的正 $\epsilon$ 下，$\partial_p\partial_q g$ 在某处严格负。

写 $x,y,u,v$ 分别为这四个顶点的 $r$，$\bar x=1-x$ 等。把只依赖 $x,y,u$ 或只依赖 $x,y,v$ 的函数之和略去时，用 $\equiv$ 标记。列出两种输入 $V_{ab}$ 和 $W_{ab}/2$ 各自在 $\epsilon^2,\epsilon^6$ 的系数，分别写作 $h_2,h_6$，
$$
 \begin{array}{c|c|c}
   & h_2 & h_6\text{ 按上述约定略项}\\ \hline
  V_{ab} & xy(u+v) &-x^2y^2uv(u+v)\\
  W_{ab}/2 &\bar x\bar y(\bar u+\bar v)/8&
       -7\bar x^2\bar y^2\bar u\bar v(\bar u+\bar v)/512 .
 \end{array}                                                         \tag{8}
$$
四阶系数在该约定下全为零。第一行由两臂的 Ising 传递参数 $c,d$ 得到。它们是各自两条边的双曲正切之积，条件二点为 $\sqrt{xy}(c+d)/(1+cd)$。第二行中每臂的归一 Fourier 系数 $\gamma_n$ 为两条边的 $I_n(K)/I_0(K)$ 之积，$K$ 为对应的条件耦合，$I_n$ 为修正 Bessel 函数。$p$ 臂一、二阶 Fourier 系数分别以 $\epsilon^2\sqrt{\bar x\bar y}\,\bar u/4$ 和 $\epsilon^4\bar x\bar y\,\bar u^2/64$ 开始，$q$ 臂同理，记为 $\eta_n$。两臂并联的单位方向二点到所需次数为
$$
   \frac{\gamma_1+\eta_1+\gamma_2\eta_1+\eta_2\gamma_1}
                 {1+2\gamma_1\eta_1}+O(\epsilon^8).
$$
再乘 $\sqrt{\bar x\bar y}/2$ 即得 (8)。

用下标表示 (6) 和解的 $\epsilon$ 次数。到四阶为止，$g_2,g_4$ 都只是两臂函数之和。确实 $g_2=(-\mathcal H_0)^{-1}\widehat h_2$，此处及下文的帽子按独立先验 $\mu_0$ 中心化，而 $\mathcal H_2$ 只有各单边二点之积的最低项，因而不能把两臂混起来。故
$$
      -\mathcal H_0 g_6\equiv h_6+\mathcal H_4 g_2 .                 \tag{9}
$$
偶次展开由同时反转 $p,q$ 处自旋得到，光滑余项同 (7)。

计算 (9) 所需的 $a_{ij}$ 四阶系数只有
$$
 \begin{aligned}
 [\epsilon^4]a_{ab}
          &=x\bar x y\bar y\,(u+v)(\bar u+\bar v)/4 ,\\
 [\epsilon^4]a_{ap}
          &=x\bar x u\bar u\,(y v/2+\bar y\bar v/8)
                         +\text{只依赖于 }x,u\text{ 的项}
 \end{aligned}
$$
及后式的对称项。这里 $a_{ap}$ 的跨臂项是一条单边和其余三边路径分别在不同块的贡献。$a_{pq}$ 不必计算，因为 $\partial_p\partial_q g_2=0$。

为明确符号，先对 (9) 中两个首尾变量 $x,y$ 作独立先验平均，再取 $\partial_u\partial_v$。两行结果依次为
$$
         -\frac{2(349u+349v-90)}{6075},\qquad
                \frac{205u+205v-414}{24300}.
$$
可直接将 $h_2$ 展为各坐标减 $1/3$ 的平方自由单项式，去常数后每个 $m$ 次项除以 $6m$ 得 $g_2$，再将上述四阶系数乘相应混合导数和因子八。先验下每个变量的 $d$ 次矩为 $1/(2d+1)$。若 $z_u=u-1/3,z_v=v-1/3$，则 $\mu_0(z_u z_v F)=\tfrac49\mu_0(u\bar u v\bar v\,\partial_u\partial_v F)$。所以
$$
 12\,\mu_0(z_u z_v g_6)
 =\mu_0\!\left(z_u z_v(h_6+\mathcal H_4g_2)\right)
 =-\frac{15616}{28704375},\quad -\frac{2224}{28704375}
$$
分别对应两种输入。较低次数的此矩全为零，故其任意凸组合在充分小的正 $\epsilon$ 下均有 $\mu_0(u\bar u v\bar v\,\partial_u\partial_v g)<0$。

因此对一阶目标，(5) 中每个位置的混合导数非负也过强。这里并未将这些项乘上真实权 $a'_{ij}$，更未计入 (5) 首项，故与[四点图上的正关联](../dimer-hit/cubic/tetrahedron.md)相容。
