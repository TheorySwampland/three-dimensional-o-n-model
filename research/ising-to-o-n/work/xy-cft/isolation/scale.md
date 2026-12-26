# 立体角的一阶项等于真实格表的伸缩积分加端点

**条件恒等式，研究推导待复核。** 用[反演格中间宽度](../exit/angle.md#中间区域的一阶项)及[平坦局部形式](moment.md#相容条件)。在三个平移坐标以外加一个共同伸缩坐标。选取随伸缩一起移动的平移坐标，可逐级把立体角中四阶形式的体积项降到一阶。余下的是同一批局部梯度在实际格表放大时的配对，此式本身不证明其为零。

## 随格宽变化的坐标

格宽 $s=e^t$，以 $y\in\mathbb R^3$ 为无量纲首格坐标。相对格号 $i$ 的实际中心为 $s O(y+h_i)$，宽度 $s$，$O$ 是共同的空间正交变换。用归一磁窗加独立格噪声组成 $Y(t,y)$，噪声沿路径固定。取 $1\le k\le4$ 的局部交错形式
$$
                     \gamma_I=dt\wedge\beta_I+\delta_I ,
                      \qquad |I|=k ,
$$
其中 $\beta_I,\delta_I$ 都只含 $dy$ 方向。这些形式从磁窗数据按固定的规则拉回，对格号平移协变，半径 $CM$ 内可读，在 $\operatorname{diam}I>M$ 时为零。按[平移锥内区](moment.md#平移锥内区)取 $\langle A\rangle_*=\mathbb E_O\operatorname{Cov}(A,R_F)$，真场及噪声均在协方差内。写
$$
 \begin{split}
   F_k(t)&=\sum_{I:i_1=0}\int_{\mathbb R^3}
                    \langle\beta_I(h_{i_2},\ldots,h_{i_k})\rangle_*\,dy,\\
   M_k(t)&=\sum_{I:i_1=0}\int_{\mathbb R^3}
              \langle\delta_I(y,h_{i_2},\ldots,h_{i_k})\rangle_*\,dy,
                                                  \qquad 1\le k\le3
 \end{split}                                                       \tag{1}
$$
且第一行也定义 $F_4$。以下用 $0$ 代替任一重置的首格，故各偏移都从首格起算。误差形式为
$$
       E_I=d\gamma_I-\sum_j\gamma_{jI},\quad
       E_k(t)=\sum_{I:i_1=0}\int
              \langle E_I(\partial_t,y,h_{i_2},\ldots,h_{i_k})
                         \rangle_*\,dy\qquad (k\le3).
$$
式中三维向量代表对应的 $y$ 切向量。只须各固定阶路径微分在真实表中有足够的普通矩，并取[远端截止](../exit/far.md#远区的估计)充分大。固定紧 $t$ 区间上，一次 $t$ 微分至多增加 $1+|y|$ 的幂，$b\ge10$ 已足够作下文的分部积分和微分换序。

## 三级恒等式

有
$$
     \boxed{\qquad
            M'_k(t)+(4-k)F_k(t)=\frac{F_{k+1}(t)}{k+1}+E_k(t),
                                  \quad k=1,2,3 .
            \qquad}                                                \tag{2}
$$
实际上 $d\gamma_I$ 的 $dt$ 部分是 $\partial_t\delta_I-d_y\beta_I$。对 $\partial_t\delta_I$ 得 $M'_k$，因为 $y$ 与 $t$ 独立。固定 $u_2,\ldots,u_k$，有
$$
 \int(d_y\beta_I)(y,u_2,\ldots,u_k)\,dy
                 =-(4-k)\int\beta_I(u_2,\ldots,u_k)\,dy
$$
在配对后成立。对第一槽求导再分部积分给 $-3$，其余 $k-1$ 个槽各给 $+1$，都是导数落到 $y$ 上得到的项。

展开 $\sum_j\gamma_{jI}$，相应积分为 $\beta_{jI}(y,u_2,\ldots,u_k)$ 的和。设 $X_0=y+h_j,X_1=y,X_2=y+u_2,\ldots,X_k=y+u_k$，可直接把向量槽换为 $X_1,\ldots,X_k$。对任一槽换根等于将积分变量平移，$\partial_t$ 保持为全体实际位置和宽度的同时伸缩，所以 $\beta$ 不附加平移项。对省去的顶点作交错平均，新的向量外积为
$$
     \frac{1}{k+1}\sum_{a=0}^k(-1)^a
              X_0\wedge\cdots\wedge\widehat X_a\wedge\cdots\wedge X_k
       =\frac{1}{k+1}
               (X_1-X_0)\wedge\cdots\wedge(X_k-X_0).
$$
交错号与 $\gamma$ 换序一致。改以 $j$ 为首格得 $F_{k+1}/(k+1)$，从而得到 (2)。

## 特殊共形导数

记 $C_{u,v}(z,s)$ 为[外图三形式 (1)](../exit/angle.md#平坦规则与外图)的全平移积分，仍取
$$
                 K_z(x)=\frac{x+z|x|^2}{1+2z\cdot x+|z|^2|x|^2}.
$$
在 $s O(y+K_z(x))$ 的局部运动上也取同样的形式。用 $\widehat E_3$ 表以下数，
$$
     \widehat E_3(t)=\sum_{u,v}\int
       \left\langle E_{0uv}\left(
               \partial_{z,u\times v},\partial_{y_1},
                                       \partial_{y_2},\partial_{y_3}\right)
       \right\rangle_*\bigg|_{z=0}dy .
$$
其中 $u,v$ 直接作为格号向量。则
$$
      \boxed{\quad
            \sum_{u,v}(u\times v)\cdot\nabla_z C_{u,v}(0,s)
                           =\tfrac12 F_4(t)+\widehat E_3(t).
             \quad}                                                \tag{3}
$$
对 $\gamma_{0uv}$ 外微分后取一枚 $z$ 微分和三枚平移，所有平移全导数积分为零。剩下 $\sum_l\gamma_{l0uv}$ 及误差。记
$$
       k_a(x)=2(a\cdot x)x-|x|^2 a.
$$
$K_z$ 的一阶速度为 $-k_a$，将 $l$ 移到末尾再出一个负号。因此每个元组 $(0,u,v,l)$ 的主项为 $\gamma_{0uvl}$ 在速度 $k_{u\times v}$ 和三个单位平移上的取值。各速度均按共形权同时变换磁窗。循环平均后三个非零格给
$$
                N_0=u\times v+v\times l+l\times u
$$
除以三。再依次以四个格为根，投回同一坐标，得将第一槽改成
$$
              \frac1{12}\sum_{a=0}^3 k_{N_a}(x-h_a),\quad
          (h_0,h_1,h_2,h_3)=(0,u,v,l),\qquad
          (N_1,N_2,N_3)=(-v\times l,-l\times u,-u\times v).
$$
外积法向量中的正负号已包括格号换根的符号。现在 $\sum N_a=0$，$\sum h_a N_a^\top=-\det(u,v,l)\operatorname{Id}$。故二次速度消去，线性速度恰为 $\det(u,v,l)x/2$，常量平移因已占满三个平移槽而无贡献。共同伸缩的速度也可把 $x$ 加上任意固定向量，故主项为 $\tfrac12F_4$。以上恒等式只通过共形向量场的加减取得，磁窗的权微分本身也线性依赖向量场及其散度。

## 一阶余量

由 (2)–(3)，[中间宽度的主项 (5)](../exit/angle.md#中间区域的一阶项)在任意 $t_0\le t\le t_1$ 之间恰为
$$
 \boxed{\begin{split}
   -\frac1{72}\int_{t_0}^{t_1}
             \sum_{u,v}(u\times v)\cdot\nabla_z C_{u,v}(0,e^t)\,dt
      ={}&-\int_{t_0}^{t_1} F_1(t)\,dt
          -\left[\frac{M_1}3+\frac{M_2}{12}+\frac{M_3}{36}
            \right]_{t_0}^{t_1}\\
       &+\int_{t_0}^{t_1}\left(\frac{E_1}{3}
            +\frac{E_2}{12}+\frac{E_3}{36}
                            -\frac{\widehat E_3}{72}\right)dt .
 \end{split}}                                                      \tag{4}
$$
端点的三个系数与[平坦锥积分 (3)](moment.md#平移锥内区)一致。$M_k$ 正是该式右端不含数值系数的位置矩。小宽端用该处的极矢量估计，大宽端用[大窗挖孔](../exit/wide.md#真场外端与光滑测量)，后者在 $|y|\le CM$ 内只多付一个 $M$，外部用高能远端衰减。若令 $s$ 从 $\epsilon^{3/4}$ 增至 $\epsilon^{-1}$，在局部形式的系数及所需固定偏导有 $D_0$ 级的略高于二阶矩、(1) 所用的[原初投影相容误差](moment.md#相容条件)为 $e$ 时，故有
$$
         |M_k(t_0)|+|M_k(t_1)|
            \le C\mathcal A
                \left(M^C D_0\epsilon^{\eta'}
                                  +\epsilon^{-3} e\right)
$$
某个 $\eta'>0$。这里假定 $m\le\epsilon^{-1/20}$，$M=\lceil\epsilon^{-\kappa}\rceil$ 且 $\kappa$ 充分小。

若 $\gamma_0=\sum_a g_0^a(Y)dY_0^a$，则 $F_1$ 只有
$$
             F_1(t)=\int_{\mathbb R^3}
                 \left\langle \sum_a g_0^a(Y(t,y))
                                      \partial_tY_0^a(t,y)\right\rangle_*dy .
$$
即把整个格表连同首格一并放大，按格移平均后只取根读数。即使误差项和端点都已有幂次节省，单靠换根仍留下这一项。它与一枚固定球中的局部标量不同，$s$ 遍历了探针的全部典型长度。要由此得到割线余量还须控制这项尺度积分。
