# 增加一枚根荷恰移动一个标记端点

**研究推导，待复核。** 按[仿射标记的虚角偏转](orient.md)使用有限连通铁磁球面图和 $z=Y+\mathrm i X$。各 $j\in S$ 恰一枚标记 $1+b_jY_j$，$0<b_j\le1$，记 $n=|S|$。用 $\mu$ 表示未加标记的零场期望。对 $0\le k\le n$ 定义
$$
     Z_k=\mu\Big[z_x^k\prod_{j\in S}(1+b_jY_j)\Big],\qquad
                      m_k=Z_k/Z_0.
$$
在乘积中逐处选 $1,\frac{b_j}2 z_j,\frac{b_j}2\bar z_j$，记对应的 $I_j=0,1,-1$。各项积分非负，归一得到 $I^{(k)}$ 的概率律。它满足 $\sum I_j^{(k)}=-k$。这里 $k=0$ 的标记磁化为 $m_1$，不是 $m_0$。

## 单步耦合

对每个 $k<n$ 有
$$
         \boxed{\quad I^{(k+1)}=I^{(k)}-e_{J_k}\quad}               \tag{1}
$$
的耦合。$J_k\in S$ 是随机位置，$e_j$ 是该位置的单位表。这些耦合可依次拼成同一过程。记 $D=\sum_j b_j\partial_{b_j}$，则
$$
 \boxed{\qquad
     D\log(m_{k+1}/m_k)
            =1-2\Pr\{ I^{(k)}_{J_k}=1\} .
         \qquad}                                                     \tag{2}
$$
确实 $D\log Z_k=\mathbb E\sum_j|I_j^{(k)}|$。在 (1) 中从 $0$ 到 $-1$ 增加一处占用，从 $1$ 到 $0$ 减少一处占用。这也给逐个 $j$ 的公式
$$
 b_j\partial_{b_j}\log(m_{k+1}/m_k)=
    \Pr\{J_k=j\}-2\Pr\{J_k=j,\ I_j^{(k)}=1\}.
                                                                    \tag{3}
$$
在 $k=0$ 时，用 $-j$ 表示仅撤去该标记，记 $P_{xj}^{-j},T_{xj}^{-j}$ 为纵向协方差和空轴横核，$m_j^-$ 为撤去后的 $Y_j$ 均值。则
$$
 \begin{aligned}
    \Pr\{J_0=j\}
       &=\frac{b_j T_{xj}^{-j}}{(1+b_j m_j^-)m_1},&
    \Pr\{I_j^{(0)}=1\}
       &=\frac{b_j m_j^-}{2(1+b_j m_j^-)},\\
    \Pr\{I_j^{(0)}=1\mid J_0=j\}
       &=\frac12\left(1-\frac{P_{xj}^{-j}}
                             {(1+b_j m_j^-)T_{xj}^{-j}}\right).
 \end{aligned}                                                      \tag{4}
$$
第一式是 $\mathbb E I_j^{(0)}-\mathbb E I_j^{(1)}$。第一项为零，第二项直接用标记处的 $\mathrm i b_j X_j$ 与根 $z_x$ 配对。第二式读出该处正荷，第三式把[单个标记的微分](../oneaxis/marks.md#固定标记时的微分)代入 (3)。因此三式不依赖选用哪种耦合。

## 两个独立公平边缘

下面给出比 (1) 细的二态表示。在 $N\ge3$ 时取第三根单位轴 $A$，可以逐标记另取，始终垂直于 $X,Y$。先沿用共同的 $A$。对每一枚标记作替换
$$
      B_j(u,v)=\tfrac12\left[u+v+
                  b_j((u-v)A_j+uv z_j+\bar z_j)\right].
                                                                    \tag{5}
$$
$N=2$ 时把 $A_j$ 项置零。下文用的多项式为
$$
             P_k(u,v)=\mu\Big[z_x^k
                     \prod_{j\in S} B_j(u_j,v_j)\Big].
$$
有 $P_k(\mathbf1,\mathbf1)=Z_k$。其系数给 $(u,v)$ 两槽占用的联合律，$u_j$ 的占用写成 $(1+\sigma_j)/2$，$v_j$ 的占用写成 $(1-\tau_j)/2$，故 $\sigma_j,\tau_j\in\{\pm1\}$。令 $u_j=v_j$ 看见
$$
          I_j^{(k)}=(\sigma_j-\tau_j)/2 .
$$
所给系数都非负，因为对 $X,Y$ 角以外的全部变量条件化后，$1\pm b_j A_j$ 非负，其余角积分用普通 Fourier 展开。对 $k=0$，$N\ge3$ 和共同的 $A$，**$\sigma$ 和 $\tau$ 的边缘各自都是独立公平正负号**，两张表之间允许依赖。且有
$$
    \mathbb E[\tau_j\mid\sigma]=\sum_i C_{ji}\sigma_i ,
    \qquad C_{ji}=\mathbb E[\tau_j\sigma_i]\ge0,\qquad
                   C\mathbf1=\mathbf1 .
                                                                    \tag{6}
$$
事实上插入 $\sigma_i$ 等于将 $i$ 处的原权改成 $b_i(A_i+\mathrm i X_i)$，插入 $\tau_i$ 则改成 $b_i(A_i-\mathrm i X_i)$。同点都插入时改成 $1-b_iY_i$。在 $A,X$ 平面旋转，独立公平及 (6) 中只余一次项立即由荷守恒得到。$C_{ij}$ 对称且非负，不同点用两枚相反荷的非负积分，同点用 $1-b_i Y_i\ge0$。又 $\sum\tau=\sum\sigma$ 和独立边缘给行和为一。特别地，
$$
       1-C_{jj}=2\Pr\{I_j^{(0)}\ne0\}
                   =\frac{2 b_j m_j^-}{1+b_jm_j^-}.
                                                                    \tag{7}
$$
同一计算给 $k=1$ 时的两个边缘相对于独立公平律的密度分别为
$$
              1-\sum_j w_j\sigma_j,\qquad
              1+\sum_j w_j\tau_j,\qquad
                           w_j=\Pr\{J_0=j\} .
                                                                    \tag{8}
$$
因插入 $z_x=Y_x+\mathrm i X_x$ 后至多多出一枚横向荷，所需的一次系数正是 (4)。

## 实稳定性

两个相邻阶的联合多项式
$$
                       P_k(u,v)+tP_{k+1}(u,v)
                                                                    \tag{9}
$$
多重仿射、齐次、实稳定。齐次次数是 $n-k$。在 (5) 中，用[保留辅助变量的锥符号](../../../ising-to-o-n/work/longitudinal-zero/symbol.md#每个点单独消去一个波算子)，$Q(y)=y_0^2-|y'|^2$。取 $2c/(1+c^2)=b_j$，$0<c\le1$，再记 $u=u_j,v=v_j$。令
$$
   y_0=c\frac{1-uv}{u+v},\qquad
   y_Y=-c\frac{1+uv}{u+v},\qquad
   y_A=-c\frac{u-v}{u+v}.
$$
若 $N=2$，用本节下面的直接极化。$N\ge3$ 时直接计算 $Q(y)=-c^2$，且
$$
    -Q(y+(\mathrm i X_j,-V_j))=
             \frac{2(1+c^2)}{u+v}B_j(u,v),
                    \qquad s_j=(X_j,V_j).
$$
若 $\operatorname{Im}u,\operatorname{Im}v>0$，则 $\operatorname{Im} y_0<0$，并且
$$
     Q(\operatorname{Im}y)=\frac{4c^2
                 (\operatorname{Im}u)(\operatorname{Im}v)}{|u+v|^2}>0 .
$$
所以全部辅助变量都在同一个严格负管中。这也解释了允许逐处改变 $A$ 的方向。插入 $z_x^k$ 是沿同一锥的闭方向微分 $k$ 次，另加 $1+t z_x$ 对应 $1+t\partial_w$，$w$ 是插入 $wz_x$ 的源。关于 $w$ 的对数导数在上半平面虚部非正，故 $\operatorname{Im}t>0$ 时不能等于 $-1/t$。这些步骤先在实稳定逼近上作，取 $w=0$ 的边界值和积分极限。因 (9) 在正参数处严格正，无恒零分支。于是 (9) 的实稳定性成立。

$N=2$ 可先将 (5) 两变量置为同一个上半平面变量 $u$。此时 $y_A=0$，刚才的证明适用。再把每个二次以内的单变量式 $a u^2+d u+e$ 极化为 $a u v+d(u+v)/2+e$。这保持稳定。固定其它变量于上半平面，记原式为 $p$，极化值是 $p(u)+(v-u)p'(u)/2$。若为零，则 $v=u-2p(u)/p'(u)$。由 $p'/p=\sum_j 1/(u-\alpha_j)$，各根虚部非正且个数至多二，Cauchy 给 $\operatorname{Im}(2p/p')\ge\operatorname{Im}u$，不可能。

## 由两槽到耦合

(9) 的归一化系数给强 Rayleigh 概率。用[强 Rayleigh 的负关联](../../../ising-to-o-n/work/os/vector/qubit.md#两组占数的失衡)，令一组只有 $t$ 槽，另一组为其余所有槽。于是给定 $t$ 被占时其余槽的律被给定 $t$ 空闲时的律按坐标序支配。有限偏序上可取保序耦合，例如把前一份质量连到后者中支配它的点，所有上集的质量比较正是有限网络满流条件。按齐次次数两张表恰差一个槽。合并同处两槽即得 (1)。有确定插入时也可将表律按任意正槽权重乘后归一，(9) 的稳定性及同样的耦合仍成立。

## 同一枚荷与置换的固定点

取 $N\ge3$ 和共同的 $A$。另加一枚根槽 $o$，仍在点 $x$，取 $b_o=1$。以下有一份在 $\{o\}\cup S$ 上的随机置换 $\pi$，记 $E=\{\pi(o)\ne o\}$、$\ell$ 为含 $o$ 的圈长。把 $o$ 从圈中删掉，得 $S$ 上置换 $\gamma$，记
$$
                 H=|\{i:\gamma(i)\ne i\}|.
$$
它满足
$$
 \boxed{\begin{aligned}
         &\Pr(E)=m_1,\qquad \Pr\{\gamma(i)=j\}=C_{ji},\\
         &D\log m_1
           =\Pr\{\ell=2\mid E\}
                 +\tfrac12\big[\mathbb E(H\mid E)-\mathbb E H\big].
 \end{aligned}}                                                      \tag{10}
$$
因此若 $D\log m_1\le-\delta$，在本来每个 $\gamma(i)\ne i$ 都很罕见的情形下，条件于根槽非固定仍要使其它槽的非固定点总数的期望减少至少 $2\delta+2\Pr\{\ell=2\mid E\}$。

### 置换的概率

每一槽取
$$
        D_b(s)=\tfrac12
          \begin{pmatrix}
          1+b A & b z\\ b\bar z&1-b A
          \end{pmatrix},
$$
则 $(u,1)D_b(s)(1,v)^{\mathsf T}$ 正是 (5)。新增根槽也用此矩阵。各槽张量积在原零场下的期望是置换算子的非负线性组合 $\sum_\pi a_\pi U_\pi$。确实条件于 $A,X,Y$ 以外的全部坐标后，各点余下三维方向构成不齐边强的零场三分量铁磁图。每槽取缩放系数 $d=b|(A,X,Y)|\in[0,1]$，矩阵就是 $d$ 倍单位方向的纯态矩阵加 $(1-d)I/2$。展开后用[三分量外槽的置换表示](../../../ising-to-o-n/work/infrared/qubit.md#边缘的八个变量)，其余槽补入恒等算子即可。对外坐标平均仍在同一个有限生成闭凸锥内。取置换算子约定为输出的 $\pi(i)$ 位等于输入的 $i$ 位。

以 $a_\pi(1+\mathbf1_{E^c})$ 为权归一取 $\pi$。这是在根槽取迹后的权，因为固定根的置换给两份迹，非固定时只从相应圈中删去 $o$。给定该置换取独立公平的输入 $\tau$，令输出 $\sigma_{\gamma(i)}=\tau_i$。这便是 $k=0$ 的系数律，故得 (10) 的 $C_{ji}$ 式，及 $\mathbb E\sum_j|I_j^{(0)}|=\mathbb E H/2$。

在根槽改取上右矩阵元的两倍，即插入 $z_x$。这时输出根为 $+$、输入根为 $-$，只留下 $E$ 上的置换。给定这种置换，输入的一枚标记 $\pi^{-1}(o)$ 必为 $+$，其余 $n-1$ 处独立公平，且 $\pi(o)$ 输出为 $-$。和根取迹相比，少了一个自由输入号，恰与矩阵元前的二倍抵消。故 $m_1=\Pr(E)$，新律对置换正是原律条件于 $E$。一般每个移动的非根槽都有一半概率输入输出不同，唯一例外是 $\ell=2$，此时与根同圈的槽必然不同，且在删根后的 $\gamma$ 中是固定点。所以
$$
             \mathbb E\sum_j|I_j^{(1)}|
                   =\tfrac12\mathbb E(H\mid E)+\Pr\{\ell=2\mid E\}.
$$
减去未插入时的读数即为 (10)。这里没有假定置换分解唯一，(10) 的组合对任一分解都相同。
