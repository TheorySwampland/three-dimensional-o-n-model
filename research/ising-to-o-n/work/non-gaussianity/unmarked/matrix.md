# 在给定普通桥之后施加不对易的矩阵时间势

**研究推导，待复核。** 有限图先取 $N\ge2$。使用[单轴删圈](../twoplane/tilt.md)的径向配分 $B(q)$ 和裸路径 $R_{xy}$；本页磁实色 $Y_i\in\mathbb R^N$ 取实际自旋的 $\sqrt2$ 倍，已经含半径。各点给一个实对称半正定矩阵 $S_i$，不要求在共同的基上对角。记 $B_S$ 为带有
$$
                  \exp\!\left(-\tfrac12\sum_i Y_i^{\mathsf T}S_iY_i\right)
$$
的径向配分。以 $\gamma$ 表一条裸路或一枚有向裸圈，顺次停留在 $i_1,\ldots,i_k$，实际时间为 $t_1,\ldots,t_k$。写
$$
   U_S(\gamma)=e^{-t_1 S_{i_1}}\cdots e^{-t_k S_{i_k}},\qquad
          x(\gamma)=\sum_j t_j\operatorname{tr}S_{i_j}.
$$
圈上只用迹；换起点和反向都不改变迹。

## 正核与给定配对

取[无根圈测度](../driven/loop.md#指定圈) $\mathcal L$，保留步列和各次停留，即以 $\sum_i R_{ii}$ 除以总时长。含零步圈。置
$$
           d\Lambda_S(\gamma)=\tfrac12
                 [N-\operatorname{tr}U_S(\gamma)]\,d\mathcal L(\gamma).
$$
则对每个 $q>0$，
$$
   \boxed{\quad
      B(q)=\sum_{j\ge0}\frac1{j!}
              \int B_S\!\left(q-\sum_{\ell=1}^j T^{\gamma_\ell}\right)
                        \prod_{\ell=1}^j d\Lambda_S(\gamma_\ell) .
        \quad}                                                       \tag{1}
$$
仍约定只在全部余量为正时计权。所有项非负。将右侧除以左侧，抽取这份删圈历史，随后在余量上抽一份带 $S$ 的真实自旋。称其联合律为 $\mathbb P^q_S$。历史可以忘掉，也可以保留。

在 $\mathbb P^q_S$ 下取磁矩，**对历史平均**之后，等于在初始 $q$ 上开原来的零场普通桥，对每一配对及每个所选方向 $a\to b$ 乘
$$
                     a^{\mathsf T}U_S(\gamma)b
$$
再求和。允许不同分量的磁窗。若 $S$ 在若干固定互相正交的子空间上分块，一条路径不会接通两个不同的块。这些说法是带号积分恒等式，未要求 $U_S$ 的各矩阵元同号。

取充分大的径向 Laplace 参数 $s_i$，令
$$
         C=(\operatorname{diag}s-J/2)\otimes I_N,\qquad
         \mathsf S=\operatorname{diag}_i S_i .
$$
带势变换为共同常数乘 $\det(C+\mathsf S)^{-1/2}$，每对磁腿的核是 $(C+\mathsf S)^{-1}$。按格步展开逆阵，每次停留的因子为
$\int_0^\infty e^{-s_i t}e^{-t S_i}\,dt$。因此逆阵正是所称矩阵乘积的裸路变换。又
$$
 \begin{aligned}
   \int e^{-sT}\,d\Lambda_S
    &=\tfrac12\int_0^\infty
           \operatorname{Tr}\big[(C+aI)^{-1}
                       -(C+\mathsf S+aI)^{-1}\big]\,da\\
    &=\tfrac12\log\frac{\det(C+\mathsf S)}{\det C}.
 \end{aligned}
$$
第一式用总时长倒数的指数积分，第二式在上端用两行列式之比趋一。指数求和即证 (1)，磁矩再乘逆阵即可。在紧的正 $q$ 盒上，各项按停留次数的绝对一致收敛同[单纯形积分](../twoplane/tilt.md#负二次势和两条路)，只须注意下式把无根圈的时长分母消掉。故等式对每一 $q>0$ 成立。

## 与同迹的单轴势比较

逐圈有
$$
          1-e^{-x(\gamma)}\le N-\operatorname{tr}U_S(\gamma)
                                     \le x(\gamma).                 \tag{2}
$$
确实各奇异值 $\sigma_i$ 至多一，乘积为 $e^{-x}$。所以左侧至多 $\sum_i(1-\sigma_i)\le N-\operatorname{tr}U_S$。右侧将 $I-U_S$ 按各次停留作望远镜和，或沿时间积分 $\operatorname{tr}(U_S S_{i_j})$，利用前缀为收缩。

令 $S'_i=(\operatorname{tr}S_i) zz^{\mathsf T}$，$z$ 是一根固定单位轴。两份带历史律等价，来自 (1) 的密度为
$$
        \frac{d\mathbb P^q_S}{d\mathbb P^q_{S'}}
        =\exp\!\left(\tfrac12\sum_i Y_i^{\mathsf T}(S'_i-S_i)Y_i\right)
            \prod_{\ell}
          \frac{N-\operatorname{tr}U_S(\gamma_\ell)}
                         {1-\exp(-x(\gamma_\ell))}.                  \tag{3}
$$
若 $x=0$，两份均不给该圈质量。每个比值介于一和 $e^x$，后者由 $x\le e^x-1$ 得到。特别是任意两份逐点同迹的半正定矩阵势都可以这样互比。没有将各点的矩阵交换次序。

## 在普通桥的余图上统一取限

以下取 $N\ge3$，零场 W 及[可积纪录](../polar/moment.md)，不必取牛顿核。$S_i=S(i/R)/m_R$，$S$ 固定光滑紧支、逐点实对称半正定。$S'$ 也按上述定义。沿[全色磁链](../polar/all.md)的共同列，先按原始零场从 $\mathbf1$ 开任意固定条的指定配对普通桥 $\Gamma$，各端为非负光滑紧支窗，记未归一积分为 $d\Pi_\Gamma$。扣完它们的时间后为 $q$。允许空表，也允许另乘仅看所选桥的 $[0,1]$ 筛选权。写
$$
             d\mathcal P_S=d\Pi_\Gamma\,d\mathbb P^q_S .
$$
则对这两份总质量有界的测度列有
$$
           \mathcal P_S(E_R)\to0
                        \quad\Longleftrightarrow\quad
           \mathcal P_{S'}(E_R)\to0                                  \tag{4}
$$
对任一列可测事件成立，允许读取所有桥、历史及带势余图自旋。未对每个 $q$ 单独作此断言。

只需在两份测度下证明 (3) 的对数紧。先处理历史。对一枚被删圈按 (1) 指定后，未指定的所有圈和带势余图重新给出无场径向配分。因此由 (2)，$\sum_\ell x(\gamma_\ell)$ 的一阶积分至多为
$$
     \frac12\int d\Pi_\Gamma\int
                x(\gamma)^2\,\mathcal L(d\gamma)\,
                                \frac{B(q-T^\gamma)}{B(q)} .
$$
这是带两次实际时间的圈，加上原有的普通桥，固定阶有界。具体在圈上放两枚 $D_{12}$，其中 $D_{12}$ 是 $Y^1Y^2$ 的张量单位读数；在桥上用第三色，放开磁端的配对。按[正配对的积分界](../polar/uniform.md#平滑张量的矩)即得。

再看任意固定实对称无迹矩阵窗 $A$ 的
$$
          D_A=\frac1{2m_R}\sum_iY_i^{\mathsf T} A(i/R) Y_i .
$$
在 $\mathcal P_S$ 下有各固定阶一致矩界。证明偶次矩时将这些标记放进前面的配对公式。每枚张量接合两根腿，所有场腿都在这些二次标记内，故只留下若干圈。每段普通路乘 $U_S$，按次序乘矩阵再取迹。至少两枚标记的圈上，对矩阵用范数上界，留下原来的无势带标记圈乘常数。只有一枚标记的圈上用
$$
     \big|\operatorname{tr}(A U_S)\big|
          =\big|\operatorname{tr}(A(U_S-I))\big|
                    \le \|A\|_{\rm op}\,x(\gamma).
$$
这里也按时间积分收缩矩阵乘 $S_i$ 的迹范数。于是又多一枚实际时间标记。每枚一访圈按标记开根，$x$ 在全圈积分，恰给二访圈。对每一份给定次序的圈和原有桥，沿圈给相邻裸路不同实色，至多三色足够，所有切口用相应的非对角矩阵，所有窗用固定大窗上控。开链不必避开这些颜色，只在正展开中保留所需的一种配对。由同一固定矩界得到结论。此处的圈展开也直接由 (1) 和对 $B_S$ 的矩阵源微分得到，微分时删圈表不动。一般磁窗的偶矩则由收缩性直接受全同色零场磁矩上控。对 $S'$ 同理。

(3) 的首项对数是无迹读数，余项由历史控制。因此两方向的密度都能在**各自分子测度**下截断到固定上界，误差任意小。这就给 (4)，不需要格点张量具备统一的实指数矩。

## 两根轴上的点分裂

令 $X,Y$ 是两根不同实基色的磁读数。记 $D_{XY}(w)$ 为格点上 $m_R^{-1}\sum_i w(i/R)X_iY_i$，$w$ 为实光滑紧支窗。取非负光滑紧支近似单位 $\eta_{\epsilon,x}$，定义
$$
           H_\epsilon(w)=D_{XY}(w)
              -\alpha\int w(x)X(\eta_{\epsilon,x})
                                      Y(\eta_{\epsilon,x})\,dx .
$$
另取[二荷余核](../frequency/residual.md) $K_0=0$。在任何 $\mathcal P_S$ 下，先取格距后送 $\epsilon\downarrow0$，$H_\epsilon(w)$ 依测度趋零。若 $X,Y$ 位于 $S$ 始终保持的两个不同固定正交块内，则还有
$$
      \boxed{\qquad
         \lim_{\epsilon\downarrow0}\limsup_R
             \int |H_\epsilon(w)|^p\,d\mathcal P_S=0
                                      \qquad(1\le p<\infty).
             \qquad}                                                \tag{5}
$$
这里 $X,Y$ 可以在各自块内任取。$\Gamma$ 的端窗与 $w$ 无须分离。

为证，(3) 的 $z$ 选在两轴正交补。单轴删圈[逐点保留其余坐标](../twoplane/tilt.md#横向分量逐点不动)。所以 $\mathcal P_{S'}$ 中这两轴的读数就是原有 $\Gamma$ 后的无场读数。以 $z$ 读全体指定桥，放开非负端窗的配对，在给定 $X,Y$ 后可作此正上界。于是原图无余核的点分裂可以传过来，详见[余图的两轴逼近](../thickness/square.md#指定桥以后的无迹张量)，非对角方向也可旋转成两轴平方差。由 (4) 传给 $S$。实际用的是两个极限顺序下的概率界，(3) 的截断代价与 $\epsilon$ 无关。

为提高到 (5)，只需点分裂项的高矩。给定偶数 $2l$，将其展开，$w$ 放大为光滑非负包络。因 $X,Y$ 分属不同块，任何联通两块的磁配对都是零。其余每一项由收缩性受未加势、$X$ 腿全用第一色而 $Y$ 腿全用第二色时的同一项上控。再将 $\Gamma$ 各端放大到共同非负窗，染第三色放开配对。所余上界就是原图第三色偶矩乘两色平滑乘积的 $2l$ 次幂的物理平均。先固定 $\epsilon$，格距极限用 W 得独立磁高斯积分。两色平滑乘积在二阶均方收敛，因为 $G$ 局部平方可积；高斯固定阶矩比较给全部所需上界。这和 $D_{XY}$ 的高矩即得 (5)。

下一步将 (5) 用在[指定路径的一枚切口](split.md)，把矩阵有序时间积分化成只含普通磁端的指定配对。
