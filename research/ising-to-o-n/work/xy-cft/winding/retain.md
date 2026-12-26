# 保留真实角曲率的分区和横向磁化率上界

**有限图定理，研究推导待复核。** 沿用[有号增压](divide.md)的有限铁磁 XY 图、平方振幅 $q$ 和耦合 $J$。非负的两端权为 $u,v$，$h=u+v$。在纵场 $X_h$ 中取
$$
   K(a,b)=E_hY_aY_b,\qquad m_i=E_h X_i=K(i,h),\qquad
   T=K(u,v),\qquad G(a,b)=E_0Y_aY_b .
$$
读数都含振幅 $\sqrt{q_i}$，$T$ 是端点相对转角的负对数配分在零的二阶导数。无特别说明时取满振幅与原边强。$D$ 作上标指诱导子图，所有端权均限制到图内。与[分隔面上的增压保留](divide.md#给定一张分隔面的每点上界)相比，以下直接保留角曲率，轴向两端的混合增压可任意小。

## 两个结论

对任意非负 $b$ 有同一对互补诱导子图，使
$$
 \boxed{\begin{aligned}
  0\le 2(T-T^D)+G(b,b)-G^{D^c}(b,b)
      &\le 2 b\cdot m+(G-K)(b,b)\\
      &\le 2 b\cdot m+\tfrac12(b\cdot m)^2 .
 \end{aligned}}                                                     \tag{1}
$$
最后一步用[点积下界与横纵比较 (1)](../arm/vacuum.md#记号与抽路)。$b$ 可与 $h$ 重叠。

另有一张振幅及普通边可减弱的图，用星号标记，满足
$$
 \boxed{\quad
     0\le T-T^*\le b\cdot(m-m^*),\qquad K^* b\le m^* .
       \quad}                                                       \tag{2}
$$
第二式在所有 $q_i^*>0$ 的点都严格。特别对任意点集 $S$、$0<\eta<1$，若 $T>0$，有一张这样的图满足
$$
 \boxed{\qquad
    T^*\ge(1-\eta)T,\qquad
    \|K^*|_{S\times S}\|_{\rm op}
                    \le\frac{\sum_{i\in S} m_i^2}{\eta T}.
       \qquad}                                                      \tag{3}
$$
这是计数测度上的二阶范数。右端只读原图。取 $b=\lambda m\mathbf1_S$，$\lambda=\eta T/\sum_S m_i^2$。用 $m^*\le m$ 和 (2) 得 $\lambda K^*(m^*\mathbf1_S)\le m^*$，在 $S$ 的有效点上 $m^*>0$，故 Schur 检验即得。无效点的行全零。若分母为零，在 (2) 取 $b=0$，则 $S$ 内无有效点。

## 消去带场的背景

对 $\psi\ge0$ 定义正测度 $\Pi_{\psi\psi,h}$。在当前图插入 $X_\psi^2+Y_\psi^2$，按[实色路](../arm/vacuum.md#记号与抽路)展开。两标签若互配就抽去这一条路，若不互配则都是纵色，各接一枚场腿，抽去这两条路。读出扣去绝对时间以后的平方振幅 $q'\le q$。测度总质量为 $E_h|z_\psi|^2$。同点标签时就是[有场根闭迹](../arm/damping.md#有场的随机削弱)，两点标签时配对和扣时规则不变。

定义作用在图函数 $A(q,J)$ 上的算子
$$
   \mathcal L_\psi A
      =\int (A(q',J)-A(q,J))\,d\Pi_{\psi\psi,h}
             -2\sum_{i<j}\psi_i\psi_j\partial_{J_{ij}} A .
$$
对任意有号实表 $f,g$，有
$$
    \boxed{\quad
         \mathcal L_\psi K(f,g)=-2 W(\psi f\mid\psi g),\qquad
          W(\psi f\mid\psi f)\le K(\psi,f)^2 .
       \quad}                                                      \tag{4}
$$
这里 $W(ab\mid cd)$ 指四枚横色腿中 $a$ 配 $b$、$c$ 配 $d$ 的真实权，任意有号表按多重线性延拓。第二式是[指定配偶矩阵 (1)](../arm/pairing.md#一次有号的横场检验)。

为证第一式，在 $E_h(|z_\psi|^2Y_fY_g)$ 中指定 $f,g$ 互配。两根标签不能使用这两枚横腿，先抽根标签涉及的路，余图仍是同一 $h$ 的指数列，得到 $\int K_{q',J}(f,g)\,d\Pi_{\psi\psi,h}$。未计入的恰是两枚根标签都是横色、各接 $f,g$ 中的一枚，给 $2 W(\psi f\mid\psi g)$。另一方面
$$
    2\sum_{i<j}\psi_i\psi_j\partial_{J_{ij}}K(f,g)
          =\operatorname{Cov}_h(|z_\psi|^2,Y_fY_g)
$$
因对角的 $|z_i|^2=q_i$ 为常数。相减即得 (4)。所有抽取均从正标签开始，最后延拓。

## 极值处没有变号边

取 $f=h-b$ 及 $\alpha=0,1$，考虑
$$
 A_\alpha=K(f,f)-K(u,u)-K(v,v)-\alpha K(b,b)
          =2T-2 b\cdot m+(1-\alpha)K(b,b).
$$
在 $0\le q\le1,\ 0\le J\le J^0$ 中先使 $A_\alpha$ 最大，再使 $\sum q_i$ 最小。只看正振幅点间的正边。若有一点 $K(i,f)=0$ 或一条边两端的 $K(i,f)$ 异号，就可在该点或边上取一张概率表 $\psi$ 使 $K(\psi,f)=0$。由 (4) 和非负标签的 $W\ge0$，
$$
                     \mathcal L_\psi A_\alpha\ge0 .
$$
但 $\Pi_{\psi\psi,h}$ 质量严格正，每次抽路几乎必使至少一枚平方振幅严格减小，包含零步路。故积分严格负。微分只可能涉及一条有效边，极大性使负偏导非正，矛盾。

按有效连通分量分别计算。在正分量中，$0<K f\le K h$，故 $K(f,f)\le K(h,h)$，贡献至多为该分量的 $2T$。在负分量中对 $-f$ 同理，$K(f,f)\le K(b,b)$，贡献至多为 $(1-\alpha)G(b,b)$。两处都仅对逐点非负的权使用核比较。

$\alpha=0$ 时令 $D$ 是正分量的并。恢复其全部内部边和半径，由[标签角的 Rayleigh 单调性 (2)、(3)](../../lee/phase/rayleigh.md#标签相位与重定向)，$T$ 只增。在余下点集上用零场 Ginibre 恢复 $G$。于是原图的 $A_0\le 2T^D+G^{D^c}(b,b)$，即 (1)。更精确地，若允许两端 $u,v$ 同时乘一张逐点 $[0,1]$ 表，另让 $b$ 独立乘一张这样的表，则
$$
             \max A_0=\max_D\{2T^D+G^{D^c}(b,b)\}.
$$
上界逐次固定衰减表再用前述证明，末步也可恢复外腿。反向只须断开两区，各自关闭不需要的场。

$\alpha=1$ 时负分量贡献非正，可将其中所有振幅取零，不违背极大性，故由第二步选择，负分量为空。此即 (2) 的第二式。第一式由 $A_1$ 最大和角曲率单调给出。

## 贴片和厚层

若 $S$ 中 $m_i\le M$、$\inf_{i,j\in S}G(i,j)\ge g>0$，则当 $T>0$，存在随机诱导子图 $D$，满足
$$
     T^D\ge(1-\eta)T\quad\text{逐份成立},\qquad
     \max_{i\in S}\Pr(i\in D)
       \le C\frac{M^2}{g}\left(1+\frac1{\eta T}\right).             \tag{5}
$$
对 $S$ 上任一概率 $\pi$ 在 (1) 取 $b=t\pi$，其中 $tM=c\min(\eta T,\sqrt{\eta T})$，$c>0$ 为足够小的绝对常数。取 $M>0$ 即可，零上界可由极限得到。左侧零场损失至少为 $t^2 g\pi(D)$。取所有合格图指示函数的凸包，用有限极小极大即得。可以补回 $S$ 外的点而保持两式。

(3) 可一次检验整段厚层。三维最近邻 $\beta_\chi$ 的标准固定端柱中，记 $S$ 为距两端均至少 $cR$ 的中段。另假设[非零磁场全格距极限](../normalization.md)。令 $T_R$ 沿二进长度取无界严格纪录，$a_R^2=\langle z_0\bar z_{R e_1}\rangle_\infty$。由[稀疏窗一臂界](../arm/coarse.md#结论)，可取固定 $\theta<1/2$ 使 $\max_{i\in S}m_i\lesssim a_R T_R^\theta$，因为可在 $i$ 周围取边长为充分小固定二进比例的全钉盒。故存在减弱图满足
$$
       T_R^*\ge (1-\eta)T_R,\qquad
       \|K^*|_{S\times S}\|_{\rm op}
                    \lesssim_\eta R^3 a_R^2 T_R^{-(1-2\theta)} .     \tag{6}
$$
这里横向磁化率比全格零场体窗尺度小一个趋零因子。尚缺从这种横向磁化率上界推出贯穿损失的估计。特别，不能直接用原图完整小窗的下界来估计减弱图。
