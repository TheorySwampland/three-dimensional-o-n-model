# 一个半径的一次小压强推出齐次横向指数质量下界

**条件原格定理，研究推导待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，只假设[标准柱曲率有界 H](../../os/vector/twist.md)。用[有限自由环](../winding/replace.md#正场混合压强与任意多同号腿的硬端替换)
$$
    L_r=Q_{8r}\setminus Q_{\lfloor r/8\rfloor},\qquad
    I=Q_r\cap L_r,\qquad B=\partial Q_{8r},
    \qquad A_r=Q_{6r}\setminus Q_{2r} .
$$
纵场 $w\ge0$ 任意，支在 $A_r$。$F_r(w)$ 是两组角表 $I,B$ 同钉正时的混合对数密度。以 $Z(\alpha,\beta)$ 表把两组分别钉在方向 $\alpha,\beta$ 时的配分，基准角为纵场方向。写
$$
   T=\partial_\alpha\partial_\beta\log Z(0,0),\qquad
   \delta=\frac{Z(\pi/2,\pi/2)-Z(\pi/2,-\pi/2)}
                 {Z(\pi/2,\pi/2)+Z(\pi/2,-\pi/2)} .
$$
$T$ 是两枚硬端间的指定曲率。$\delta$ 是两端各锁为一个自由横色号时两号的相关。

## 结论

有仅依赖 H 和固定几何的常数
$$
      \boxed{\qquad
         \delta\asymp T,\qquad
         c T^2\le F_r(w)\le 2\log(2)\,T .
            \qquad}                                                \tag{1}
$$
特别，存在固定 $\epsilon_*,c_*>0$，对任意一个充分大整数 $r$ 和 $b>0$，
$$
 \boxed{\qquad
     0\le w\le b\mathbf1_{A_r},\quad F_r(w)\le\epsilon_*
           \quad\Longrightarrow\quad r m_T(b)\ge c_* .
       \qquad}                                                     \tag{2}
$$
$m_T$ 为[齐次场的横向指数质量](mass.md)。结合该文 (1)，可在任意 $R$ 用
$$
              F_R(b\mathbf1_{A_R})\le C e^{-cR/r}.                  \tag{3}
$$
不要求更小尺度有好压强，也没有随 $b$ 变坏的常数。这里未给出满足 (2) 前件的自然剂量。

## 先分别接线，最后才钉正

将 $I$ 的所有角识别成一枚自由角 $\alpha$，同样把 $B$ 识别成另一枚自由角 $\beta$。它们相对两份均匀概率的密度是
$$
                 f(\alpha,\beta)=
                   Z(\alpha,\beta)/\int Z .
$$
记两边缘为 $f_1,f_2$，期望记作 $E_*$。有
$$
       0\le F_*=\log\frac{f(0,0)}{f_1(0)f_2(0)}\le F_r(w).           \tag{4}
$$
具体地，每一组先在组内加足以连通全部点的铁磁边，随后对其中一枚指定点加正纵场。在两组各自从零到全强度的矩形上，$\log Z$ 的两组混合增量可沿这两段各切一次，成为四项之和。每项由 Ginibre 非负。只保留已加完两组内部连边后再给两指定点纵场的增量。先送内部连边强度到无穷，再送指定点场强到无穷，保留项即 $F_*$。原增量给 $F_r(w)$，因为一组新增权按本组的独立 Haar 积分归一后趋于全钉正，每组的归一因子在混合增量中相消。原图边缘密度连续严格正，故这两个极限可按上述顺序使用。

写 $X_1=\cos\alpha,X_2=\cos\beta$，$Y_1=\sin\alpha,Y_2=\sin\beta$。在识别后的铁磁图，所有 $\cos(n\alpha),\cos(m\beta)$ 的协方差非负。对两角各在零点作 Fourier 展开，因单边正弦项及其零点值消失，
$$
  4\,\operatorname{Cov}_*(X_1,X_2)
       \le f(0,0)-f_1(0)f_2(0)
       \le f(0,0) F_r(w).
                                                                    \tag{5}
$$
例如可先以正 von Mises 核代替零点密度，保留 $n=m=1$ 一项再取极限。由[两次独立配对 (3)](../../lee/partner.md#两次独立配对)，
$$
     K_*^2:=(E_*Y_1Y_2)^2
       \le \operatorname{Cov}_*(X_1,X_2)
          \big[\operatorname{Cov}_*(X_1,X_2)+2 E_*X_1 E_*X_2\big]
       \le 3\,\operatorname{Cov}_*(X_1,X_2).                       \tag{6}
$$
因此只要在两角**自由**时的 $K_*$ 与两角**钉正**时的直接配对数之间作一次比较即可。

## 三组场端间没有直配的概率

删去两组已给角的点。原来伸向两组的边在剩余图上成为两组非负场 $u,v$，方向分别为 $\alpha,\beta$。组内边只给公共常数，两组之间无直接格边。由[实色开路表示](../../lee/screen.md#任意源的不等式)，在 $u,v,w$ 同向时按真实配偶取样。令 $N,P,Q$ 分别计 $uv,uw,vw$ 间的直接配对数。同组内部的路径不计。于是
$$
   \frac{Z(\alpha,\beta)}{Z(0,0)}
        =E[\cos(\alpha-\beta)^N\cos(\alpha)^P\cos(\beta)^Q],
                         \qquad T=E N .                            \tag{7}
$$
这里 $\cos(\alpha-\beta)^N$ 指余弦值的 $N$ 次幂。

以下两个界只用这三组互离的几何，且第一个界对**任意逐点减小振幅**后的图仍然一致，
$$
       \Pr(N=P=Q=0)\ge c,\qquad
       \Pr(N=1,\ P=Q=0)\ge c\,E N .                                \tag{8}
$$
先将 $v,w$ 合为一组。$u$ 与这组的端点支撑相距至少 $r$ 的固定倍，故相对角曲率由[两标签单调性](../../lee/phase/rayleigh.md#标签相位与重定向)、[固定比例分片](../../lee/series.md#串联与分片)和 H 至多为常数。此处是两组场，无其它背景。由[直配数的零次概率](../../lee/phase/angle.md#路径解释)，$N=P=0$ 的概率至少为 $e^{-C}$。同样在撤去 $u$ 的图上，$v,w$ 间没有直接配对的概率至少为 $e^{-C}$，任意余振幅均可。

为将两次比较串接，在 $N=P=0$ 中按 $u$ 场腿数 $2k$ 展开，固定其内部的实际配法，先抽出全部 $k$ 条 $uu$ 路。给定这些路和实际停留时间后，剩下的配偶就是扣时后的 $v,w$ 两组场模型。确实 $u$ 的所有标签都已配完，未归一展开中只余 $v,w$ 两个场的指数。抽路使用[实际配分比和振幅积分 (2)](../../lee/screen.md#任意源的不等式)，剩余场腿也乘当地余振幅。于是条件下 $Q=0$ 的概率仍至少为 $e^{-C}$。这证明 (8) 第一式。

再标记一条 $uv$ 路，未归一总质量为 $E N$。先抽这条路，其余仍用三个同向场及相应余振幅。按 (8) 第一式要求所有剩余配对均不跨组。这样原来的 $uv$ 路唯一，标记没有重数，给出 (8) 第二式。两次抽路的差别在于后一次只指定一条，所有未指定的场标签仍作完整指数展开。

## 积回两枚自由角

对任意非负整数 $n,p,q$，下式均非负，
$$
  \int (\sin\alpha\sin\beta)
       \cos(\alpha-\beta)^n\cos(\alpha)^p\cos(\beta)^q\,d\alpha\,d\beta .
$$
积分按归一 Haar 读。展开 $\cos(\alpha-\beta)=\cos\alpha\cos\beta+\sin\alpha\sin\beta$ 后，任一角的奇幂积分为零，其余都是非负偶次矩。去掉两个正弦时亦然。于是由 (7)、(8)
$$
 \begin{aligned}
     1/f(0,0)&\ge \Pr(N=P=Q=0)\ge c,\\
     K_*/f(0,0)&\ge \tfrac14\Pr(N=1,\ P=Q=0)\ge c' T .
 \end{aligned}
$$
$f(0,0)\ge1$ 由 (7) 显然。用 (5)、(6) 即得 $T^2\lesssim F_r(w)$。同时
$$
               \delta=
         \frac{\Pr(P=Q=0,\ N\text{ 奇})}
              {\Pr(P=Q=0,\ N\text{ 偶})}.
$$
分母有常数下界，分子介于 $c E N$ 和 $E N$，故 $\delta\asymp T$。最后 $F_r(w)\le 2\log(2)T$ 直接用[已有正场的混合压强 (2)](../risk/background.md#移动一个端分别看另两组)，把两组钉扎先取有限场，再将钉组内角随其场一起转动后取硬极限，见[硬壁的混合导数](mass.md#通过两张扩大的硬壁转到齐次场)。得 (1)。

## 由单环传到全格

将内洞补回，内端扩到整个 $Q_r$ 且硬钉同一角。$Z(\alpha,\beta)$ 多一个与两角都无关的因子，所以 $\delta$ 不变。取全格齐次纵场 $b$，给定 $Q_{8r}$ 外的横振幅及外外横色开闭，不给任何号。由[给定外表的穿越上界 (2)](../smoothing/mass.md#给定外表后仍有小穿越概率)，内部从 $Q_r$ 连到 $\partial Q_{8r}$ 的概率至多为 $\delta$。所引证明在比较图只保留 $w$，依靠的是 $b-w_i\ge0$，允许任意这样的场形。两端分别接横号并令各自振幅为一后，得到的正是本页 $\delta$。

由 (1) 取 $\epsilon_*$ 小到 $27(C\sqrt{\epsilon_*})^{1/18^3}<1/2$。沿[小盒穿越链](../smoothing/mass.md#从有限盒到指数)在每条格块链中取至少 $1/18^3$ 比例的互离盒，逐个给定其余盒资料。固定长度 $n$ 的链至多有 $27^n$ 种走向，故 $K_b(0,x)\le C e^{-c|x|_\infty/r}$。这给 (2)。再用[齐次质量到任意大环 (1)](mass.md#结论)，即得 (3)。
