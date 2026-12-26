# 带额外镜像磁荷的局域端口

**原格推导，待复核。** 这里处理分离磁场可见但原点尚可有接触的情形。若正距角流二点消失，[两磁腿的端口集中](../bound/visit.md#先删远端口的标记再取平方)仍能传到特定六腿、八腿和更高矩。只须固定倍率的磁盒和与轴值比较。各标记在左半区独立平均，镜像点与对应标记严格对齐。

## 结论

三维最近邻零场 XY，$R\to\infty$，$0<\beta_R\le\beta_\chi$，全格自由态。用 $G_R$ 表点积二点，$g_R$ 表相应轴值，$b=g_R(\lfloor R\rfloor)$。记 $H$ 为过点的坐标镜面，$x'$ 为 $x$ 的镜像。假设
$$
         X_R\le C R^3 b,\qquad
           R^4 N_R(\lfloor d R\rfloor)\longrightarrow0
                     \quad(d>0),                                    \tag{1}
$$
其中 $X_R=\sum_{Q_R}G_R$，$N_R$ 是带负号的法向角流二点。各条从负侧进面点 $u$ 和从 $u$ 至正侧的键记 $e_-(u),e_+(u)$。记
$$
      I_H(u)=(n_{e_-(u)}+n_{e_+(u)})/2,\qquad
                  C(q)=[q;1]=\langle z^q\rangle .
$$
$n$ 为[净流出号的整数流](port.md)。对固定个 $m\ge1$，以点名代单位荷，取
$$
           q=\sum_{j=1}^m (x_j-x_j')+y+y'-z-z'.                    \tag{2}
$$
$x_1,\ldots,x_m,y,z$ 各在负侧有正间隔的固定物理紧盒中，所有盒互离且与面互离，按任意乘积概率取样，各单点质量至多 $C R^{-3}$。文中 $\operatorname{Av}$ 表此平均。任取固定 $\delta>0$，以 $\mathcal F_\delta$ 表示模不超过一的实面函数，另限在每个 $(x_j)_\perp$ 周围半径 $\delta R$ 内是常数。有
$$
  \boxed{\quad
    \operatorname{Av}\sup_{f\in\mathcal F_\delta}
     \left|[q;\sum_u f(u) I_H(u)]-
                    C(q)\sum_{j=1}^m f((x_j)_\perp)\right|
                     =o(b^{m+2}) .
       \quad}                                                       \tag{3}
$$
也可用缩放后等度连续的一族测试，先固定 $\delta$ 后令其趋零。有相同结论于全部电荷同时反号，此时主项也反号。无须已知流的任何方差上界。

若另有每个固定倍率的 $g_R(\lfloor dR\rfloor)\asymp_d b$，则上述结论也可除以真实 $C(q)$，右边改为 $o(1)$。事实上互离几何下 $C(q)\asymp b^{m+2}$。上界来自复 Wick，下界把任意两组零和角色 $u,v$ 用
$$
               C(u)^2 C(v)^2\le C(u+v)C(u-v)
$$
递推，见[换向的 Cauchy 形式](../../../ising-to-o-n/work/switch/identity.md)。选一个正负配对，逐次加入一对，分母的其它角色仍由全部互离下的复 Wick 控制。每个配对磁二点由一范数轴值下界。

## 额外磁腿的两次访问

先在关于 $H$ 对称的有限自由盒中工作。记 $\mathcal P$ 为差方向 $\alpha$ 的触面迹，$L_p(x)$ 为相应局部时间，$m_p(u)$ 为面端个数。总方向 $\eta$ 连同镜面也配对。用[同一张图上的两种配对](../bound/probe.md#一张图上保留两种配对)，置
$$
     P_{yz}=2\sum_{\eta\ {\rm 闭迹}\ p} L^\eta_p(y)L^\eta_p(z),\qquad
     D_J=\sum_{p_j\in\mathcal P,\ j\in J\ {\rm 互异}}
                           \prod_{j\in J} L_{p_j}(x_j).
$$
约定 $D_\varnothing=1$。以 $\Lambda(v)=\sum_{p\in\mathcal P}L_p(v)$ 记总权。若 $v,w$ 都在另一紧盒，与已有的各盒及镜面正距分开，允许 $v=w$，则
$$
       \boxed{\quad
       E[D_J P_{yz}\Lambda(v)\Lambda(w)]
             \le C b^{|J|+3}\big(b+G_R(v-w)\big).
              \quad}                                                \tag{4}
$$
此处 $G_R$ 是全格上界。下文需保留有限盒的二点时改用 $G^{\rm box}$。

**证明。** 对总方向用 $P_{yz}$ 改荷 $2(y-z)$。再切开 $J$ 中的标记，各条所在迹互异，翻转一端后都给两枚正 $\alpha$ 腿。这两个操作分别作用于两套方向。[异迹公式](../../../ising-to-o-n/work/sector/residue/fold-moment.md#任意阶镜面读数)给
$$
       E[D_J P_{yz}]=C^{\rm box}(q_J)=:U,\qquad
           q_J=\sum_{j\in J}(x_j-x_j')+y+y'-z-z' .
$$
在此带源展开中，所有新增的 $\alpha$ 腿均到达镜面。把从它们出发的段和其余面到面段合称活动迹。$v,w$ 处原来的标记读数就是落在活动迹上。这里需允许两枚标记都落在早已切开的迹上。

设 $d=w-v$，$d'=w'-v'$，并令 $n=|J|+2$。若 $v=w$，用 $\Lambda\le1$，对另一个标记在一条活动段上切开，选择从标记至面的一段反号，使这一标记两端同负，按带标签计数至多付固定重数。它给 $C^{\rm box}(q_J-v+v')\le C b^{n+1}$。若同时标记两条不同的活动段，同样给 $C b^{n+2}$。两个标号可均取负，因为原外腿全为正，标记的正端总是直通镜面。

若两点互异且在同一活动段上，切开后只有一条 $v,w$ 直连。照[带源的披露](../../../ising-to-o-n/work/sector/residue/third.md#一个带源的披露)，把两枚新标记分别改成同正和同负。若一端接旧的正腿，就在该点选同负。保留直连及所有标签，翻转余下所需段。其质量至多为以下两项各扣除两条直连后的和乘固定常数，
$$
                       C^{\rm box}(q_J\pm(d-d')).
$$
在原有源图先披露全部活动迹及其 $\eta$ 定向，[按配对阶乘拆分](../../../ising-to-o-n/work/sector/fold.md#有限图的折叠参数)。余下两物理层有同一荷表 $s$。把披露权作内积，记
$$
      Z=Z_K(s),\quad X=Z_K(s+d),\quad Y=Z_K(s-d),\quad
                         p=\sqrt{t_vt_w}\le1 ,
$$
$K$ 是余图。两条直连的质量为 $\langle pX,pY\rangle$。有
$$
 \begin{aligned}
    \|Z\|^2&=U,\qquad
    \|X\|^2=C^{\rm box}(q_J+d+d'),\qquad
    \|Y\|^2=C^{\rm box}(q_J-d-d'),\\
    \langle pX,Z\rangle&\ge C^{\rm box}(q_J+d)-C b^{n+1},\\
    \langle pY,Z\rangle&\ge C^{\rm box}(q_J-d)-C b^{n+1}.
 \end{aligned}                                                       \tag{5}
$$
平方只改 $\eta$ 散度。首阶非直连的损失按上一段翻正端到面的迹，余下磁读数中 $v,w$ 处一枚负腿在本侧、一枚正腿在镜侧。因此两者不能形成短边。旧 $\eta$ 源的物理位置仍互离。这些等式用的是[两标记计算](../bound/probe.md#加两枚触面标记只付一条短边)在上述正外腿下的版本。

取 $a=G^{\rm box}(v-w)$，此处表示盒内 $v,w$ 两点。对 $\|X\|^2,\|Y\|^2$ 和两个待扣项均有上界
$$
                         a^2 U+C b^{n+1}(a+b).
$$
确实先后配去可形成短边的两对，保留全部余腿的真实读数 $U$。令 $A=p(X+Y)/2$。由 (5) 及 Ginibre 得 $\langle A,Z\rangle\ge a U-C b^{n+1}$。故
$$
   \langle pX,pY\rangle
       \ge 4a\langle A,Z\rangle-2a^2 U
                            -(\|X\|^2+\|Y\|^2)/2
       \ge a^2 U-C' b^{n+1}(a+b).
$$
扣除即得 (4)。此处没有除以 $U$，故额外的磁矩即使很小也可使用。

## 只须先传一个坏端口

将 $P=b^{-2}\operatorname{Av}_{y,z}P_{yz}$，$D_J^*=b^{-|J|}\operatorname{Av}_{x_j:j\in J}D_J$，$M_i=b^{-1}\operatorname{Av}_{x_i}\Lambda(x_i)$。由 (4)、(1) 和各盒独立平均，
$$
              E[D_J^* P M_i^2]\le C
                                  \qquad (i\notin J).                \tag{6}
$$
对第一个标记限制所在迹至少一个端口离其投影超过 $\delta R$。以 $D_{J,1}^*$ 表示此限制，其中 $1\in J$，令 $V=D_{\{1\},1}^*$。[逐面端口](../bound/visit.md#先删远端口的标记再取平方)给 $EV\to0$，这里及以下先取对称盒耗尽上极限，再送 $R$。具体先用全格 Ward 和正端口密度，再以任一固定比例距离的磁轴值 $\lesssim b$ 及 (1) 的流假设压住侧壁。端口跑到无穷远的部分也按整面质量减固定近窗计算。

由[闭迹尾界](loop.md#大值只须关心一条闭迹)和 (6)，对任意 $T\ge1$ 有
$$
       E[VP]\le T EV+
           (E[M_1^2 P])^{1/2}(E[P\mathbf1_{P>T}])^{1/2}.
$$
故 $E[VP]\to0$，这里未用任何无接触假设。再逐一加入新的异迹标记，
$$
    E[D_{J\cup i,1}^* P]\le E[D_{J,1}^* M_i P]
                  \le (E[D_{J,1}^* P])^{1/2}(E[D_J^* M_i^2 P])^{1/2}.
$$
每一步仍趋零。将最初标号换遍，得到任意一条被标触面迹有坏端口的总权趋零。

最后在插入 $q$ 后，未标的面到面段仍可公平反号。每条被标迹给两枚同向端口，每枚在 $\sum f(u)I_H(u)$ 中给 $f(u)/2$，由[面入量](../bound/visit.md#共同触面迹与端口)的相同计数即得。所有好标的这两项之和为 $f((x_j)_\perp)$。余下误差对任意选定的 $f$ 都由坏端口的总权乘 $2m$ 控制。在有限盒先用此上界，送极限时端口相对整面的质量由逐点收敛、非负性和[整面恒等式](port.md#全格与无穷远)控制，证明 (3)。
