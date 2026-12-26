# 稀疏诱导环带与横向逆核的分离块

**条件推导，待复核。** 在[镜像小盒削弱](../smoothing/defect.md)的前提下，取 $x=0,\ y=Re_1$，记 $p$ 为该页削弱，$\theta$ 为中垂面反射，$M=D(p)>0$。用
$$
        g_s=a_s^2=G_\infty(0,se_1),\qquad q=2\Delta,\quad
                       1<q<3/2 ,
$$
其中 $G_\infty$ 是全格点积二点。[非零全格距磁极限](../normalization.md)与[严格指数](../endpoint/strict.md)给 $g_s$ 正规变化，幂为 $-q$。假设[标准柱曲率界](../../os/vector/twist.md) H。

## 可以只留诱导子图

置 $l=\lfloor R/4\rfloor,\ L=\lfloor R/2\rfloor$，记
$$
        S=\partial Q_l,\qquad B=\partial Q_L,\qquad
          A=\{i\in\mathbb Z^3:l<|i|_\infty<L\}.
$$
若有上述削弱，则存在随机 $D\subset A$，使每份实现保留下述性质。在 $D\cup S\cup B$ 上取**诱导子图**，所有保留的边强度都是 $\beta_\chi$，将 $S$ 和 $B$ 分别锁成一个自由角。两角的点积期望和相对扭转曲率 $\mathcal T_D$ 均至少为固定的正常数。同时
$$
            \boxed{\qquad\sup_{i\in A}\Pr(i\in D)
                           \le C\xi_R^2,\qquad \xi_R\to0 .\qquad}   \tag{1}
$$
这里 $\xi_R$ 可取在 $p$ 图及其镜像图上，$A$ 中各点到相应本端二点除以 $a_R M$ 后的最大值。因而对任意随 $R$ 变化的确定非负预算表，都有一份这样的诱导图，只耗掉整表 $O(\xi_R^2)$ 的权。与[任意弱化的环带](../pole/ring.md)相比这里控制了保留的顶点集，不要求任何边有非平凡的中间强度。

在充分大有限自由图上作 $p\,\theta p$ 的削弱，点积核记为 $G$，端权含相应振幅。由[削弱的性质 (1)](../smoothing/defect.md)，
$$
        G(x,y)\ge c M^2,\qquad
        G(x,i)+G(y,i)\le 2\xi_R M a_R\quad(i\in A).
$$
另有 $G(i,j)\gtrsim g_R$ 于 $A\times A$。确实在原格上由点值比较有该下界，去掉碰到两个削弱盒的普通桥至多损失 $o(g_R)$，用[两端均离开小盒的命中界](../../non-gaussianity/transport/box.md)。保留的步列在削弱后只会增重，见[留域路比较](../channel/potential.md)。这些比较也适用于 $i=j$，每个 $R$ 只需有限多次自由穷竭。

令 $e=(\delta_x+\delta_y)/M$，任取 $A$ 上概率 $\pi$，置 $f=\pi/a_R$。对 $e-tf$ 用[最佳分区 (2)](../kelvin/bond.md)，振幅先吸到边及端权中。有一对互补诱导子图 $P,N$，使
$$
 [G(e,e)-G^P(e,e)]+t^2[G(f,f)-G^N(f,f)]
                         \le 2t G(e,f)\le4t\xi_R .
$$
两项非负。取 $t=c/(8\xi_R)$，得 $G^P(x,y)\ge c M^2/2$，第二个方括号至多 $C\xi_R^2$。而该括号按第一端取在 $A\cap P$ 的各项已至少为 $c'\pi(A\cap P)$。取 $D=A\cap P$。在 $P$ 中补上可能缺少的两张边界，用两次[接线串联](../../lee/series.md#串联与分片)，两枚外腿的代价各至多为 $M$。确实从各自本端到相应接线层，要先经过定义 $M$ 的较近层。于是中段两角点积至少为 $c/2$，由[曲率与点积](../../lee/series.md#串联与分片)得到曲率下界。中段没有其它改动。

最后在所有满足该点积下界的 $D$ 与 $A$ 中各点之间作[有限极小极大](../kelvin/random.md#一张补图的势)，由每个 $\pi$ 都可使 $\pi(D)\le C\xi_R^2$ 得到 (1)。若把 $\xi_R$ 选为稍大的上界，同理成立。

## 横向二点的有限图公式

将 $S,B$ 都钉向第一轴。它们在 $D$ 上诱导的非负纵场为 $u,v$，即每个邻边付 $\beta_\chi$，$h=u+v$。在 $D$ 上取单位圆自旋 $(X_i,Y_i)$，写
$$
       K_{ij}=E_h[Y_iY_j],\qquad J=K^{-1},\qquad m_i=E_h X_i .
$$
$K$ 严格正定，因有限场密度处处正。由[标签角变分 (3)](../../lee/phase/rayleigh.md#标签相位与重定向)及全局 Ward，
$$
                       \mathcal T_D=u^{\mathsf T}K v,\qquad K h=m.
$$
任意实表 $\phi$ 在 $u$ 支撑取零、在 $v$ 支撑取一。记 $w_i=m_i\phi_i$，则
$$
 \boxed{\quad
    \mathcal T_D+(Jw-v)^{\mathsf T}K(Jw-v)
                     =-\sum_{i<j}J_{ij}m_i m_j(\phi_i-\phi_j)^2 .
 \quad}                                                            \tag{2}
$$
事实上右侧为 $w^{\mathsf T}Jw-\sum_i m_i\phi_i^2 h_i
=w^{\mathsf T}Jw-v^{\mathsf T}m$，与左侧相等。特别只需估计右侧的上界。无需假设 $J_{ij}$ 的符号，也没有把 $J$ 改成有限图的格点负 Laplace 算子。

## 只检验分离方块

固定 $1\le p_*<1/\Delta$，$p_*'$ 为共轭指数。令 $J$ 在 $D$ 外延零。在边长相等的两个二进立方块 $U,V$ 上，记 $J_{UV}$ 为从 $V$ 到 $U$ 的子阵。只考虑不相邻而两母块相邻或重合的块对，把同块和触角也计入相邻。另加入不同的相邻单点对。令
$$
     \mathcal M(D)=
           \max_{U,V} s^{6/p_*} g_s
                   \|J_{UV}\|_{\ell^{p_*}\longrightarrow\ell^{p_*'}},
             \qquad s=\operatorname{side}(U)=\operatorname{side}(V).
$$
格块用同一固定二进树，取边长 $O(R)$ 的包含盒作根。于是
$$
 \boxed{\qquad
          \mathcal T_D\le C\,\mathcal M(D)
                \frac{1}{R^3}\sum_{i\in D}
                  \left(\frac{a_{d_i}}{a_R}\right)^{p_*},
      \qquad d_i=\min(|i|_\infty-l,L-|i|_\infty).
       \qquad}                                                      \tag{3}
$$
特别若 (1) 成立，存在带前述点积下界的诱导图使
$$
            |D|\lesssim \xi_R^2 R^3,\qquad
                      \mathcal M(D)\gtrsim \xi_R^{-2}.               \tag{4}
$$
因此只要在这些稀疏诱导图有一个 $p_*$ 的尺度一致上界，即可排除[不可见三荷](../smoothing/defect.md)。$p_*=1$ 时，足够的是 $(1+|i-j|_\infty)^6 g_{1+|i-j|_\infty}(-J_{ij})_+\lesssim1$，因 (2) 只需负的非对角元。$p_*>1$ 时可以有块内抵消。

证明 (3)。先有
$$
             0\le m_i\le C a_{d_i},\qquad
          \sum_{i\in A}(a_{d_i}/a_R)^{p_*}\le C R^3 .
$$
首式把 $i$ 到两侧边界的距离以内补成完整图，外部全正，使用[一臂上界](../smoothing/scale.md)。次式取 $\Delta<b<1/p_*$，按 $a_d/a_R\le C(R/d)^b$ 及每层至多 $C R^2$ 点求和。$a_{d_i}\gtrsim a_R$，故按 (1) 对该权表取期望就从 (3) 得到 (4)。

取 $\phi$ 只依赖 $|i|_\infty$，在内外各四分之一宽度内分别为零及一，中间线性插值。每对不同点恰在一对所列方块内，取仍不相邻的最大尺度即可，例外为相邻单点对。每个块在给定尺度只有有界个伙伴，且块对内各点距至多为 $Cs$。用 $\phi$ 在块对内任一点的值作共同减项，两个块上减后的 $\phi$ 均为 $O(s/R)$。把平方差展开成三个乘积，故该对在 (2) 的总贡献绝对值至多
$$
         C\mathcal M(D) (s/R)^2
               \frac{\|m_U\|_{p_*}\|m_V\|_{p_*}}
                    {s^{6/p_*}g_s} .                               \tag{5}
$$
$m$ 同样在 $D$ 外补零。对于 $s\ge c_1 R$ 的有界个尺度，直接用 $\|m\|_{p_*}^{p_*}\le C R^3 a_R^{p_*}$ 及 $2/p_*>1$，得到 (3) 的右端。

取 $c_1$ 小，$s<c_1R$ 时，非零项两块内均有 $m_i\lesssim a_R$。按 $|D\cap U|\le s^3$，
$$
       \sum_U\|m_U\|_{p_*}^2
                  \lesssim g_R s^{3(2/p_*-1)} |D|.
$$
所以该尺度所有贡献至多
$$
        C\mathcal M(D)\frac{|D|}{R^3}\frac{R g_R}{s g_s}.
$$
因 $q>1$，最后一项按 $s$ 的二进档一致可和。合并即得 (3)。$p_*=1$ 的单侧版本将 (2) 中每项直接取正部后用同样求和。

## 缺口

[原格逆核](../kelvin/inverse.md)给未删边、零场的全格核分解出完全 Bernstein 主项与绝对三阶矩误差。(3) 要用的是有两端场、且只留诱导子图的实际横向逆核。对原核逐项减小的比较不能在取逆后原样使用。这里没有得到所需的块界。对固定有界间距倒是总有 $\|J\|_{\rm op}\le C$。对任意线性和选择平方系数较大的格点奇偶类，给定另一色后所选各点条件独立，因总邻强及纵场有界，条件方差逐个有正下界。故 (4) 要求发生在趋向无穷的块宽度上。
