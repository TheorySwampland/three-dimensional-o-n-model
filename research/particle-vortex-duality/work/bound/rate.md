# 磁盒和超过轴值时的定量两流下界

**原格推导，待复核。** 接[非零同号碰撞](../current/wedge.md)和[零同号碰撞](orbit.md)。本页允许磁盒和相对固定距离磁轴值任意大。给出了损失的次数，常数和所用的距离比例仍由紧性取得。即使按盒和归一时分离磁场完全消失，也可以用另一单位研究互异点上的磁矩。

## 结论

在三维零场最近邻 XY 的全格自由态，$R\to\infty$，$0<\beta_R\le\beta_\chi$。记磁点积二点为 $G_R$，轴值为 $g_R$，法向角流的负相关为 $N_R$。设
$$
 \begin{gathered}
    b=g_R(\lfloor R\rfloor),\qquad
    X_R=\sum_{|u|_\infty\le R}G_R(u),\qquad
    \kappa=\max\{1,X_R/(R^3 b)\},\\
    g_R(\lfloor sR\rfloor)\asymp_s b\qquad(s>0).
 \end{gathered}                                                       \tag{1}
$$
只要求最后一行对**每个固定倍率**成立。则有固定 $d>0$ 使
$$
       \boxed{\quad
         \liminf_R \kappa^6 R^4 N_R(\lfloor dR\rfloor)>0 .
       \quad}                                                        \tag{2}
$$
由[同温两轴比较](../../../ising-to-o-n/work/infrared/normal.md#转移空间上的恒等式)，切向亦成立。若分离磁矩按每腿 $b^{-1/2}$ 已有极限，且该极限的同号双碰撞不恒为零，幂 $6$ 可换为 $4$。

证明分成两步。先用已带活跃对的律估计总方向闭迹的尾，将[局域端口](../current/extra.md)中的盒和代价写成显式幂。再只用分离磁矩的坐标反射和面对角反射处理两种碰撞，无须把磁矩延拓成作用于一般测试的场。

## 插入活跃对后的闭迹

取坐标或面对角的过格点镜面 $H$，上撇号为关于 $H$ 的反射。下面在关于该面对称的有限自由盒中作带标记计算，$C$、$G$ 暂指盒内的角色磁矩及磁二点。固定 $R$ 后总先送盒耗尽。常数对一切充分大的盒一致，允许开始使用的盒大小依赖 $R$。所有宏观位置都取在左侧互相分离且与镜面正距分离的固定小盒内。

用[带额外磁荷的记号](../current/extra.md#额外磁腿的两次访问)。在 $x_1,\ldots,x_m$ 处各标一条不同的差方向 $\alpha$ 触面迹，$m=1,2$。记
$$
  D_m=\sum_{p_1,\ldots,p_m\ \text{互异}}\prod_{i=1}^m L_{p_i}(x_i),
  \qquad Q=\sum_{i=1}^m(x_i-x_i'),\qquad U=C(Q).
$$
由[异迹公式](../../../ising-to-o-n/work/sector/residue/fold-moment.md#任意阶镜面读数)及[互离时的下界](../current/extra.md#结论)，
$$
                         \mathbb E D_m=U\asymp b^m .
$$
下界先对全格用 (1) 和双副本 Cauchy，再对固定 $R$ 的有限个点表取足够大自由盒。把 $D_m/U$ 作为密度，记期望 $\mathbb E_*$。在这个律下，切开各标记把 $\alpha$ 改成带 $2\sum x_i$ 的方向，不改变总方向 $\eta$ 的闭迹与权。反向时所有新增外端均同号，必都到达面，所以不再附有其它事件限制。

沿用[镜面 Fourier 指标](../current/loop.md#固定镜面-fourier-指标)。记单侧图为 $D$，镜面荷 $h$ 的总量现为 $-m$，置 $s_h=h+\sum_i x_i$。半图上两份物理荷为 $s_h,-s_h$，$h$ 的概率正比于 $Z_D(s_h)^2$。条件于 $h$，总方向仍在全图配平，差方向的固定散度为 $2s_h$。取另外两个互离小盒 $Y,Z$，置 $K=Y\cup Z$。对 $u,v\in K$ 定义
$$
             f_{uv}=\frac{Z_D(s_h+u-v)}{Z_D(s_h)},\qquad
             e_{uv}=f_{uv}-G(u,v).
$$
$G(u,v)$ 是**未带荷**的有限全图二点。关键在于
$$
             \boxed{\qquad\mathbb E_* |e_{uv}|^2\le C b^2 .\qquad}   \tag{3}
$$
这里对盒内任意近的 $u,v$ 一致。只对两个平方项分别作复 Wick 会多付一条短边。

### 两枚偶极的同时居中

以 $z_x=\exp(i\theta_x)$，$d=u-v$ 表示荷，$d'=u'-v'$。由半图配分直接有
$$
          U\mathbb E_* |e_{uv}|^2
             =\left\langle z^Q
                  (z^d-G(u,v))(z^{-d'}-G(u,v))\right\rangle .
$$
事实上 $U\mathbb E_* f_{uv}=C(Q+d)=C(Q-d')$，$U\mathbb E_* f_{uv}^2=C(Q+d-d')$。若 $u=v$ 右边为零。其余情形用[两副本同时居中](../../../ising-to-o-n/work/xy-cft/surface/buffer.md#多条短边同时居中)的带外腿版本，以下给出所需的格点细节。

用独立副本 $\widetilde z$，记 $B_r=z^r-\widetilde z^r$。则
$$
 \langle z^Q B_d B_{-d'}\rangle
       =U\mathbb E_* |e_{uv}|^2
                 +U\langle (z^d-G(u,v))(z^{-d'}-G(u,v))\rangle .
$$
左边绝对值至多 $C b^{m+2}$，第二项中两偶极的期望绝对值至多 $C b^2$。为证这两界，同样处理保留 $Q$ 与删去 $Q$ 两种情形。在[双副本定向数](../../../ising-to-o-n/work/switch/identity.md#定向数)中，和向的全部外腿固定。差向在每枚偶极上的两腿可同时保持或同时反号，系数依次为正、负。其它外腿先固定。对差向在各点配对后忘掉方向，把每枚偶极的两端再连成一个度二顶点。于是含偶极的分量是圈或两端在其它外腿的路。仅含一枚偶极的圈可公平反转，两个系数异号而相消。

余下的圈恰含两枚偶极。把圈上的两枚偶极交替指定成两腿同出、两腿同入。在路上也作同样的交替指定，允许改动路端的差向外腿符号。每段都可定向，和向不动。保持全部标签与无向配对，原来各段方向至多有只依赖腿数的有限种恢复方法。内部闭圈权与逐点配对阶乘不变。旋回物理副本后，每枚偶极的两腿分属不同副本，其它外腿也各归某一副本。故任何一层的复 Wick 都不许使用两条可能的短边。全部其余边都付 $O(b)$，这给出两界及 (3)。

## 只有行和带上盒和因子

用 $d\nu=R^{-3}$ 的体积权，在总方向 $\eta$ 闭迹 $p$ 上记
$$
    A_p=\int_Y L_p^\eta(u)\,d\nu(u),\quad
    B_p=\int_Z L_p^\eta(u)\,d\nu(u),\quad
    W=b^{-2}\sum_p A_pB_p .
$$
有下述随 $\kappa$ 移动截断高度的一阶尾界，对上面所有活跃标的位置一致，
$$
  \boxed{\quad \lim_{T\to\infty}\limsup_R
                 \mathbb E_*[W\mathbf1_{W>T\kappa^2}]=0 .\quad}     \tag{4}
$$
外层上极限包含先送有限盒耗尽。等式保留了 $W$ 在原单位下的一阶读数，只有门槛移动。

记
$$
 M_h^2=b^2+\iint_{K^2}
          \left(1+\frac{R^2}{(1+|u-v|_\infty)^2}\right)
                    |e_{uv}|^2\,d\nu(u)d\nu(v).
$$
由三维可积性和 (3)，$\mathbb E_* M_h^2\lesssim b^2$。对固定 $0<r<1$，$R\ge 1/r$，沿用[三角上界 (4)](../current/loop.md#一个根上的三角上界)。该证明将固定的差向散度 $2h$ 留在未配对方向，所以直接换成 $2s_h$ 也成立。根在 $Y$ 或 $Z$，始终与固定外腿分离。此处只须把该页的核算子上界改成
$$
 \begin{aligned}
   \|f\|_{\rm op}&\lesssim \kappa b+M_h,\\
   \|\mathbf1_Y f\mathbf1_Z\|_{\rm HS}
       +\|\mathbf1_Z f\mathbf1_Y\|_{\rm HS}&\lesssim M_h,\\
   \|\mathbf1_{|u-v|_\infty\le r R}f_{uv}\|_{\rm op}
                       &\lesssim\kappa b+r M_h .
 \end{aligned}
$$
两种范数均在 $L^2(\nu)$ 中。确实 $G$ 的行列和至多 $C\kappa b$，跨窗值至多 $C b$。余项 $e$ 用加权平方和。若 $A_{p,r}^{(2)}$ 表在 $A_p^2$ 中仅取间距至多 $rR$ 的两点，则相应地
$$
 \begin{aligned}
      \mathbb E_*[\sum_p A_p^2B_p\mid h]
                             &\lesssim(\kappa b+M_h)M_h^2,\\
      \mathbb E_*[\sum_p A_{p,r}^{(2)}B_p\mid h]
                             &\lesssim(\kappa b+rM_h)M_h^2 .
 \end{aligned}                                                       \tag{5}
$$
互换两窗亦然。

为说明截断，设 $Q_p=A_pB_p$，$L=\sum Q_p$。在 $L>T\kappa^2 b^2$ 上，若 $\max Q_p\le L/2$，则 $L^2\le2\sum_{p\ne p'}Q_p Q_{p'}$。右边期望为 $O(b^4)$，见[不同圈双标](../current/loop.md#四个分开的位置)。这里要在原读数加上 $Q$，再除 $U$，仍然成立。确实两个被标的 $\eta$ 圈各自从 $Y$ 到 $Z$ 换向，物理层新增的正负标签分居两窗，原先 $Q$ 的位置离两窗有正距。

余下取唯一的 $Q_p>L/2$，写 $A=A_p,B=B_p$，由对称性可设 $A\ge B$。若 $A_{p,r}^{(2)}<A^2/6$，在 $A^3 B$ 中至少一半的质量来自四个两两互离的点，因三次抽取只有三对要删，且 $r$ 可取小于窗距。对各圈求和、取期望，这种分离质量至多 $C_r b^4$。沿圈按四标相遇次序交替换成双正和双负，仍保留 $Q$。此时八枚新增物理腿的任意两枚都互离，按 (1) 用[同圈四标](../current/loop.md#四个分开的位置)即可。由于 $L^2\le4 A^2B^2\le4 A^3B$，两种已处理情形对 (4) 的贡献合计至多 $C_r/T$。这里不要求 $C_r$ 随 $r$ 有幂界。

现在有 $A_{p,r}^{(2)}\ge A^2/6$ 且 $A\ge\sqrt{T/2}\,\kappa b$。

* 若 $M_h\le \kappa b/r$，用 $L\le 2 A^2B/A$ 及 (5) 第一行，条件期望至多 $C M_h^2/(r\sqrt T)$。
* 若 $M_h>\kappa b/r$ 且 $A\ge r^{1/3} M_h$，用 $L\le12 A_{p,r}^{(2)}B/A$ 及 (5) 第二行，条件期望至多 $C r^{2/3} M_h^2$。
* 其余情形 $L\le2A^2\le2 r^{2/3} M_h^2$。

故 (4) 左侧在取两个极限前有上界 $C_r/T+C/(r\sqrt T)+Cr^{2/3}$。先送 $T$ 再送 $r$ 即可。所需的实际 $P=b^{-2}\operatorname{Av}_{y,z}P_{yz}$ 用[总向探针](probe.md#一张图上保留两种配对)的 $P_{yz}$ 和独立概率窗定义，单点权至多 $C R^{-3}$，故被 $C W$ 支配，(4) 同样适用。

## 带活跃对的端口传递

记 $\Delta_R(a)=R^2\sqrt{N_R(\lfloor aR\rfloor)}$。固定离面距离、各小盒及端口的投影容差。按[单个标记的远端口](visit.md#用一对磁点的-ward-估计远端口)及[斜面版本](../current/extra.md#面对角的同一结论)，有足够小的固定 $a>0$ 使
$$
           V_1=b^{-1}\operatorname{Av}_{x_1}
                \sum_{p\ {\rm 坏}} L_p(x_1),
           \qquad \mathbb E V_1\le C\Delta_R(a).
$$
坏指至少一端超出该次取点的投影容差，仍先取自由盒耗尽上极限。单标记所用磁反射平方只以固定正距的轴值为上界，故不损失 $\kappa$。记 $D_{m,1}^*$ 为 $D_m$ 限制第一标坏后对全部 $x_i$ 独立平均，再除以 $b^m$。在 $P>T\kappa^2$ 的部分，撤掉坏标限制，按 (4) 有
$$
            \lim_{T\to\infty}\limsup_R
             \mathbb E[D_{m,1}^*P\,\mathbf1_{P>T\kappa^2}]=0.
$$
这里用了 $U/b^m\lesssim1$ 和 (4) 对全部 $x_i$ 的一致性。

在 $P\le T\kappa^2$ 的部分，$m=1$ 时直接付 $T\kappa^2\mathbb E V_1$。若 $m=2$，置 $M_i=b^{-1}\operatorname{Av}_{x_i}\sum_p L_p(x_i)$。由[已有活跃腿的双访 (4)](../current/extra.md#额外磁腿的两次访问)有
$$
                 \mathbb E[M_1M_2^2 P]\lesssim \kappa .
$$
该逐点证明只用互离边上界 $Cb$，唯一可能的短边为 $M_2$ 两次抽取间的磁二点，在平均中至多 $C\kappa b$。从而
$$
 \begin{aligned}
  \mathbb E[D_{2,1}^*P\,\mathbf1_{P\le T\kappa^2}]
     &\le\mathbb E[V_1 M_2 P\,\mathbf1_{P\le T\kappa^2}]\\
     &\le\left(T\kappa^2\mathbb E V_1\ \mathbb E[M_1M_2^2P]\right)^{1/2}
      \lesssim \sqrt{T\kappa^3\Delta_R(a)} .
 \end{aligned}                                                       \tag{6}
$$
互换两标相同。于是当对每个 $a>0$ 有
$$
                 \kappa^{m+1}\Delta_R(a)\longrightarrow0,           \tag{7}
$$
先固定 $T$，最后让 $T$ 趋于无穷，得到 $\mathbb E[D_{m,1}^*P]\to0$。由[端口换向](../current/extra.md#只须先传一个坏端口)，对 $Q+y+y'-z-z'$ 有该页原样的定位结论，误差为 $o(b^{m+2})$。这也包括面对角的两个半边读数取不同权的情形。

## 只保留互异点上的磁矩

若 (2) 失败，由单调性取对角子列使 (7) 对 $m=2$ 及每个固定正距成立。接下来每腿除以 $\sqrt b$。即使 $\kappa$ 无界仍可取互异点上全部磁矩的局部一致极限。确实在[分离解析图的整组平移](../../../ising-to-o-n/work/ward/flux/chart.md#整组平移的解析延拓)中，最小点距为固定正比例时，两个反射平方里的点距仍有固定比例下界。原证明用磁盒均值的地方直接用 (1) 和坐标压缩替换，反射平方仍给相应的 $b$ 幂。其余实格插值不需盒均值。取正常族子列即可，无须在对角集上有分布收敛。

限二点记作 $G_\infty$，四点记作 $F_{ab;cd}$。由[逐点尺度比较 (6)](../../../ising-to-o-n/work/continuity/prediction.md#逐点的尺度比较)及[坐标压缩](../../../ising-to-o-n/work/infrared/scale.md#自由态与两个方向的反射)得
$$
        G_\infty(x)\lesssim |x|^{-1}\quad(|x|\ge 2),\qquad
        G_\infty(x)\gtrsim |x|^{-1}\quad(0<|x|\le 1/2).
$$
小距离一式用一范数轴值下界。点裂极限记成向量函数
$$
   D(p-q)=\lim_{u,v\to p,\ w,z\to q}F_{uv;wz},
       \qquad 0\le D(p-q)\le 2G_\infty(p-q)^2,\quad p\ne q.          \tag{8}
$$

说明[同号点裂的卷积证明](../../../ising-to-o-n/work/xy-cft/endpoint/square.md#同时碰撞的任意两种速率)在这里的适用方式。两团固定分开时，只允许跨团配对，故四点在团内两腿接近甚至重复时有同一上界。固定平滑概率窗的同号团可由格点平均传递，先删团内小对角再用分离收敛，其余小对角只损失体积。所引文中亏损在任一团上的半正定性因而保留。两团间选坐标差最大的轴，沿该轴保留固定传播间隙。两侧镜像矩也只有跨面配对，故 (1) 仍给一致反射范数。沿法向和两个切向同时移动一团的 Lipschitz 界来自该间隙和[联合谱锥](../../../ising-to-o-n/work/ward/flux/cone.md)，不依赖团内裂距。由此所引文 (3)–(4) 及其卷积、极化步骤对每个固定的 $p-q\ne0$ 均可用。对仍互异的单个点表把窗缩到点，再取裂距极限，即得 (8)。此论证不要求一般磁窗有有限二次矩，也未将 $D$ 预设为径向函数。

### 斜向等号强迫周期

若 $D$ 不恒为零，只需 (7) 的 $m=1$ 情形。[斜面同时移荷 (3)–(6)](../current/wedge.md#带外荷的斜面)在原格的定位由 (6) 前后的单标结论给出，其它比较只涉及固定正距的磁上界、部分复 Wick、Ginibre 和 $G_\infty(x)\to\infty$ 于 $x\to0$。因此在该文最后的构形取 $L=a$、$0<c<a$，原样送双碰撞极限，仅保留向量及坐标反号对称，得到
$$
                        D(a,a,0)\le D(c,2a-c,0).                    \tag{9}
$$
以下直接排除这个不等式，不用连续旋转。

对任意面对角法向 $n$ 及 $x\cdot n>0$，令 $x_\parallel$ 为投到法向直线的向量，$x_\perp=x-x_\parallel$。则
$$
          D(x)\le D(x_\parallel),\qquad
          D(x)=D(x_\parallel)\ \text{且}\ x_\perp\ne0
                  \ \Longrightarrow\ D(x_\parallel)=0 .            \tag{10}
$$
事实上在距镜面 $|x_\parallel|/2$ 的平行面上，把两枚正腿放在每个中心的附近，使用反射正性，再按 (8) 同时缩到中心。对切向位移 $s,t$ 获得半正定核 $D(x_\parallel+s-t)$。每个有限表先点裂、再送格距极限、最后令裂距趋零，跨面距离始终严格为正。因此 Cauchy 给出第一式。若等号成立，位移差为 $x_\perp$ 的两向量平方差为零。沿该位移重复，所有整数 $j$ 都有 $D(x_\parallel+jx_\perp)=D(x_\parallel)$。由 (8) 及远距衰减得第二式。

给任一 $D(x)>0$，可选一条面对角线使投影非零。用 (10) 和立方对称得到某个 $D(a,a,0)>0$。在 (9) 右端沿 $(1,1,0)$ 再用 (10)，因 $c<a$ 必严格小于左端，矛盾。这也证明了 $D$ 不恒零时的四次幂版本。

若 $D$ 恒零，则 (7) 的 $m=2$ 情形给出[八点通量 (5)](orbit.md#四个体积窗给出的磁矩不等式)。该论证余下部分只用分离磁矩、双副本下界和 (8) 的零值。因此同样矛盾，证明 (2)。

幂损失并不保证在 $\kappa\to\infty$ 时 $R^4N_R$ 本身有统一正下界。若连固定倍率的磁轴值比较也失去，本页的常数及正距离比例不能直接沿该列使用。
