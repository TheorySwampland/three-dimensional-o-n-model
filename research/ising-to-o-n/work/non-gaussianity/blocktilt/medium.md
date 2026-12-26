# 极点以前横向二荷的零余项

**研究推导，待复核。** 三维最近邻零场单位球面，在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的偶周期热力学极限。假定 W，沿可积二荷纪录取[零场无余项](vanish.md)的共同子列。取[正主磁窗](../largefield/row.md#结论) $U$，支在固定宏观开立方体 $D$，用充分大的有限周期逼近。场轴记为 $X$，真实坐标 $X_i,Y_i,Z_i$ 均含 $\sqrt2$，$Y,Z$ 是与 $X$ 垂直的另两根实轴。写
$$
        g=g_R,\quad b=b_R,\quad
        M=X_U,\quad \mathbb E_0 M^2=1,\quad
        \tau^2=1-\mathbb E_0 M^4/3,\qquad
        \mathbb E_t=\frac{\mathbb E_0 e^{tM}(\,\cdot\,)}
                              {\mathbb E_0 e^{tM}} .
$$
下面只加一个非负场强 $t$。外场是辅助试验。

## 结论

设 $t^2\tau\le L$，$L$ 固定。若 $N=3,4$ 则在此全段有下述结论。对一般固定有限 $N\ge5$，本页另取
$$
                         t\sqrt\tau\log(1/\tau)\longrightarrow0 .   \tag{1}
$$
对任意实 $w\in C_c^\infty(D)$，置 $v_i=w(i/R)/(R^3 b)$。用 $Y_R(f),Z_R(f)$ 记磁窗，系数为 $f(i/R)/(R^3\sqrt g)$，取非负光滑近似单位 $\eta_{\delta,x}$。则
$$
  \boxed{\quad
      \lim_{\delta\downarrow0}\limsup_R\,
       \mathbb E_t\left[
          \sum_i v_iY_i Z_i
            -\alpha\int w(x)Y_R(\eta_{\delta,x})Z_R(\eta_{\delta,x})\,dx
                       \right]^2=0 .
        \quad}                                                      \tag{2}
$$
方括号的平方在期望内。因而极限的每个横向实对称无迹张量都是原协方差 $G$ 的磁 Wick 平方，$\alpha=1/\sqrt2$。旋转四十五度即给对角差，固定维数下用实线性组合即可。也可先对 $w\ge0$ 证明。

## 一次时间的下界

任何 $t^2\tau\le L$，固定一组内支横向磁窗在真实带场律仍有原高斯极限和固定矩收敛。对所需的四次以下读数，直接先抽全部纵场桥，在余图上读零场横轴。按[余图子窗 (1)](../largefield/subwindow.md#结论)对二点各项取极限，再用零场单窗亏损对非负子窗的单调性和[指定配对](../arrival/linear.md#结论)，各固定磁腿的四点在典型余图上趋于原 Wick 式。积分中的一致可积性只需原场下各单根横轴的固定高矩，用[两根轴的扇区 (3)](../largefield/subwindow.md#两根磁轴的扇区)。该式代入 $y=t^2/2$，分母至少 $e^{-L^2/8}$，任意固定的有界横源复盘都可逐项取极限。混合高阶同样可用余图的非负大窗和各固定磁阶 Wick 上界。所有所用磁窗由 $U$ 的固定倍支配。

固定非负内支磁窗 $f,h$。记 $D_R=\sum_i v_i Y_i Z_i$。因两色只各有两腿，将它们在张量点接成一条带实际时间的普通桥，得
$$
     \mathbb E_t[D_R Y_R(f) Z_R(h)]
          =\int R_t(\gamma)\,S(\gamma)\,d\mu_{fh}^0,\qquad
     S=\sum_i v_i T_i^\gamma .
$$
这里 $\mu^0$ 是未归一零场桥，$R_t$ 为删桥以后的磁配分比除以原图磁配分比，记号同[初图单访](../largefield/row.md#在主窗上先读一条新桥)。因 $\mu_{fh}^0$ 由主窗桥的固定倍支配，且 $S$ 在主窗桥上的二阶矩有界，按[两个实场的亲和度 (2)](../plateau/affinity.md#两个实场)有
$$
        \int (1-R_t)_+ S\,d\mu^0_{fh}\lesssim_L t\tau=o(1)
                                                        \qquad(w\ge0).
$$
这里可以只去掉下降部分，用 $(1-R)_+\le2|1-\sqrt R|$。因此左侧混合矩下极限至少为相应的零场磁链值。取 $f=h=\eta_{\delta,x}$，先固定 $\delta$ 后按 $w(x)dx$ 积分，由 Fatou 仍有此下界。故要证明 (2)，只须证
$$
            \limsup_R\big(\mathbb E_t D_R^2-\mathbb E_0 D_R^2\big)
                                 \le0 .                            \tag{3}
$$
展开 (2) 的平方即可，纯磁项在固定 $\delta$ 下由前述四点及支配收敛处理，最后用[零场无余项](vanish.md)。

## 横向二阶矩的复盘

令 $\zeta_i=(Y_i+\mathrm i Z_i)/\sqrt2$，则
$$
      2\mathbb E_t D_R^2
           =\mathbb E_t\left|\sum_i v_i\zeta_i^2\right|^2 .
$$
当 $N=3,4$，直接用[两块反序 (2)](../continuation/weight/pole.md#与纵向场正交的两根轴)取该处 $s=0$。这已给 (3)。

设 $N\ge5$。对复数 $s$ 写
$$
        F_R(s)=\sum_{ij} v_iv_j
             \frac{\mathbb E_0[\zeta_i^2\bar\zeta_j^2
                                       e^{s M/\sqrt\tau}]}
                       {\mathbb E_0 e^{s M/\sqrt\tau}} .
$$
有与 $R$ 无关的 $a>0$，使 $F_R$ 在 $|s|\le2a$ 解析且
$$
            \sup_{|s|\le2a}|F_R(s)|\le C\tau^{-2},\qquad
            \sup_{-a\le s\le a}|F_R(s)|\le C.                       \tag{4}
$$
第二式正是[二荷积分 (3)](../harmonic/energy.md#结论)，其中同号和反号场由翻轴等价。

说明第一式适用于全部点对包括近对。按[极点尺度的复盘 (2)](../harmonic/point.md#一份可在极点尺度展开的量)，将场轴取为共同实轴 $e$，$A_i(u)=s_i\cdot e+\mathrm i s_i\cdot u$，$u\perp e$ 单位实向量。对三组固定 $u,u'$ 使 $d=(1-u\cdot u')/2$ 在 $(0,1]$ 内取三个不同值。关于 $d$ 的二次多项式
$$
       H_{ij}(s,d)=
           \frac{\mathbb E_0[A_i(u)^2 A_j(u')^2 e^{s M/\sqrt\tau}]}
                     {\mathbb E_0 e^{s M/\sqrt\tau}}
$$
的二次项系数正是 $F_R$ 所用单对的配分比。这个等式也可先在实场按接法计算，再作解析延拓。

对每个 $d$，所引两侧交错在提取前两个分子因子后给
$$
      H_{ij}(s,d)=P_{ij}(s^2/\tau)\,J_{ij}(s^2/\tau).
$$
这里 $P_{ij}$ 次数至多二、系数非负，$J_{ij}$ 及倒数在 $|s|\le2a$ 上有一致上界。只需分母根参数的平方和为 $\tau^2/4$ 及四次交错，取 $a$ 充分小。交错本身不要求 $i,j$ 分离。于是
$$
      |H_{ij}(s,d)|\le C\tau^{-2} H_{ij}(\sqrt\tau,d) .
$$
右侧读的是真实场强一。逐对乘非负 $v_iv_j$ 求和，得到的场强一配对一致有界。事实上两枚积分张量的零场固定四阶矩有界，各自均为平面张量；磁指数再用二阶范数即可。用三个 $d$ 插值即得 (4)。正权 $v_i$ 使这一复盘论证不需要分离点的逐格常数。

## 接近极点尺度

在 (4) 的复盘上把 $F_R$ 的 Taylor 级数截到 $m=\lceil C'\log(1/\tau)\rceil$ 次，$C'$ 充分大，在 $[-a,a]$ 上的误差至多为 $\tau$。截断为偶多项式，实区间一致有界。用区间内部的 Bernstein 不等式两次，在 $[-a/2,a/2]$ 上二阶导数至多 $C m^2$。故
$$
       |F_R(s)-F_R(0)|
              \le C\left(\tau+s^2\log^2(1/\tau)\right)
                         \quad (|s|\le a/2,\ s\ \text{实}).
$$
取 $s=t\sqrt\tau$ 及 (1) 即得 (3)。这一步在 $N\ge5$ 时仍没有覆盖 $t\sqrt\tau$ 固定正数。
