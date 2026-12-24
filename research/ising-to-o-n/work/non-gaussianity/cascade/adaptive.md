# 任意自适应部分删除的磁矩由整点删除及两桥同点接触夹住

**研究推导，待复核。** 在[对角行列式的自适应程序](flow.md)中，末图的普通磁二点与每次选择的删除比例无关。这里对任意固定磁偶矩给出有限图的误差上界。允许各点剂量的时机由已经读过的全部删除历史决定。代入[磁极点](../arrival/puncture.md)，两桥同点接触的总误差趋零，所以全部这些程序在终点重新抽取的磁场都有同一个高斯极限。这是对程序和重新取样共同平均的结论。

## 有限图的界

有限零场铁磁单位球面图，$N\ge2,\ \kappa=N/2$。按[回线删除](flow.md#可依历史的程序)的记号，初始半径平方 $r$，要用完的总剂量 $h\ge0$，$R(s)=\int_0^s v(l)\cdot q(l)\,dl/N$。剩余剂量记作 $h(s)$，$h(0)=h,\ h(T)=0$。以下允许该页的可预测正比例程序或分段常值的零比例极限。所有确定函数均在当前半径上取值。记
$$
    B_i=\frac{r_i}N Q_i,\qquad
        \mathcal U_h=\prod_i(I+h_i B_i).
$$
$Q_i$ 是完整删除所有触 $i$ 的圈的 Markov 核。依[单点算子](flow.md#单点算子)，$B_i$ 交换且各自平方为零。故 $\partial_{h_i}\mathcal U_h=B_i\mathcal U_h$。

固定非负实窗 $f$。给定 $k\ge1$，用 $\Pi_{k,r}$ 表 $k$ 条有编号且已指定配对的 $f,f$ 普通桥与共同真空，除以该图径向配分，实际单轴不乘 $\sqrt2$。置
$$
      G_k(r)=\|\Pi_{k,r}\|
         =\frac{\mathbb E_r(s_f^1)^{2k}}{(2k-1)!!},\qquad
      L_i(r)=\Pi_{k,r}\{i\in V(\omega_1)\cap V(\omega_2)\}
                                                       \quad(k\ge2).
$$
有
$$
 \boxed{\quad
       0\le (\mathcal U_h G_k)(r)-\mathbb E[e^{R(T)}G_k(q(T))]
           \le \binom k2\sum_i\frac{h_i r_i}N(\mathcal U_h L_i)(r).
            \quad}                                                  \tag{1}
$$
$k=1$ 时右端约定为零。若全程只作整点删除，左侧之差恰为零。对 $L_i$，还有
$$
              (\mathcal U_h L_i)(r)\le e^{h\cdot r/N}L_i(r).        \tag{2}
$$
这些量均可在原图、未运行程序前估计。

## 在任意一组点上作完整删除

用[部分删除的变换](erosion.md#变换所有读数) $\widehat Y$，其中
$$
     A=(\operatorname{diag}(m)-J)^{-1},\qquad
       A^{[S]}=(\operatorname{diag}(m)-J)_{S^c,S^c}^{-1}
$$
后者在 $S$ 上补零。写
$$
  d_S=\det A_{S,S},\qquad
  g_S=f^{\mathsf T}A^{[S]}f,\qquad
  w_{i,S}=g_S-g_{S\cup\{i\}}\quad (w_{i,S}=0\text{ 若 }i\in S).
$$
$g_S$ 是普通桥避开 $S$ 的变换乘子，$w_{i,S}$ 还须到过 $i$。依 $B_i$ 的变换，$\mathcal U_h G_k$ 及 $\mathcal U_h L_i$ 的各个 $h_S=\prod_{j\in S}h_j$ 项分别有乘子
$$
                d_S g_S^k,\qquad d_S w_{i,S}^2 g_S^{k-2}.            \tag{3}
$$
这也给出原图表达式
$$
 \begin{aligned}
        \mathcal U_h G_k
                 &=\int P_{q'}(h\mathbf1_{U^c})\,d\Pi_{k,r},\\
        \mathcal U_h L_i
                 &=\int \mathbf1_{\{i\in V(\omega_1)\cap V(\omega_2)\}}
                          P_{q'}(h\mathbf1_{U^c})\,d\Pi_{k,r},
 \end{aligned}                                                      \tag{4}
$$
其中 $U$ 是全部原桥足迹的并，$q'$ 扣去这些桥的时间。$P_{q'}$ 取[标记表](erasure.md#一份标记表)的对角多项式。确实给定 $S$ 时，(3) 的普通桥因子要求都不读 $S$，主子式给其余半径上的标记。因 $P_{q'}(h)\le e^{h\cdot q'/N}$，便得 (2)。这个不等式由[系数界](join.md#用原图的度数和圈计数)在各点缩放后直接推出。

## 一个点的部分删除差

对读数 $Y$ 记
$$
          \Delta_i(u)Y=(1-u)Y+uQ_iY-K_i(u)Y,\qquad0\le u\le1 .
$$
以下两个量同号，
$$
 \boxed{\begin{aligned}
       0&\le\Delta_i(u)\mathcal U_h G_k
                       \le u\binom k2 \mathcal U_h L_i,\\
       0&\le\Delta_i(u)\mathcal U_h L_j\qquad\text{对每个 }j .
 \end{aligned}}                                                     \tag{5}
$$
这两行都先证明对每个 $S$ 成立。若 $i\in S$，则 (3) 的 $g_S,w_{j,S}$ 不读 $m_i$，$d_S$ 只带一枚因子 $A_{ii}$，所以差为零。设 $i\notin S$，置
$$
            p=1-A_{ii}^{[S]}/A_{ii},\qquad
                  \xi=\frac{u(1-p)}{1-u p}.
$$
对 $m$ 充分大，$0\le p<1$，且 $p$ 有关于边强和 $m_l^{-1}$ 的非负级数，见[部分与整点的比较 (8)](erosion.md#和独立整点删除的比较)。更新 $K_i(u)$ 后在变换侧，
$$
       d_S\ \mapsto\ (1-u p)d_S,\qquad
       A^{[S]}\ \mapsto\
             A^{[S]}-\xi\frac{A_{\cdot i}^{[S]} A_{i\cdot}^{[S]}}
                                     {A_{ii}^{[S]}} .
$$
第一式用主子式比或秩一行列式公式，第二式用同一 $m_i$ 的增量。这给出
$$
       g_S\ \mapsto\ g_{S\cup\{i\}}
                          +\frac{1-u}{1-u p}w_{i,S}.
$$

在 $g_S^k$ 中按 $w_{i,S}$ 的幂 $l$ 展开。$l=0,1$ 的项在差中均相消。$l\ge2$ 的项的差为
$$
    d_S\binom kl g_{S\cup\{i\}}^{k-l} w_{i,S}^l
          (1-u)\left[1-\left(\frac{1-u}{1-u p}\right)^{l-1}\right].
                                                                    \tag{6}
$$
所有比较须在逆变换后有效。为此，方括号乘 $d_S(1-u)$ 可写成
$$
       u\,d_S(1-p)\sum_{b=1}^{l-1}\frac{(1-u)^b}{(1-u p)^b}.
$$
$d_S(1-p)$ 是 $A^{[i]}$ 在 $S$ 上的主子式，故非负展开。反向按 $p$ 的幂逐项比较，对于 $1\le b\le l-1$，有
$$
       \frac{(1-u)^b}{(1-u p)^b}
                \ \preceq\ \frac1{1-p}.
$$
符号 $\preceq$ 表各次系数分别不超过，因左侧非负系数在 $p=1$ 的总和为一，这里先取 $u<1$。故 (6) 中除二项式系数和 $g,w$ 以外的因子逐项至多 $u(l-1)d_S$。最后用 $l-1\le\binom l2$，再合并二项式，得到 (5) 第一行。$u=1$ 时差为零。

为证第二行，先在 $A^{[S]}$ 内考虑 $\xi$ 比例的更新。$g_S$ 在两端线性插值。将 $w_{j,S}$ 更新后的值记作 $w'$，先与下式比较，
$$
        w^\circ=(1-\xi) w_{j,S}+\xi w_{j,S\cup\{i\}} .              \tag{7}
$$
这是因 $w_{j,S}=g_S-g_{S\cup\{j\}}$，第二项的更新值在弦以上，见[部分与整点的比较 (8)](erosion.md#和独立整点删除的比较)。这里还须核对 $\xi$ 依赖 $m$ 后的系数符号。设 $j\notin S\cup\{i\}$，置 $p'=1-A_{ii}^{[S\cup\{j\}]}/A_{ii}^{[S]}$。从 (7) 右边扣去实际更新量，得到
$$
       \xi(1-\xi)\frac{p'}{1-\xi p'}\,
                            w_{i,S\cup\{j\}} .
$$
置 $p''=1-A_{ii}^{[S\cup\{j\}]}/A_{ii}$。因 $1-\xi p'=(1-u p'')/(1-u p)$，把更新后的主子式一并乘上，有
$$
         (1-u p)d_S(w^\circ-w')
             =u(1-u)d_S(1-p)\frac{p'}{1-u p''}\,w_{i,S\cup\{j\}} .
$$
右边有非负展开，因为 $p',p''$ 都是相应删点图上的同类乘子，$d_S(1-p)$ 也是删点图上的主子式。这里始终把主子式并入差项。$j=i$ 时 $w^\circ=w'$，$j\in S$ 则两边为零。

$w'$ 有非负级数，因为变换中的裸路展开只把 $m_i^{-1}$ 换成
$(1-u)/(m_i-u b_i)$。又
$$
      w^\circ=w_{j,S\cup\{i\}}
              +\frac{1-u}{1-u p}(w_{j,S}-w_{j,S\cup\{i\}})
$$
有非负级数，括号内是同时经过 $i,j$ 的裸桥。故把上面的带主子式的差再乘 $w'+w^\circ$ 及更新后的 $g_S^{k-2}$，仍有非负级数。这就允许在 (3) 的第二个更新里把 $w'$ 换成 $w^\circ$ 作上界。现在所有 $k$ 个因子都按同样的比例线性插值，每个都是末值加 $(1-u)/(1-u p)$ 乘一个有非负级数的下降量。照 (6) 以选到下降量的个数给出非负差即得 (5) 第二行。各处比较均可在乘回真空配分后逐项取逆变换，理由同[两点 Schur 补](site.md#两点-schur-补和本点边数)。

## 允许按历史调速

对终点读数 $Y$，沿[自适应程序](flow.md#可依历史的程序)考察
$$
                 Z_Y(s)=e^{R(s)}(\mathcal U_{h(s)}Y)(q(s)).
$$
用 $\partial_{h_i}\mathcal U_h=B_i\mathcal U_h$，在时间 $s$ 的条件漂移为
$$
       -e^{R(s)}\sum_i\frac{v_i(s)q_i(s-)}{N u_i(s)}
                    [\Delta_i(u_i(s))\mathcal U_{h(s)}Y](q(s-)).
                                                                    \tag{8}
$$
有限图上所有量有界。零比例的版本取[连续减小](flow.md#连续减小本点半径的版本)中的导数即可，(3) 的系数函数对半径光滑。具体可将裸路限制及指定配对展开成非负级数，正半径盒上的各阶导数逐项可作，因每点的访问数多项式由稍放大的边强支付。零半径处只用连续性，且非负速率的点在降到零以后不再更新。若使用有半整数幂的磁端窗，可在连续时段内先留在正半径紧盒，再放开截断。沿无跳段 $q_i\partial_{q_i}$ 只带相应的幂次因子，在闭盒上有界，回线率也有界。

由 (5)，$Z_{G_k},Z_{L_i}$ 都是非负上鞅。对 $G_k$，(8) 中负漂移的绝对值至多
$$
                          \binom k2 \sum_i \frac{r_i}N
                                            v_i(s) Z_{L_i}(s-).
$$
对每个 $i$ 分别按累计剂量 $\int_0^s v_i(l)\,dl$ 换元，在每个 $0<c<h_i$ 的首达时刻取 $Z_{L_i}$ 的均值，至多为 $Z_{L_i}(0)$。左右值之差无碍，因为累计剂量连续，跳点对应的剂量是零测集。于是
$$
               \mathbb E\int_0^T v_i(s) Z_{L_i}(s-)\,ds
                          \le h_i(\mathcal U_h L_i)(r).
$$
代回即得 (1)。这种按各点剂量取停时的做法不需以最大速率乘总时长。

## 同点接触的有限图上界

现在取 $r=\mathbf1$，记 $M=s_f$，$z=s^1+\mathrm i s^2$。有
$$
       L_i(\mathbf1)\le C_{N,k}
            \langle z_i^2\bar z_f^2\rangle^2
                          \langle z_f\bar z_f\rangle^{k-2} .         \tag{9}
$$
在 (3) 取 $S=\varnothing$，简记 $g=g_\varnothing,\ w=w_{i,\varnothing}$，$w=A_{ii}b^2$，其中 $b=(Af)_i/A_{ii}$ 不读 $m_i$。则 $g=w+g_{\{i\}}$。对 $w^2g^{k-2}$ 乘回配分，用 $4\partial_{m_i}^2$，再除配分，相当于在各个 $A_{ii}^l$ 项上多乘 $4(\kappa+l)(\kappa+l+1)A_{ii}^2$，$2\le l\le k$。因单位半径 $r_i^2=1$，可由 $4(\kappa+k)(\kappa+k+1)(Af)_i^4 g^{k-2}$ 的逆变换上控。按高斯列配对，后面的乘子 $(Af)_i^4g^{k-2}$ 正是
$$
                   \frac{\langle z_i^4 z_f^{k-2}\bar z_f^{k+2}\rangle}
                                  {2^{k+2}(k+2)!}
$$
的变换。用[根式交换 (1)](../reconnect/exchange.md#结论)逐次从 $z_f$ 与空表比较，负端只在 $f$，所以每次只付常数乘 $\langle z_f\bar z_f\rangle$。最后[四荷同点界](../symmetric/shared.md#一处四荷给出确切接触质量)给 $\langle z_i^4\bar z_f^4\rangle\le6\langle z_i^2\bar z_f^2\rangle^2$，即得 (9)。

## 磁极点上的结论

取[磁极点](../arrival/puncture.md#两份多项式)的三维最近邻、$\beta_*$、W、可积二荷牛顿纪录和固定有限 $N\ge3$。使用增边图 $J'$ 及其 $F,H,\delta$，在 (1) 中取 $f=F,\ h=tH,\ t>0,\ r=\mathbf1$。先送偶周期热力学与格距，再送 $\delta\downarrow0$。记
$$
       a=1+1/\kappa,\quad P_t=P(\operatorname{diag}(tH);\mathbf1),
       \quad T_0=\sum_i H_i/N,\qquad
               d\mathbb P_*=\frac{e^{R(T)}}{P_t}\,d\mathbb P .
$$
由[行列式的程序等式 (3)](flow.md#可依历史的程序)，$\mathbb P_*$ 为概率。终点在 $q(T)$ 上按原来的零场 Gibbs 律另抽自旋。则对前述一切程序一致地，
$$
   \boxed{\qquad \mathbb E_* G_k(q(T))\longrightarrow(1+a t)^{-k},
                \qquad
         s_F\ \Longrightarrow\ \mathcal N(0,(1+a t)^{-1}I_N).
           \qquad}                                                  \tag{10}
$$
这里也有全部固定阶矩收敛。

先处理误差。$\sup_{i:H_i>0}\langle z_i^2\bar z_F^2\rangle_{J'}\to0$，用[一处平移平均](mark.md#两枚圈与同点四荷)的同一证明，只将那里的二荷窗换成 $\bar z_F^2$。具体地，固定 $\delta$ 时它与增边权的乘积有某个高于一次的一致矩，平移固定格数的一次平均差趋零，由普通磁窗的有界各阶矩和光滑性即得。另一因子 $z_i^2$ 的固定大盒平均有任意小的二阶均方。再由[磁极点的二次型](../arrival/polemode.md#逼近磁极点)，
$$
                 \sum_i H_i\langle z_i^2\bar z_F^2\rangle_{J'}
                       \quad\text{及}\quad
                  \langle z_F\bar z_F\rangle_{J'}
$$
均有界。故 (9) 给 $\sum_i H_i L_i(\mathbf1)\to0$。由 (1)、(2) 和 $e^{-tT_0}P_t\to p(t)>0$，只剩求 $(\mathcal U_{tH}G_k)(\mathbf1)/P_t$ 的极限。

## 全删程序的极限

在 (4) 的普通桥后保留余真空圈 $\mathcal L'$。记 $x_b=H\cdot T^{\omega_b}/2$，$x_\gamma=H\cdot T^\gamma/2$。所需的基础联合极限为
$$
       \left((x_b)_{1\le b\le k},\
                 \sum_{\gamma\in\mathcal L'}x_\gamma^2\delta_{x_\gamma}\right)
          \ \Longrightarrow\
                \left((E_b)_{1\le b\le k},\
                         \sum_j X_j^2\delta_{X_j}\right).           \tag{11}
$$
这里 $E_b$ 为独立率一指数变量，$(X_j)$ 为独立于它们、强度 $\kappa e^{-x}dx/x$ 的 Poisson 表。未归一的 $\Pi_{k,\mathbf1}$ 总质量趋一。这是[新增边切开 (5)](../arrival/law.md#切开新增边)中保留 $k$ 条开桥、并按[未删前的圈 (6)](../arrival/law.md#未删以前的圈)读余真空的结论。具体地，切开新增边以后每条开桥的新增边数 $n_b$ 在先取格距极限后独立服从 $\delta(1-\delta)^{n_b}$，独立于余圈的计数。由该处逐段替换，$x_b-\delta(n_b+1)$ 的一次平均代价对固定 $k$ 是 $O_k(\sqrt\delta)$。余圈中无增边的平方长度和均值为 $O(\delta^2)$，有增边者用同样的逐段替换，得 (11)。

还需在这些联合样本中同时应用[足迹的标定](site.md#通过极点和带标记的增边)及[交叠趋零 (5)](sample.md#独立根切到的圈)。这两条可直接从再加一份带标记增边的真空传来。选固定 $0<\tau'<1$，在 $J'$ 上加 $\tau' FF^{\mathsf T}$，即把极点余量换成 $\delta'=(1-\tau')\delta$。所用 $H$ 只比该图按新余量的权多一个固定倍数。限制新增的这类边恰好 $k$ 枚，每枚在一条不同的圈上。由[切开式 (5)](../arrival/law.md#切开新增边)，在这类边处切开并均匀编号后，恰得所需的 $k$ 桥和余真空联合测度，外乘常数
$$
             \frac{(\kappa\tau')^k}{k!}
           \frac{Z_{J'}}{Z_{J'+\tau' FF^{\mathsf T}}}.
$$
配分比趋于 $(1-\tau')^\kappa$，由两份[固定余量的增边极限](../arrival/polemode.md#固定增边参数)相除即可。故概率趋零的足迹误差仍趋零。切开时不改变任何一点的停留时间和足迹。由 (11)，选定足够小的常数截断即可使任一开桥在其下的概率任意小。

因此与[候选圈足迹的替换 (5)](birth.md#足迹的替换)完全相同，写 $q'$ 为扣掉开桥后的平方半径，$U$ 为全部开桥足迹的并，有
$$
 \begin{aligned}
       \sum_{i\in U} H_i q'_i/N&=\sum_b x_b+o_{\Pr}(1),\\
       \prod_{\gamma\in\mathcal L'}
             w\!\left(t\sum_{i\notin U}H_i T_i^\gamma/2\right)
                         &=\prod_{\gamma\in\mathcal L'}w(t x_\gamma)
                                                  +o_{\Pr}(1),\\
         w(y)&=e^{-y/\kappa}(\kappa+1-e^{-y})/\kappa .
 \end{aligned}
$$
第一行扣去开桥自己的时间前是 $a\sum_b x_b$，扣去的是 $\sum_b x_b/\kappa$。第二行对长圈用足迹交叠，对小圈用 $|w'(y)|\lesssim\min(1,y)$ 和一点总时间一。

将 (4) 中的 $P_{q'}$ 换成[圈乘积](mark.md#两枚圈与同点四荷)，再乘 $e^{-t T_0}$。积分内的指数因子为
$$
      \exp\!\left[-\frac t\kappa\sum_b x_b
                              -t\sum_{i\in U}H_i q'_i/N\right].
$$
于是 (11) 及以上替换给出
$$
        e^{-t T_0}(\mathcal U_{tH}G_k)(\mathbf1)
           \longrightarrow
          \mathbb E e^{-a t\sum_b E_b}\ \mathbb E\prod_j w(t X_j)
                             =(1+a t)^{-k}p(t).
$$
各项至多一，乘积的连续性同[极点常数](mark.md#极点常数)。代回得 (10) 的矩式，用共同旋转及高斯矩唯一性得分布结论。这里没有证明给定整个可预测程序的终点历史后，条件磁矩本身也集中。
