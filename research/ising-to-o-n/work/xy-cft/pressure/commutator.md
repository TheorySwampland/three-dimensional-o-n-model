# 两个振幅标记核的交换子与纵向差

取任意有限铁磁 XY 图，$J$ 为对称边强矩阵，$J_{ii}=0$。外场为同一方向上的 $h_i\ge0$，记该方向及垂直方向的实际自旋为 $X_i,Y_i$，$m_i=\mathbb E X_i$、$K_{ij}=\mathbb E Y_iY_j$。本页证明[两色标记角流](../winding/drift.md)的一种矩阵形式。它不需要任一普通协方差矩阵的逆，也不要求额外场。以下为研究推导，待复核。

## 一　整张交换子

用[标记核](../../continuity/scalar-variance/transport.md)的两正交轴，在这两轴外场表分别为 $\ell=h\cos\varphi,r=h\sin\varphi$，$0\le\varphi\le\pi/2$。用 $t_i$ 表象限角，$a_i=\cos t_i,b_i=\sin t_i$。给定 $t$，两套自旋坐标分别为 $a_i\sigma_i,b_i\tau_i$。设 $K^1,K^2$ 是对应标记核，它们对称且平均都等于 $K$。把实数表 $g$ 也作为对角矩阵，写
$$
                D=[g,J],\qquad D_{ij}=(g_i-g_j)J_{ij}.
$$
则有完整矩阵恒等式
$$
                      \boxed{\quad
                      \mathbb E[K^1 D K^2]=[g,K].
                      \quad}                                         \tag{1}
$$
特别，对任意实表 $d,e$，
$$
       \mathbb E\sum_{ij}D_{ij}(K^1d)_i(K^2 e)_j
                         =\sum_{ij}(g_i-g_j)d_i K_{ij}e_j .
$$
当 $d=u,e=v$ 支撑互离，$g=1$ 于 $u$ 端、$g=0$ 于 $v$ 端，就得到端角曲率。

**证明。** 与[乘积的散度](../../continuity/scalar-variance/transport.md#二乘积的散度)一样，记 $P_i^d,Q_i^e$ 为未归一的两色标记，$Z_1,Z_2$ 为两份符号配分。在每个 $i$ 有
$$
 \frac{\partial_{t_i}(P_i^d Q_i^e)}{Z_1 Z_2}
     =-d_i(K^2 e)_i+e_i(K^1d)_i
       +\sum_j J_{ij}\big[(K^1d)_i(K^2e)_j
                                   -(K^1d)_j(K^2e)_i\big].
$$
在 $t_i=0,\pi/2$ 上乘积为零。乘以 $g_i$ 后取振幅期望，再对 $i$ 求和即得 (1)。每点保留自己的 $g_i$ 后才对边求和，是得到矩阵式所需的一步。无场项按有限图连续性保留。

还有逐边读法。对任一实反对称矩阵 $B$，
$$
       \mathbb E\operatorname{tr}(B^{\mathsf T} K^1 D K^2)
                    =\sum_{ij}B_{ij}(g_i-g_j)K_{ij}.                \tag{2}
$$
特别取 $B=D$，右侧正是 $\sum_{\{i,j\}}2J_{ij}(g_i-g_j)^2K_{ij}$，无向边只计一次。

## 二　沿外场和横向取轴

现在取 $\varphi=0$。记
$$
   x_i=\mathbb E[X_i\mid t],\qquad U=\mathbb E[XX^{\mathsf T}\mid t],
   \qquad V=\mathbb E[YY^{\mathsf T}\mid t]=K^2 ,
$$
最后的等号来自第二色没有外场，两个标记只能相连。置
$$
    P=K^1-\operatorname{Cov}(X\mid t),\qquad
    R=U-K^1=xx^{\mathsf T}-P.
$$
按[标记势的条件协方差比较](../../continuity/scalar-variance/potential.md#一条件协方差消去非局部源)，有逐项的
$0\le P_{ij},R_{ij}\le x_i x_j$。这里只用逐项比较。$R$ 无须半正定。

记 $H_{ij}=\mathbb E[X_iX_j-Y_iY_j]$，则 $\mathbb E R=H$，
$0\le H_{ij}\le m_i m_j$，后一步用纵向截断二点不超过横向二点。令
$$
 T(g)=\sum_i h_i m_i g_i^2-(hg)^{\mathsf T}K(hg),
              \qquad (hg)_i=h_i g_i .
$$
相位 Ward 公式给 $T(g)=\tfrac12\sum_{ij}h_i h_j K_{ij}(g_i-g_j)^2$。有
$$
 \boxed{\begin{aligned}
 T(g)
    &=\sum_{\{i,j\}}J_{ij}(g_i-g_j)^2H_{ij}
                           -\mathbb E\operatorname{tr}(D^{\mathsf T} R D V)\\
    &=\sum_{\{i,j\}}J_{ij}(g_i-g_j)^2H_{ij}
            +\mathbb E\operatorname{tr}(D^{\mathsf T} P D V)
            -\mathbb E[x^{\mathsf T}D V D^{\mathsf T}x].
 \end{aligned}}                                                     \tag{3}
$$
事实上普通边上加 $t(g_i-g_j)$ 的相位后，可换元把相位全移至外场，故在零处的负对数曲率为 $T(g)$。直接对边微分给
$$
 T(g)=\sum_{\{i,j\}}J_{ij}(g_i-g_j)^2\mathbb E[X_iX_j+Y_iY_j]
                                     -\mathbb E(X^{\mathsf T} D Y)^2 .
$$
由给定振幅后的两色独立，末项等于 $\mathbb E\operatorname{tr}(D^{\mathsf T} U D V)$。代入 (2) 后两份横向项恰消去。

## 三　四个端标都到达场

在任意 $\varphi$ 下，记 $U^1,U^2$ 为各色给定 $t$ 后坐标的**非中心**二阶矩阵，$R^s=U^s-K^s$。写 $z_i=X_i+\mathrm iY_i$，坐标仍相对于外场。则
$$
     \boxed{\quad
      \mathbb E[R^1_{ij}R^2_{kl}]
       =\cos^2\varphi\,\sin^2\varphi\,
                        \mathbb E[z_i z_j z_k z_l] .
       \quad}                                                       \tag{4}
$$
这里允许标签重合。因此任意反对称矩阵 $B$ 都有
$\mathbb E[R^1 B R^2]=0$。特别地，两色都只保留未互连的标记，按带符号方向作配对后恰好消失。

为证 (4)，固定振幅，把每色的边和场展开为带编号的单项式，按[条件配对](../../continuity/road.md#一全格参数与能量)在每点同色半边间均匀配对。给定配对后，$R^1$ 保留两个第一色标签互不接通的项，因而各自走到第一色场腿。第二色相同。振幅的真实边缘消去两份条件分母。若某点两色半边数（含读数）为 $2p,2q$，每种给定的同色配对的局部积分权是
$$
  \frac{\mathbb E_0[a^{2p}b^{2q}]}{(2p-1)!!(2q-1)!!}
                   =\frac1{2^{p+q}(p+q)!}.
$$
这里 $\mathbb E_0$ 为均匀象限角，按 $(-1)!!=1$。边上的分色及编号合并后，正是原 XY 图上全部半边的普通配对权。现在给出四个 $z$，它们的向量都是 $e+\mathrm i e^\perp$，两两作双线性收缩为零，碰到场向量 $e$ 时为一。因此只有四标签都接到场腿的项保留，和左侧所选项完全相同。左侧指定颜色的两对开路各有两个场端点，合付 $\cos^2\varphi\sin^2\varphi$。其余开路和闭路的颜色求和一样，得 (4)。

## 四　中段的负谱

回到[标准柱](../charge/soft.md)及非零全格距极限，取曲率纪录 $T\ge1$。用 $g$ 在中央半段线性插值，两端保持 $1,0$，$h=u+v$，则 $T(g)=T$，且
$$
 \sum_{\{i,j\}}J_{ij}(g_i-g_j)^2H_{ij}
      \le C R_{\rm cyl} a_{R_{\rm cyl}}^2 T^{1-\delta}=o(T).
$$
这里 $R_{\rm cyl}$ 是柱半长减一，用下标区分矩阵 $R$。只用了[严格二点下端](../normalization.md)及一臂增益。故一个充分的反证条件为
$$
 \limsup \frac1T\,\mathbb E\operatorname{tr}
              \big(D^{\mathsf T}R_-D V\big)<1,                     \tag{5}
$$
其中 $R_-$ 是 $R$ 的负谱部分，且可先将 $R$ 限制到 $D$ 的活动点再取负谱。的确 $V$ 半正定，(3) 的第一行给出反向下极限至少为一。这个余量来自振幅上纵向非中心核与标记核的差。不能因为二者逐项有序就省略负谱。这里未验证 (5)。
