# 逐点虚角磁报告的有号高斯回归

**研究推导，待复核。** 三维最近邻零场单位球面，固定有限整数 $N\ge3$。在[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 先取该温度的周期热力学极限。设 W，即自身方差归一的磁场标度极限都满足四点 Wick 式。沿 $3/2<\rho<2$ 宽二荷纪录取[混色分离磁链](../duplicate/mixed.md#混色的分离极限)的共同子列。下面将[实磁报告的回归](../blocktilt/projector.md#结论)推广到具有虚纵向分量的报告。每个格点可单独选任意大的有界实参数，只要求参考报告的协方差有统一正底。

## 结论

写 $n=R^3,\ X_i=\sqrt{2/g_R}\,s_i$。固定纵轴 $e$。在固定有界盒内的格点集 $D_R$ 上，取非负 $v_i$、实数 $q_i$ 及垂直 $e$ 的单位轴 $j_i$，$v_i,|q_i|$ 一致有界。令
$$
     W_i=\cosh(q_i) X_i^{j_i}+\mathrm i\sinh(q_i) X_i^e,
                           \qquad V_i=\sqrt{v_i/n}\, W_i .
$$
以下用 $\pi$ 表原零场态。对任意实记录 $y$ 和 $0\le t\le1$，定义
$$
      w_{t,y}=\exp\{\sqrt{t}\,y^\top V-tV^\top V/2\},\qquad
      Z_t(y)=\pi w_{t,y},\qquad
      \pi_{t,y} F=\pi[Fw_{t,y}]/Z_t(y).
$$
指数用双线性积。$Z_t$ 实，可能有号，零分母处先任定。假设在所有充分大的 $R$ 上有
$$
      \Gamma_1\succeq c I\quad(c>0),\qquad
      \Gamma_t=I+t\,\pi(VV^\top) .
$$
则 $\Gamma_t$ 是实正定阵，一致下界 $\min(1,c)$。特别 $j_i$ 同轴时，
$\pi(V_iV_l)=\sqrt{v_i v_l}\cosh(q_i-q_l)G_R(i,l)/n$，其中
$G_R(i,l)=\pi(X_i^e X_l^e)$ 在此页已经用磁单位。

取固定有限批**互异宏观点**，一张坐标面以固定宏观正间隙将全部这些点与 $D_R$ 分开。每处可读一枚普通磁腿或一枚
$D_T=s^\top T s/b_R$，$T$ 为实对称无迹色阵，可作复线性组合。以 $F$ 表任意固定子表的积。记 $\gamma_t=\mathcal N(0,\Gamma_t)$，$\gamma$ 为同维标准高斯。对任意固定 $t\in[0,1]$，在 **$y\sim\gamma_t$** 下，
$$
 \boxed{\qquad
       \frac{Z_t(y)}{(d\gamma_t/d\gamma)(y)}\longrightarrow1,\qquad
       \pi_{t,y} F-Q_{F,t}(y)\longrightarrow0
                         \quad\text{依概率} .
       \qquad}                                                      \tag{1}
$$
允许同时用有限多表。这里抽样只用匹配的实高斯律。

参考式 $Q_{F,t}$ 的计算如下。

1. 将盒内和外点的全部磁腿换成同协方差中心高斯磁腿。用 $V$ 的上述线性式及 $\Gamma_t$ 作回归。若所用磁列记为 $M$，均值为
   $\sqrt t\,\operatorname{Cov}(M,V)\Gamma_t^{-1}y$，协方差为
   $$
       \operatorname{Cov}(M,M)
           -t\operatorname{Cov}(M,V)\Gamma_t^{-1}
                                     \operatorname{Cov}(V,M).
   $$
   全程用转置，不用复共轭。
2. 将外点 $D_T$ 换成 $\alpha X^\top T X/2+E_T$，其中 $E$ 的分离连通式为真实二荷连通式极限减去磁平方部分，与磁腿形式独立。只须按分拆计算。特别
   $P_\pm=(X^e\pm\mathrm i X^j)/\sqrt2$，$B_\pm=(s^e\pm\mathrm i s^j)^2/b_R$ 时，$B_\pm$ 换成 $\alpha P_\pm^2+E_\pm$。余项均值零，异号两枚的余项二点是 $K-2\alpha^2G^2$。
3. 对给定 $y$ 按这些均值、二点和分离余项取矩。所得为 $Q_{F,t}(y)$。回归后的双线性协方差不必能用真实磁场实现。

因此可选一列 $Z_t(y)\ne0$ 的共同实记录，使所有指定词的回归误差趋零。可以同时要求固定有限处的参考磁均值保持有界。各均值在 $\gamma_t$ 下的二阶界只依赖报告上界、下界 $c$ 及点与盒的间隙。确实外点到 $V$ 的协方差行有一致二阶范数，故先去掉总概率小于 $1/2$ 的大值事件，再用 (1) 即可。对 $P_\pm$，参考均值为纯虚数。

## 留下每阶的匹配 Wick 误差

在盒内取列
$$
        U_i=n^{-1/2}(-\mathrm i X_i^e,X_i^\perp),\qquad
        A=\pi(UU^\top),\qquad V=B U .
$$
$B$ 是一致有界的实矩阵，每个非零行在该点读
$\sqrt{v_i}\,(-\sinh(q_i),\cosh(q_i) j_i^\top)$。$A$ 的纵轴块是 $-G_R/n$，横轴块各为 $G_R/n$。它的算子范数有界，且 $\|A\|_{\mathfrak S_4}$ 一致有界。后者由[普通增长](../twoplane/regular.md#结论)和[幂核的分壳估计](weight.md#换测度)可见，事实上每块的三阶 Schatten 范数已有界。写
$$
   m_t(y)=\sqrt t\, A B^\top\Gamma_t^{-1}y,\qquad
   C_t=A-t A B^\top\Gamma_t^{-1}B A.
$$
于是
$$
   \sup_{0\le t\le1}\left(
        \|C_t\|_{\rm op}+\|C_t-A\|_{\rm HS}
                    \right)\le C_* .                              \tag{2}
$$
确实后一项至多 $\|A\|_{\mathfrak S_4}^2\|B^\top\Gamma_t^{-1}B\|_{\rm op}$。这里并未使用 $\|A\|_{\rm HS}$ 有界。

对所有外词及每个固定 $k$，置
$$
   T_{F,k}(t,y)=
       \pi_{t,y}\!\left[F\,{:}(U-m_t(y))^{\otimes k}{:}_{C_t}\right],
$$
$T^\sharp_{F,k}(t,y)$ 是同一式的参考计算。要一同证明 (1) 首式以及
$$
       \left\|T_{F,k}(t,y)-T^\sharp_{F,k}(t,y)\right\|_{\rm HS}
                           \longrightarrow0
                           \quad\text{于 }\gamma_t\text{ 概率}.     \tag{3}
$$
其中 $F=1$ 的参考张量只有零阶的一。取 $k=0$ 即为 (1) 次式。

对固定外词，参考张量在超过外词的总磁腿数以后为零，每枚二荷按两腿计。其余有限项的范数在 $\gamma_t$ 下紧，甚至有全部固定阶的一致矩界。确实 Wick 排序后，所有 $k$ 枚盒内腿都须接外点。每根这样的边按盒内指标求二阶范数有界，原行由正间隙给出，回归修正由 (2) 所用的算子界给出。外点间边因分离而有界，同点自配的原协方差因无迹消失，回归修正仍有界。其它因子是有限个外点的高斯均值和分离余项的固定矩。

在 $t=0$，(3) 是[带外点的 Wick 系数 (2)](../blocktilt/projector.md#带外点的-wick-系数)，只把纵向的每根盒内腿乘 $-\mathrm i$。那里第一种几何的证明在当前分隔面上逐表适用，报告集可由盒裁出。分离词的极限用原态的混色磁链。$F=1$ 也可直接用[累积量平方和](../fock/cumulant.md#结论)。

## 给每个外词添常数

以下可固定外点，在每个位置选择一种类型，再对其全部子词同时证明 (3)。在每个外点只需两类读数，取 $j\perp e$ 为单位实轴，
$$
       F_i=-\mathrm i X_i^e+X_i^j
             \quad\text{或}\quad
       F_i=(s_i^e+\mathrm i s_i^j)^2/b_R .
$$
改变 $j$ 的正负，第一类张成所有普通腿，第二类张成所有无迹二次型。确实取和及差先给 $ee^\top-jj^\top$ 和 $ej^\top+je^\top$，再在横向平面极化。

固定 $t$ 和 $y$，只在 $Z_t(y)\ne0$ 时讨论。盒内各点坐标换成 $-\mathrm i X^e$ 及 $-\mathrm i X^e+X^j$，$j$ 取横向正交基，仍带 $n^{-1/2}$。这是一个固定可逆的实线性变换。按[逐点 Lorentz 变换的实锥](../blocktilt/boost.md#实锥)，$\pi_{t,y}$ 计算这些坐标的任意多仿射式满足[稳定矩条件](weight.md#结论)。即使另乘
$\prod_i(1+\tau_i F_i)$，只要 $\tau_i\ge0$ 且归一分母非零，新泛函仍满足同一条件。对第一类直接用一次截取，对第二类用
$$
     1+\tau (s^e+\mathrm i s^j)^2/b_R
          =\left(1+\mathrm i\sqrt{\tau/b_R}\,(s^e+\mathrm i s^j)\right)
           \left(1-\mathrm i\sqrt{\tau/b_R}\,(s^e+\mathrm i s^j)\right).
$$
这是两枚独立标签的实系数一次因子，没有付 $g_R/b_R$。所有这些变换后坐标和外词的矩都是实数，按纵轴反号和复共轭同时施行即可看出。

取 $M>1$。在以下事件上工作，所有张量均在 $t,y$ 处，

* $Z_t(y)\ne0$ 且 $\|T_{1,1}\|_{\rm HS}+\|T_{1,2}\|_{\rm HS}\le1/8$。
* 每个子词的实际零、一、二阶张量范数至多 $M$，每个子词的所有参考张量范数至多 $M$。

若已在 $t$ 处证明 (1) 首式和 (3)，则该事件的补集在 $\gamma_t$ 下的概率先取格距上极限再送 $M\to\infty$ 时趋零。记该事件为 $\mathcal A_M$。在其上由[有限枚插入 (5)](signal.md#允许有限枚插入)及 (2) 有
$$
   \|T_{F,k}(t,y)-T^\sharp_{F,k}(t,y)\|_{\rm HS}^2
                                \le M'\, k! C_1^k .                \tag{4}
$$
关键在于 $C_1$ 与 $t,y,M,R$ 无关，因为二点的固定 Hilbert–Schmidt 误差球可在全程共用。$M'$ 可依赖 $M$ 和表。$m_t(y)$ 自身的范数没有加入 $\mathcal A_M$。

## 一次再报告

选 $s_0>0$ 充分小，使对全部 $t,t+s\in[0,1]$、$0<s\le s_0$ 有
$$
  \Gamma'=I+s B C_t B^\top\succeq\tfrac34 I,\qquad
      C_1\|D\|_{\rm op}^2\le\tfrac12,\qquad
                      D=\sqrt{s}\,(\Gamma')^{-1/2}B .
$$
由 (2) 可按全程统一选择。先按 $\gamma_t$ 取 $y$，再取独立标准高斯 $z$，令
$$
     y'=\sqrt{s}\,B m_t(y)+(\Gamma')^{1/2}z,\qquad
     \widetilde y=\frac{\sqrt t\,y+\sqrt{s}\,y'}{\sqrt{t+s}} .
$$
则 $\widetilde y\sim\gamma_{t+s}$。确实 $(y,y')$ 的高斯协方差是
$$
       I+\begin{pmatrix}t&\sqrt{ts}\\\sqrt{ts}&s\end{pmatrix}
                                          \otimes B A B^\top .
$$
在两个报告之间作正交变换，除 $\widetilde y$ 外只余一份独立标准高斯。因此联合密度相对两份标准高斯的比正好是
$(d\gamma_{t+s}/d\gamma)(\widetilde y)$。逐格还有
$$
       w_{t,y} w_{s,y'}=w_{t+s,\widetilde y}.
$$
两次参考回归等于一次。具体地，若 $S=C_t D^\top$，代入上式的分块协方差作 Schur 消元即有
$$
       m_{t+s}(\widetilde y)=m_t(y)+S z,\qquad
                       C_{t+s}=C_t-SS^\top .
$$
同时保留有限枚外点也有完全相同的更新，只须在报告矩阵的外点处加零列。它只用报告协方差的可逆性。

在 $\mathcal A_M$ 上，给定 $y$，以 $\pi_{t,y},m_t(y),C_t$ 为输入，用[一步 Hermite 恒等式 (1)](signal.md#恒等式)。记其 $L_{F,k}(z)$ 为本次未除掉新有号配分的 Wick 张量，已除新高斯密度。由[参考多项式](signal.md#参考多项式及一步取限)，相应 $L^\sharp_{F,k}(z)$ 正是 $T^\sharp_{F,k}(t+s,\widetilde y)$。对每个固定 $k$，
$$
      \mathbb E_{y,z}\left[
              \mathbf1_{\mathcal A_M}
                \|L_{F,k}(z)-L^\sharp_{F,k}(z)\|_{\rm HS}^2
                       \right]\longrightarrow0 .                  \tag{5}
$$
事实上按该恒等式后的 Parseval 公式，先固定任一 Hermite 次数 $l$。第 $k+l$ 阶输入误差按 (3) 依概率趋零，乘事件示性函数后按 (4) 有界，故均方趋零。余项统一由
$$
           M' C_k \sum_{l>L}\frac{(k+l)!}{l!}\, 2^{-l}
$$
控制，送 $L\to\infty$ 即得 (5)。随后才放开 $M$。特别不必把罕见的极小分母纳入二阶估计。

取 $F=1,k=0$ 得 $L_{1,0}\to1$ 依概率。新有号配分相对新高斯密度的比，乘上旧的比，恰为
$$
       \frac{Z_t(y)}{(d\gamma_t/d\gamma)(y)}\,L_{1,0}(z)
         =\frac{Z_{t+s}(\widetilde y)}
                 {(d\gamma_{t+s}/d\gamma)(\widetilde y)}
$$
于旧分母非零时成立。这证明 $t+s$ 的 (1) 首式。其余各表因参考张量紧，(5) 和 $L_{1,0}\to1$ 允许在依概率意义下相除，所得正是 (3) 在 $t+s$ 处的结论。

从零到任意给定 $t$ 只需有限步，每步都先在格距极限证明这些收敛。由此证得 (1)。本页不要求有号密度在全段保持二阶矩有界，也没有把有号泛函当作条件概率。
