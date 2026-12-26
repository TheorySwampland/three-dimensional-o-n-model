# 一维块和额外一轴的实换场

**研究推导，待复核。** 采用[两块对数平衡](cross.md#任意两端和任意支撑)的 W、可积二荷纪录、偶周期磁化率端点及极限次序。这里 $d=1$，$N\ge3$，$t,s\to\infty$。端窗 $h,k$ 任意非负光滑紧支，$g\in\mathcal D$，$F=f+g$。$\mathbb P$ 表原场抽第一块平方半径 $a$ 的律，$\nu^a_{hk}$ 为给定此表后在第一块读 $h,k$ 不接场的普通桥，故 $\mathbb M_{hk}(da,d\gamma)=\mathbb P(da)\nu^a_{hk}(d\gamma)$。置
$$
          B_M(a)=\int |R_A(g)-\min(M,e^{-W})|d\nu^a_{hk},
                 \qquad W=L_\gamma(g/p)/\alpha.
$$
则
$$
 \boxed{\begin{aligned}
    &\lim_{M\to\infty}\limsup_{t,s\to\infty}\limsup_R
                \Pr_{\mathbb P}\{B_M(a)>\delta\}=0\quad(\delta>0),\\
    &\lim_{M\to\infty}\limsup_{t,s\to\infty}\limsup_R
                \mathbb E_{\mathbb P} B_M(a)=0\quad(F\ge0).
 \end{aligned}}                                                       \tag{1}
$$
$F\ge0$ 时在其零集内也可读两端。若 $F$ 变号，未由首式给出第二式。本页从[一维块的额外轴](../rotation/axis.md)改出，原处用的补块无场和两轴张量指数条件都可去掉。

## 保留一份横向磁矩

用同一非负光滑紧支窗 $u$ 放大两个端窗。以 $\mathbb M_j$ 表给出原 $a$ 后连读 $j$ 条 $u,u$ 桥的联合积分，记总扣量为 $T$，总时钟读数为 $W_*=\sum_i L_i(v)/\alpha,\ v=g/p$。令 $R_*$ 为[单桥密度](cross.md#任意两端和任意支撑)中以 $a^+=a,\ a^-=a-T$ 所写的相同配分比。新场的 $j$ 桥条件质量记为 $P_j^{\rm new}(a)$。

在补块取垂直于 $Z$ 的一根横轴 $Y$。用 $C$ 表除了 $X,Y$ 以外的子空间，$Z\in C$，$c=2/(N-2)$。记
$$
     S=P_X+P_Y-cP_C,\qquad
     J=\alpha^{-1}D_S^\circ(v)-tX_g^\circ+c sZ_g^\circ .
$$
用 $Q_{C,m}$ 表补块 $C$ 上中心磁场的半份 Wick 平方的有限二次型逼近，以原场中心化。令 $U_m=J+c Q_{C,m}$，$H_m(a)=\mathbb E[U_m\mid a]$。不在 $H_m$ 中给出路径。末图物理自旋用真实剩余半径计算，同一原图均值定心，记
$$
                         V_m=U_{m,\rm post}+W_* .
$$
有两条恒等式。

1. 给定 $a$ 和 $j$ 条路径，取末图块角平均时，补块仍有给定 $a$ 后的原条件律，第一块按 $a-T$ 取角平均。于是
   $$
         \mathbb E[e^{-V_m}\mid a,\text{路径}]
                  \ge e^{-H_m(a)} R_* .                            \tag{2}
   $$
   事实上 $D_S$ 在第一轴的系数是一，加上 $W_*$ 就补回其起始值。其它项里仅 $X_g$ 读第一块的实际符号。补块积分用 Jensen，第一块相对初均值的指数积分则为 $R_*$ 乘原表的 $\widehat{e^{S_g}}\ge1$。
2. 对任意有界连续函数 $\Phi$，
   $$
         \int\Phi(V_m)d\mathbb M_j
          =\frac{\mathbb E_{t,s}[Y_u^{2j}\Phi(U_m)]}{(2j-1)!!}.      \tag{3}
   $$
   左边也包括末图自旋平均。把所有桥和末图先卷回原整图，右边把 $Y$ 腿按同窗配对。每枚张量在 $Y$ 上的系数为一，落在任一桥上恰给一次正时钟。所有其它磁窗均无 $Y$ 腿，留在末图。故按[一维换轴 (5)](../rotation/axis.md#把同一份误差移到额外轴)先对多项式取系数，再在固定图的有界支撑上作连续逼近即得。

## 只对取限后的读数积分

固定 $t,s$，取联合格距聚点。再令 $m\to\infty$，由条件收缩及 (3) 中的高斯磁矩可保留 $H=\lim H_m,\ V=\lim V_m$。整图里 $U_m$ 的极限为
$$
               U=Q_X(v)+Q_Y(v)+\alpha^{-1}E_S(v),
$$
$Q_X,Q_Y$ 为各一轴中心磁场的半份 Wick 平方。取 $q>1$ 使 $qg\in\mathcal D$，由[余项整性](zero.md#行列式外的因子)，
$$
              \mathbb E e^{-qU}<\infty ,\qquad
                \mathbb E e^{\epsilon|U|}<\infty
$$
对小 $\epsilon>0$ 成立。第二式也给 $H$ 在原表律下的两向小指数。对 $1<q'<q$ 有
$$
       \int e^{-q'H}R_*^{q'}\,d\mathbb M_{j,\rm lim}
                   \le\int e^{-q'V}\,d\mathbb M_{j,\rm lim}
                   \le C_{j,q'} .                                   \tag{4}
$$
常数与 $t,s$ 无关。末步直接由 (3) 和 Hölder。

说明首步为何无须格点上的张量指数尾。有限图上取 $\mathcal L$ 为保留 $a$ 和全部路径的资料，$m_X(a)$ 为第一块原磁窗 $X_g$ 的条件均值。则
$$
 \begin{aligned}
  \mathbb E[V_m+t X_{g,\rm post}\mid\mathcal L]
                   &=H_m(a)+t m_X(a),\\
  \mathbb E[e^{t X_{g,\rm post}}\mid\mathcal L]
                   &=R_*\,\widehat{e^{tX_g}}(a).
 \end{aligned}
$$
而给定 $\mathcal L$ 后，$V_m+t X_{g,\rm post}$ 和 $X_{g,\rm post}$ 条件独立。联合取限时一并保留这两份条件概率律和右侧所列读数。固定 $t,s$ 时，$a$ 和 $a-T$ 的边缘有[固定批高矩密度](cross.md#无势质量和表上的高矩)，故两份表上原条件磁窗有任意固定剂量的小尾界，直接对实指数用条件 Jensen、原图磁指数及 Hölder。又 $R_*=\widehat{e^{tX_g}}(a-T)/\widehat{e^{tX_g}}(a)$，分母至少 $e^{t m_X(a)}$。所以固定 $t,s$ 下 $R_*$、$P_j^{\rm new}$ 的各固定阶矩都可传递，后一个用
$$
       P_j^{\rm new}(a)^l\le
           P_j^{\rm old}(a)^{l-1}\int R_*^l d\nu^{a,j}_{uu}
                     \qquad(l\ge1),
$$
其中 $\nu^{a,j}_{uu}$ 表 $j$ 条原场桥的条件测度。第一行只需固定矩，可在 $m\to\infty$ 后用 (3) 及高斯逼近传递。于是极限的两份条件律仍为乘积，满足上述两条等式，原条件磁指数仍不少于 $e^{t m_X(a)}$。直接在此极限用条件 Jensen，即得 (2) 的相应式和 (4)。全过程对 $V$ 的实指数只在取限后积分。

## 由一批同窗桥支付一次振幅权

在原表律的任一固定场格距极限，由 (4) 和 Hölder 有
$$
                   \mathbb E[e^{-H}P_j^{\rm new}]\le C_j .
$$
等式中的积分转移可先对 $H$ 作有界连续截断，因为 $P_j^{\rm new}$ 的各固定阶矩已可传递。若 $F\ge0$，由[同窗质量不等式 (4)](cross.md#无势质量和表上的高矩)用于新场，
$$
          \mathbb E[e^{-H}(P_j^{\rm new})^m]\le C_{j,m}
                                      \quad(m\ge1\text{ 整数}).
$$
因此对每个固定 $l\ge1$，用足够大的 $m>l$，
$$
   \mathbb E (P_j^{\rm new})^l
      \le \big(\mathbb E[e^{-H}(P_j^{\rm new})^m]\big)^{l/m}
                  \big(\mathbb E e^{l H/(m-l)}\big)^{1-l/m}
      \le C_{j,l}.
$$
这三个上界都与 $t,s$ 无关。

回到单桥。按 (4)，在 $H\le D$ 上 $R_A(g)$ 的积分可按 $q'$ 次界截尾，常数允许依赖 $D$。$H>D$ 在原表律下有一致的小概率。对条件积分依概率的结论，这就足够。若 $F\ge0$，还可用 $P_1^{\rm new}$ 的二阶界舍去这份事件上的全部新场质量。上述截断都可先在格距极限中使用，再利用固定 $t,s$ 的磁指数界和连续截断传回相应上极限。对固定 $M$，由[路径对数 (1)](cross.md#任意两端和任意支撑)知 $\min(M,R_A(g))$ 和 $\min(M,e^{-W})$ 的一次绝对差积分趋零。最后令 $M\to\infty$，得到 (1)。

这里的余项整性用来把补块改成任意有场的补块，并只保留正算子门槛。未用单份给定振幅的 Ising 图已是高斯图这样的假设。
