# 在镜面荷的条件下估计同圈三访和跨带重叠尾

**研究推导，待复核。** 三维铁磁 XY 在过点镜面的折叠中，总方向 $\eta$ 在镜面上也配对，形成整圈。下面证明不同时间带之间重叠的**一阶尾**。只需原磁二点在小盒的一次和。主要困难是一份三角上界含三个随机配分比，而这三个比值各自只容易控制到二次。这里把截断高度按同一次镜面荷的二次范数选择。

## 结论

采用[过点折叠](../../../ising-to-o-n/work/sector/fold.md#有限图的折叠参数)。先在镜面对称的有限自由盒中，条件于无向边副本重数，独立取总定向 $\eta$ 及差定向 $\alpha$。内部两者平衡，镜面上只要求 $\eta$ 平衡。在**全部**点对 $\eta$ 作均匀入出双射。按[单纯形权](../../../ising-to-o-n/work/sector/residue/fold-moment.md#共同实现)给每条 $\eta$ 闭迹 $p$ 在内部点 $u$ 的各次访问分配总重 $L_p(u)$。这些权及 $\eta$ 配对可独立于另一套配对与权抽取。

格距倒数 $R\to\infty$，$\beta_R\in(0,\beta_\chi]$，$b=g_R(R)$，$g_R$ 为全格自由磁轴值。取负半空间的固定紧盒 $K$，距面严格为正，记 $d\nu_R(u)=R^{-3}$ 于 $u/R\in K$。设所有固定正倍数的轴值与 $b$ 可比，磁盒和 $X_R\lesssim R^3 b$。再设某个 $\gamma>0$ 使
$$
       \limsup_R \frac1{R^3 b}
                    \sum_{|v|_\infty\le r R}G_R(v)
                              \le C r^\gamma\qquad(0<r\le1).         \tag{1}
$$
$G_R$ 指全格复磁二点。下文的重点是[有限总谱重的高斯磁核](../bound/gaussian.md#所用输入)。那里由无接触及分离收敛，左边至多 $C r^2$，因为极限核在正距被 $C/|v|$ 控制。**没有用原格的平方和。**

$Y,Z\subset K$ 为两窗，最大范数间隔至少 $1/k$，$k\ge1$。定义
$$
 \begin{aligned}
    A_p&=\int_Y L_p(u)\,d\nu_R(u),\qquad
    B_p=\int_Z L_p(v)\,d\nu_R(v),\\
    W&=b^{-2}\sum_p A_p B_p .
 \end{aligned}
$$
积分下标表示按缩放后的位置取点。存在 $\epsilon>0$ 和有限 $C,m$ 使对每个固定 $k,T\ge1$，
$$
       \boxed{\qquad
            \limsup_R\,\mathbb E[W\mathbf1_{W>T}]
                        \le C(1+k)^m T^{-\epsilon} .
       \qquad}                                                      \tag{2}
$$
所有极限先对每个 $R$ 取镜像盒耗尽上极限。常数可依赖 $K$、(1) 及固定倍率的磁比较。只要求小盒一次和依次趋零时，对固定 $k$ 仍有一阶一致可积，末尾给出这个版本。

## 固定镜面 Fourier 指标

镜面内的耦合平分。以 $D$ 表相应单侧图，含旧镜面 $H$。写 $Z_D(s)$ 为任意整数荷表 $s$ 的未归一化角角色积分。全图配分为 $\sum_h Z_D(h)^2$，$h$ 是支在 $H$ 上的零和整数荷。先按此权抽 $h$，再令单侧两个独立副本带 $h,-h$。把两者按原方向合成 $\eta$，第二份反向后合成 $\alpha$。这正是上述无源全图配对的边缘律。确实对面内的同一耦合也可把每条副本染成左右两色，$h$ 恰好记录两侧在面上的不平衡，合计仍为零。条件于 $h$ 后，$\eta$ 在每点平衡，$\alpha$ 带 $2h$，方向的选择不再需要其它约束。每条无向副本上总向和差向相同给第一色，反向给第二色。以下只用 $Z_D(h)>0$ 的情形。

省略 $\delta$，写
$$
        f_{uv}=\frac{Z_D(h+u-v)}{Z_D(h)},\qquad
        e_{uv}=f_{uv}-G_{uv},
$$
$G$ 为当前有限全图磁二点，$u,v$ 在左侧，$u'$ 指原来的镜像。$f$ 非负，可不对称。由两副本重合于镜面，
$$
  \mathbb E_h f_{uv}=G_{uv},\qquad
  \mathbb E_h f_{uv}^2=\langle z_u z_{v'}\bar z_v\bar z_{u'}\rangle .
$$
这里 $\mathbb E_h$ 表对 $h$ 的外层平均。有限盒连通且所有内部边强为正，故所有零和 $h$ 的分母都正。由[复 Wick](../../../ising-to-o-n/work/loop/overlap.md)，
$$
            \mathbb E_h |e_{uv}|^2
                    \le G_{uu'}G_{vv'}\le C_K b^2 .                \tag{3}
$$
最后的估计对任意近的 $u,v$ 一致，$u=v$ 时左端恰为零。这是保留中心 $G$ 的作用。

## 一个根上的三角上界

在上述固定 $h$ 律中有
$$
 \boxed{\quad
  \mathbb E\!\left[\sum_p L_p(x)L_p(y)L_p(o)\mid h\right]
       \le C\big(f_{xy}f_{yo}f_{ox}+f_{yx}f_{xo}f_{oy}\big).
       \quad}                                                       \tag{4}
$$
这里 $o$ 与 $x,y$ 不同，允许 $x=y$。先给出完整计数。把 $o$ 当作唯一的新根，临时去掉该点的 $\eta$ 配对。所有从根出发回根的段均称活动迹。其在 $x$ 的总权为 $\Lambda_x^o$。原来三标同圈要求 $x,y$ 所在段都活动，故左边至多 $\mathbb E[\Lambda_x^o\Lambda_y^o\mid h]$。恢复根处的均匀配对时并不改变内部各点的单纯形权。

以下两副本的 $h$ 保留在**未配对**的差方向，活动性取总方向。这一点与[单点镜面](../../../ising-to-o-n/work/sector/residue/cactus.md#把根点也配对)中两方向可互换的无荷情形有别。令
$$
  S_1=\frac{Z_D(h+x+y-2o) Z_D(h-x-y+2o)}{Z_D(h)^2},
  \qquad S_2=f_{xy} f_{yx}.
$$
披露全部活动迹和它们的差方向。按[配对阶乘拆分 (4)](../../../ising-to-o-n/work/sector/fold.md#有限图的折叠参数)，余半边在 $w\ne o$ 得到权 $p_w=\sqrt{t_w}$，删除根的未披露边。余图耦合记为 $J'$。两层余荷相反，记为 $q,-q$，其中 $q$ 已包括 $h$ 及披露副本引起的差向散度的一半。该散度在每点为偶数，因每条披露段在内部成对且两端同在根。以 $\rho$ 收纳披露权及分母 $Z_D(h)^2$ 的倒数，写
$$
 Z_0=Z_{J'}(q),\quad X=Z_{J'}(q+x-y),\quad
 Y_0=Z_{J'}(q+y-x),\qquad P=p_xp_y .
$$
内积在 $L^2(\rho)$ 中取，不除以 $Z_0$。有
$$
 \begin{aligned}
  2\mathbb E[\Lambda_x^o\Lambda_y^o\mid h]
                 &= S_1+S_2-\langle PX,PY_0\rangle,\\
  \|Z_0\|^2&=1,\qquad \|X\|^2=f_{xy}^2,\qquad
                            \|Y_0\|^2=f_{yx}^2,\\
  \langle PX,Z_0\rangle&=f_{xy}-f_{xo}f_{oy},\qquad
  \langle PY_0,Z_0\rangle=f_{yx}-f_{yo}f_{ox}.
 \end{aligned}                                                       \tag{5}
$$
第一式与[双标切开 (6)](../../../ising-to-o-n/work/sector/residue/fold-moment.md#二点的精确式)的标签计数相同。具体地，两个标记处于不同活动迹时，切开后四端均通根，给 $S_1$，由 $\eta$ 外荷 $2x+2y-4o$ 得到。同一活动迹给一条异点直连。$S_2$ 所加的 $\eta$ 外荷为 $2x-2y$，四端全通根仍给 $S_1$，恰一条直连的标签数为同迹双标的两倍。两条直连时可先披露所有活动迹，四个余端给 $P^2$，两层余荷同时加 $x-y$，即内积项。所有根处的散度由总荷自动决定，临时不配对不带额外阶乘。其余任何点，包括旧镜面点，都按完整的总方向配对。第二行的平方范数只在 $\alpha$ 层另增 $\pm2(x-y)$，$\eta$ 不加端，故不付 $P$。第三行在两方向同时加 $x-y$。两枚 $\eta$ 标签直接相连时为该内积，均去根时反转一条根段得到 $\eta$ 增量 $x+y-2o$，还原为第一副本 $h+x-o$、第二副本 $-h+y-o$，即给 $f_{xo}f_{oy}$。交换 $x,y$ 给最后一式。这里对源的改变均只涉及明列出的定向约束。若 $x=y$，直接用 $\Lambda_x^o\le1$ 及单标切开给 $\mathbb E[\Lambda_x^o\mid h]=f_{xo}f_{ox}$，已足够证明 (4)。

记 $a=f_{xy}, a'=f_{yx}, d=f_{xo}f_{oy}, d'=f_{yo}f_{ox}$。由 (5) 及 $0\le P\le1$，
$$
 \|PX-aZ_0\|^2\le 2ad,\quad
 \|PY_0-a'Z_0\|^2\le 2a'd',\quad
 \langle PX,PY_0\rangle\ge aa'-2(ad'+a'd).
$$
又有
$$
 \frac{Z_D(h+x+y-2o)}{Z_D(h)}\le f_{xo}f_{yo}
$$
及同时变号的版本。为证，将分子乘一次 $Z_D(h)$。所比较的两个乘积有相同总向荷 $2h+x+y-2o$。左边的差向荷 $x+y-2o$ 的定向数不超过右边 $x-y$ 的定向数，因为在 $o$ 外配对，前者把两枚外端都送至 $o$，反转一条段就给后者的子事件。这里可按[双定向计数](../../../ising-to-o-n/work/switch/identity.md)逐重图处理。因此 $S_1\le dd'\le ad'$，最后一步用 (5) 的 $d\le a$。代入第一行即证 (4)。

## 把三阶所需的高度留在条件律内

在 $L^2(\nu_R)$ 中将矩阵当成积分核，记 $\|\cdot\|_{\rm op}$ 和 $\|\cdot\|_{\rm HS}$ 为算子与 Hilbert–Schmidt 范数。置
$$
  M_h^2=b^2+\iint_{K^2}
     \left(1+\frac{R^2}{(1+|u-v|_\infty)^2}\right)
                             |e_{uv}|^2\,d\nu_R(u)d\nu_R(v).
$$
由于空间为三维，(3) 给 $\mathbb E_h M_h^2\le C_K b^2$，包括对角。矩阵 $f=G+e$ 在 $K$ 内满足
$$
 \begin{aligned}
      \|f\|_{\rm op}&\le C M_h,\\
      \|\mathbf1_Y f\mathbf1_Z\|_{\rm HS}
                 +\|\mathbf1_Z f\mathbf1_Y\|_{\rm HS}
                          &\le C(1+k)^3 M_h,\\
      \|\mathbf1_{|u-v|_\infty\le rR}\, f_{uv}\|_{\rm op}
                          &\le C r^\sigma M_h,\qquad
                           \sigma=\min(1,\gamma).
 \end{aligned}                                                       \tag{6}
$$
这里 $r>0$ 固定，$R$ 充分大，最后一行的示性函数乘在核上。确实，$G$ 对全盒的行和及列和至多 $C b$，近带用 (1) 取 $C r^\gamma b$。分离窗之间 $G\le C(1+k)^3 b$ 由坐标压缩与 $X_R$ 即得。余项的近带 Hilbert–Schmidt 范数至多 $(r+R^{-1})M_h$，其余两界也由定义直接得到。

令
$$
 A_{p,r}^{(2)}=\iint_{Y^2}\mathbf1_{|u-v|_\infty\le r R}
               L_p(u)L_p(v)\,d\nu_R(u)d\nu_R(v)
$$
并类似定义 $B_{p,r}^{(2)}$。由 (4)，得
$$
 \begin{aligned}
 \mathbb E\left[\sum_p(A_p^2 B_p+A_p B_p^2)\mid h\right]
              &\le C(1+k)^6 M_h^3,\\
 \mathbb E\left[\sum_p(A_{p,r}^{(2)}B_p+A_p B_{p,r}^{(2)})\mid h\right]
              &\le C(1+k)^6 r^\sigma M_h^3.
 \end{aligned}                                                       \tag{7}
$$
例如 $x,y\in Y,o\in Z$ 的一项三角积分是三个算子的乘积迹。一条边取第一或第三个算子界，两条跨窗边取第二个 Hilbert–Schmidt 界，反向三角作相同估计。到这里尚未对 $M_h^3$ 求平均。

## 四个分开的位置

记 $Q_p=A_p B_p$，$L=\sum_p Q_p$。不固定 $h$ 时，
$$
   \mathbb E\sum_{p\ne p'}Q_p Q_{p'}\le C(1+k)^{12} b^4 .             \tag{8}
$$
在两个被标的不同 $\eta$ 圈上各切开一枚 $Y$ 标和一枚 $Z$ 标，将两条段都定为从相应 $Y$ 标到 $Z$ 标，保留 $\alpha$。原来每对标签一正一负，可由标签恢复，至多损失固定因子。总方向新外荷在每个 $Y$ 标为 $+2$，每个 $Z$ 标为 $-2$，在全图即为 $Y$ 及其镜像的四正腿和 $Z$ 及其镜像的四负腿。每条正负配对边都有距离 $\gtrsim_K R/(1+k)$，复 Wick 即得上界。这里先撤去镜面荷条件，$\eta$ 的换向可穿旧镜面。各窗内位置重复也用带标签插入。

另有
$$
   \mathbb E\sum_p (A_p^2-A_{p,r}^{(2)})(B_p^2-B_{p,r}^{(2)})
                     \le C(1+k+r^{-1})^{12} b^4 .                   \tag{9}
$$
因在同一条 $\eta$ 闭迹上有四枚标，沿圈按遇到的次序交替指定为双正、双负、双正、双负。每一段的两端都可由总方向反转达到。将所有有标签的循环次序及其起始符号逐一固定，只花有界个数的八点读数。此时同号腿可以分别落在不同的窗，但所有四点两两互离，反射点也互离，故仍可用复 Wick。两式只比较带标签重数的质量，均不要求圈的独立性。

## 大值只须关心一条闭迹

将 $L>T b^2$ 且 $\max_p Q_p\le L/2$ 的部分用 $L^2\le2\sum_{p\ne p'}Q_p Q_{p'}$ 支付。余下部分取唯一 $Q_p>L/2$ 的圈，记作 $p_*$。若
$$
      A_{p_*,r}^{(2)}\le A_{p_*}^2/2,\qquad
      B_{p_*,r}^{(2)}\le B_{p_*}^2/2,
$$
则 (9) 内的和至少为 $L^2/16$。因此这两种情形给 $\mathbb E[W\mathbf1_{W>T}]$ 的贡献至多 $C(1+k+r^{-1})^{12}/T$。

考虑 $A_{p_*,r}^{(2)}>A_{p_*}^2/2$，固定 $h$，简写 $A=A_{p_*},B=B_{p_*}$。取 $0<r<1$。

* 若 $A\ge r^{2\sigma/3}M_h$，则
  $$
     L\le 2AB\le
              \frac{4}{r^{2\sigma/3}M_h}\sum_p A_{p,r}^{(2)}B_p .
  $$
  由 (7) 此部分的条件一阶期望至多 $C(1+k)^6 r^{\sigma/3}M_h^2$。
* 若 $B\ge r^{-\sigma/3}M_h$，用 $L\le 2 r^{\sigma/3}\sum_p A_p B_p^2/M_h$ 和 (7) 第一行，得同一界。
* 余下情形 $L\le2AB\le2r^{\sigma/3}M_h^2$。

$B_{p_*,r}^{(2)}>B_{p_*}^2/2$ 时交换两窗。现只须平均 $M_h^2$。由此
$$
     \limsup_R\mathbb E[W\mathbf1_{W>T}]
          \le C(1+k)^{12}\big(T^{-1}r^{-12}+r^{\sigma/3}\big).
$$
取 $r=\tfrac12 T^{-1/24}$ 即证 (2)，可用 $\epsilon=\sigma/72$。若 (1) 仅有模量 $\omega(r)\downarrow0$，将 (6)–(7) 中的 $r^\sigma$ 换成 $\omega(r)+r$，同样按三分之一次和三分之二次选阈值。固定 $r$ 先让 $T\to\infty$，再取 $r\downarrow0$，得所述定性结论。

此处 $\eta$ 与 $\alpha$ 的角色不能直接对换。尤其在 (5) 取每份 $h$ 的中心后，(7) 是条件三阶界，尚无从 (3) 取得均匀三阶矩。用于[触面总权的高斯检验](../bound/gaussian.md)时，可直接另抽总方向探针，避开把 (2) 提升成跨带二阶矩的步骤。
