# 共同报告中扣去整份对角

**研究推导，待复核。** 这是[高斯回归问题](../onset/score.md)的两个无槽数限制情形。一个允许任意秩但需弱相关，另一个允许强相关但非对角元须来自同一根向量。最后给一般矩阵上的两条单点估计。

## 结论

沿用[槽路径和](../onset/slot.md#两种开路权)的 $P,H=H(G)$，令 $D=\operatorname{diag}(H_{ii})$。取 $N\ge3$，$\alpha=N/2$。设 $G$ 为逐项非负实半正定阵，对角严格正。考虑
$$
   G^\circ=G-\operatorname{diag}(G_{ii}),\qquad
   \boxed{\qquad H^{-1}+G^\circ\succeq D^{-1} .\qquad}              \tag{1}
$$
这足以推出所引回归问题 (1)，那里只需从 $G$ 扣去一部分对角。一般的 (1) 为假，下文给出[八槽反例](#八槽反例)。以下两种情形各自足够，且结论允许任意多份直和。

* 将 $G$ 沿对角合同归一到 $G_{ii}=1$ 后，有 $\|G^\circ\|_{\rm op}\le1/4$。
* 存在列 $a\ge0$，使 $G-aa^\top$ 为非负对角阵。

正对角阵 $B$ 把 $G$ 变成 $BGB$ 时，$H,D$ 都在两侧乘 $B^{-1}$，直接由每条简单路的权可见。所以两种归一都可以用。

## 弱相关时控制删槽误差

已归一 $G_{ii}=1$。写
$$
 T=G^\circ/\alpha,\quad \rho=\|T\|_{\rm op},\quad
 R=\alpha H,\quad d=\operatorname{diag}(R_{ii}),\quad
 L_i=(T^2)_{ii},\quad M=(I-T)^{-1}.
$$
证明下列有余量版本，
$$
          S:=R^{-1}-d^{-1}+T\succeq
                           \tfrac3{20}\operatorname{diag}(L_i).      \tag{2}
$$

将任意子集 $J$ 的真空权改为 $P_0(J)=\alpha^{-|J|}P(J)$。于是每个固定点权一，每个非平凡有向圈权为 $\alpha$ 乘各步的 $T$。在 $J$ 上抽此置换，$i\in J$ 不是固定点的概率至多
$$
     \theta_i=\frac{\alpha L_i}{1-\rho},
       \qquad \theta=\frac{\alpha\rho^2}{1-\rho}\ge\theta_i .
$$
确实，指定通过 $i$ 的非平凡圈以后，剩余真空与原真空之比至多一。放开简单性后，圈长 $k\ge2$ 的上界为
$\alpha(T^k)_{ii}\le\alpha L_i\rho^{k-2}$。

$R$ 的路和是各简单路 $p$ 付 $T_p$ 再乘
$W_I(p)=P_0(I\setminus Vp)/P_0(I)$，即路上诸点全为固定点的概率。$I$ 在下标中表全体槽。用 $R^{(i)}$ 表删 $i$ 后的路和，行列 $i$ 补零。故
$$
  1-\theta\le d_i=R_{ii}\le 1,\quad 0\le R\le M,\qquad
  |R-R^{(i)}|_{kj}\le \theta_i M_{kj}+M_{ki}M_{ij}.                 \tag{3}
$$
这里和下文绝对值以及 $\le$ 用于矩阵时按元素。对避开 $i$ 的路，条件于 $i$ 是固定点给出的概率就是 $W_{I\setminus i}(p)$，故变差至多 $\theta_i$。经过 $i$ 的路在该处断开，给 (3) 的第二项。

从 $i$ 起步后删去 $i$，得
$$
 R_{ij}=d_i(T R^{(i)})_{ij}\quad(j\ne i),\qquad
 b_i=\frac{(TR)_{ii}}{d_i}=(TR^{(i)}T)_{ii}.
$$
因各条路非负，$(1-\theta)L_i\le b_i\le L_i/(1-\rho)$。令 $B=\operatorname{diag}(b_i)$。$(S-B)R$ 的对角为零，非对角为
$$
        (T(R-R^{(i)}))_{ij}-b_i R_{ij}.
$$
在 (3) 的分解中，经 $i$ 的路乘上第一步后为非负量，和 $b_i R_{ij}$ 均至多 $L_i M_{ij}/(1-\rho)$。两者相减仍由同一个量控制。避开 $i$ 的误差至多 $\theta_i (TM)_{ij}$。合起得
$$
      |(S-B)R|\le\operatorname{diag}(L_i)\,F,\qquad
      F=\frac{\alpha+1}{1-\rho}(M-I).
$$

令 $E=\theta I+M-I$，则 $|R-I|\le E$。由 $\rho\le1/(4\alpha)\le1/6$，
$$
   \theta\le1/20,\quad
   \|E\|_{\rm op}\le1/4,\quad
   \|F\|_{\rm op}\le\frac{(\alpha+1)\rho}{(1-\rho)^2}
                  \le3/5 .
$$
几何级数给 $|R^{-1}|\le (I-E)^{-1}$。因 $F,E$ 交换，$K=F(I-E)^{-1}$ 对称，逐项非负，算子范数至多 $4/5$。而 $S-B$ 也对称，故
$$
   |S-B|_{ij}\le\min(L_i,L_j)K_{ij}\le \sqrt{L_i L_j}\,K_{ij}.
$$
对任意列取绝对值后用算子范数，即得 (2)。这里不需 $\min_i L_i$ 的正下界。

## 任意强度的同一方向

去掉 $a_i=0$ 的独立槽，再按 $a_i$ 缩放，令
$G=\mathbf1\mathbf1^\top+\operatorname{diag}(c_i/\alpha)$。可先假定 $c_i>0$，最后由连续性及[槽响应的正定性](../onset/ban.md#只含一套边权的矩阵问题)取极限。令
$$
 p(q)\propto q^{\alpha-1} e^{-q}\prod_i(c_i+q),\qquad
 r_i(q)=(c_i+q)^{-1},\quad \rho=\mathbb E q/\alpha,
 \quad \mathbb E'f=\mathbb E(qf)/\mathbb E q .
$$
由[实高斯回归 (2)](../onset/score.md#实高斯的回归)，记 $D_i=D_{ii}$，则
$$
 D_i=\mathbb E r_i,\qquad
 H_{ij}=\rho\mathbb E' r_i r_j\ (i\ne j),\qquad
 H\mathbf1=\rho\mathbb E' r,\qquad
 1+\mathbf1^\top H\mathbf1=\rho .
$$
于是
$$
 A=(H^{-1}+\mathbf1\mathbf1^\top)^{-1}
   =\operatorname{diag}(D_i-\rho\mathbb E' r_i^2)
                              +\rho\operatorname{Cov}'(r),\qquad
 A\mathbf1=\mathbb E' r .
$$
所有 $r_i$ 随 $q$ 递减，故 $A$ 的非对角元非负。

删去第 $i$ 个因子，记相应均值和方差为 $m_i,v_i$。新律是形状 $\alpha+k$、率一的 Gamma 混合，直接展开乘积即可。于是 $v_i=m_i+\operatorname{Var}(k)\ge m_i$，并且
$$
 \frac{D_i}{1+D_i}-(A\mathbf1)_i
  =\frac1{c_i+m_i+1}-\frac{m_i}{c_i m_i+m_i^2+v_i}
  =\frac{v_i-m_i}{(c_i+m_i+1)(c_i m_i+m_i^2+v_i)}\ge0 .
$$
所以 $\operatorname{diag}(D_i/(1+D_i))-A$ 是带非负势的图 Laplace 阵。取逆即得 (1)。

## 一般矩阵的单点余量

仍用 $G$ 表未归一的矩阵，$g_i=G_{ii}$。令
$$
 C=G+GHG,\qquad U=(H^{-1}+G)^{-1},\qquad
 \Delta=\operatorname{diag}\left(\frac{D_i}{1+g_i D_i}\right)-U .
$$
(1) 即 $\Delta\succeq0$。不加秩或范数限制，以下总有
$$
                (\Delta C)_{ii}\ge0.                                \tag{4}
$$
若另有 $G=WW^\top$ 且 $W$ 逐项非负，则
$$
   U_{ii}\le\frac\alpha{\alpha+1}D_i,\qquad
   \Delta_{ii}\ge \frac{D_i(1-\alpha g_iD_i)}
                           {(\alpha+1)(1+g_iD_i)}\ge0 .              \tag{5}
$$
(4) 可对点求和给出加权迹的符号。这两条都未控制一般的交叉项。

每色取协方差 $G/2$ 的实高斯列，记 $Z_i=X_i^1+\mathrm iX_i^2$，$q_i=\sum_{a=1}^N(X_i^a)^2$。以 $\prod_{j\ne i}q_j$ 改权，记 $q_i$ 的均值和方差为 $m_i,v_i$。再乘回 $q_i$ 得全权，由[高斯平移](../onset/slot.md#起点的切线)或正态分部，
$$
   D_i=1/m_i,\qquad C_{ii}=\frac{m_i^2+v_i}{\alpha m_i},
     \qquad (UC)_{ii}=(HG)_{ii}=\frac1\alpha .
$$
最后一式也可将从 $i$ 起的开路接回 $i$，恢复含该槽的圈。

删槽律的 $q_i$ 是形状 $\alpha+k$、尺度 $g_i$ 的 Gamma 混合。事实上高斯下给定第 $i$ 行，并将其旋至 $(\sqrt{q_i},0,\ldots,0)$，则各行的第一复平面有平移 $G_{ji}\sqrt{q_i}/g_i$，余下中心高斯联合律在该平面的共同转动下不变。展开其余槽的乘积，先选出用平面平方模的那些槽。它们贡献多项式
$$
     \left|\prod_{j\ {\rm 选中}}\left(Z_j^0+
                            G_{ji}\sqrt{q_i}/g_i\right)\right|^2 ,
$$
其中 $Z_j^0$ 为条件中心高斯。不同齐次次数正交，剩下的是 $q_i$ 各次幂乘平方模，再乘未选中槽的非负因子。故所有混合系数非负。这也给 $m_i\ge\alpha g_i$。因此
$$
   (\Delta C)_{ii}
      =\frac{v_i-g_i m_i}{\alpha m_i(m_i+g_i)}
      =\frac{g_i^2\operatorname{Var}(k)}{\alpha m_i(m_i+g_i)} ,
$$
即 (4)。

若 $W$ 逐项非负，在删槽律取 $F(t)=\mathbb E\exp(t Z_i+\bar Z_i)$。高斯平移给
$$
       F(t)=e^{g_i t}
       \frac{P_{-i}(t u,u)}{P_{-i}(0,0)},\qquad u_j=G_{ji}\ (j\ne i),
$$
其中 $P_{-i}(x,y)$ 是[槽平移多项式](../onset/slot.md#起点的切线)，按 $W$ 的非负列施加波算子即可。故 $(\log F)''(0)\le0$。另一方面旋转不变性给
$$
      F(t)=1+\frac{m_i}{\alpha}t+
                \frac{m_i^2+v_i}{2\alpha(\alpha+1)}t^2+O(t^3),
$$
从而 $v_i\le m_i^2/\alpha$。因 $G\succeq G_{\cdot i}G_{i\cdot}/g_i$，逆阵引理给
$$
       U_{ii}\le D_i-\frac{(HG)_{ii}^2}{g_i+(GHG)_{ii}}
                = D_i-\frac{1}{\alpha^2 C_{ii}}
                \le\frac{\alpha}{\alpha+1}D_i ,
$$
这就证明 (5)。

## 八槽反例

取 $N=3$，两组各 $m=4$ 个槽。组内每项 $G_{ij}=1$，组间每项 $G_{ij}=a=2/5$。这是两根非负单位向量各重复四遍的 Gram 阵。以 $P_{r,s}$ 表两组各 $r,s$ 个槽的真空权，则
$$
 P_{r,s}(a)=(\alpha)_r(\alpha)_s
      \sum_{k=0}^{\min(r,s)}
       \binom rk\binom sk\frac{k!}{(\alpha)_k}a^{2k}.
$$
其中 $(\alpha)_r$ 是升阶乘。确实其指数母函数为
$((1-x)(1-y)-a^2xy)^{-\alpha}$，先展开 $a^2$ 再读 $x^r y^s$ 即得。

记 $P=P_{m,m}(a)$。固定槽 $i$ 对另一组的 $H_{ij}$ 求和得到 $P'(a)/(2m\alpha P)$，因为标记一条跨组步后余下的是同一对端点之间的开路。再用 $(HG)_{ii}=1/\alpha$，$H$ 的行和与对角元分别为
$$
    h=\frac1\alpha+(1-a)\frac{P'(a)}{2m\alpha P}
      =\frac{1051104790}{1191738129},
       \qquad D_i=\frac{P_{m-1,m}(a)}{P}.
$$
于是 (1) 的左减右在全一列上的特征值为
$$
     \frac1h+m(1+a)-1-\frac{P}{P_{m-1,m}(a)}
        =-\frac{3906240203616}{3640425235067725}<0 .
$$
加足够小的正对角后仍违反 (1)，也可要求 $G$ 正定。

## 至多扣去一半对角

更一般地，若给一个固定 $\delta$，要求对任意有限个槽和相应的 $G$ 都有
$$
           H^{-1}+G^\circ+\delta\operatorname{diag}(G_{ii})
                                      \succeq D^{-1},                \tag{6}
$$
则对每个 $N\ge3$ 都必须有 $\delta\ge1/2$。这不排除[原问题](../onset/score.md)中的比较。尤其下面的重复槽未加私人对角时，原问题在极限中可保留 $\delta=1$。

取有限铁磁单位球面图，对称耦合 $J$ 对角为零，每条无向边的指数权为 $J_{ij}s_i\cdot s_j$。在各点复制 $m$ 枚槽，按[重复槽逼近](../onset/ban.md#两种极限)取
$$
 B=(mI-J/2)^{-1},\qquad G=EBE^\top,\qquad
 V_{ij}=\alpha^{-1}\mathbb E(s_i\cdot s_j),\qquad
 \lambda_i=\tfrac12\sum_jJ_{ij}\mathbb E(s_i\cdot s_j).
$$
其中 $E$ 为槽对点的关联阵。将 (6) 左减右按等距阵 $E/\sqrt m$ 压缩再乘 $m$，令 $m\to\infty$，极限为
$$
     L+\delta I,\qquad
     L=V^{-1}+J/2-\operatorname{diag}(\alpha+\lambda_i).              \tag{7}
$$

事实上 $m^{-2} E^\top H E\to V$，而重复槽的置换对称使该压缩子空间对 $H$ 不变，故逆阵项给 $V^{-1}$。另有 $mB=I+J/(2m)+O(m^{-2})$。对角项中，点 $i$ 的任一槽都有 $D_{ii}^{\rm slot}=\mathbb E_{\pi_m}(1/q_i)$，其中
$$
 d\pi_m(q)\propto Z(q)\prod_i q_i^{m+\alpha-1}e^{-m q_i}dq_i ,
$$
$Z(q)$ 是平方半径 $q$ 的角配分。关于 $q_i$ 分部，
$$
      (m+\alpha-1)\mathbb E_{\pi_m}(1/q_i)
          =m-\mathbb E_{\pi_m}\partial_{q_i}\log Z(q)
          =m-\lambda_i+o(1).
$$
最后一步由 $q$ 集中到全一列和导数上界
$|\partial_{q_i}\log Z(q)|\le\sum_j J_{ij}\sqrt{q_j/q_i}/2$ 得到，固定阶正负矩均由所引 Gamma 逼近控制。这给 (7)。

注意 $\operatorname{tr}(VL)=0$。故若取 $\delta=0$，任何 $L\ne0$ 的物理图都会破坏 (6)。为得到统一限制，取 $n\ge2$ 个点的完全图，边强均为 $j$，令 $t=\mathbb E(s_1\cdot s_2)$。$L$ 在全一列上的特征值为
$$
       \frac{\alpha}{1+(n-1)t}-\alpha+
                           \frac{n-1}{2}j(1-t).
$$
固定 $n$ 令 $j\to\infty$ 时，
$$
       j\binom n2(1-t)\ \longrightarrow\ \frac{(N-1)(n-1)}2 .
$$
确实，固定第一点后，$F=\sum_{i<l}(1-s_i\cdot s_l)$ 只有全对齐的一个零点。其切坐标二阶项是 $\sum_{i<l}|u_i-u_l|^2/2$，$u_1=0$，正定。对 $e^{-jF}$ 及 $jF e^{-jF}$ 同时作 $u\mapsto u/\sqrt j$，小邻域内有高斯支配，外面指数小，故后者与前者积分之比趋于切空间维数的一半。这就证明所示极限，并给 $L$ 的该特征值趋于 $-(1-1/n)/2$。最后令 $n\to\infty$ 即得必要条件。
