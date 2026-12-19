# 双层增压和大荷温度窗口

记 $b=\beta_\chi$，采用[贯穿密度](density.md)中的 $M,P_b,\Pi_b$。$M(h)$ 为三维单层在全空间、耦合 $b$ 时的正场磁化。$X_r=\sum_{Q_r}G$，$B_r=\sum_{Q_r}G^2$ 都在耦合 $b$ 的全空间自由态用点积二点定义。此处 $B_r$ 只代表平方和，横截面另记为 $S_R=[-4R,4R]^2$。

## 保留平方和的上界

有绝对常数 $c,C>0$，在 $r\ge1$、$h>0$ 满足
$$
 t X_r\le c,\qquad t\chi(h)\le c,\qquad \chi(h)=M(h)/h
$$
时，
$$
 \boxed{\quad\Pi_b(t)
 \le C\left(t M(h)^2+t^2 B_r+\frac{t^2 X_r\chi(h)}{r^3}\right).\quad}       \tag{1}
$$
与[扣除平方和的双层估计](../dimer-hit/bulk.md)相比，此处保留整个平方和，只需小的 $tX_r$，**没有**使用 $X_s/X_r$ 的严格上界。

在有限自由盒中，两层逐点竖直耦合为 $0\le u\le t$，全体点同场 $h$。由 Ginibre，零场双层压强增量的 $u$ 导数不超过这个正场中两层对应点的点积均值按单层体积的平均。利用[横向逐段展开](../dimer-hit/bulk.md#横向开路的整段估计)，每点磁化不超过 $M(h)/(1-u\chi(h))\le 2M(h)$。带场对应点的纵向中心化协方差不超过其横向核。故剩余只须估计对应点的横向核平均。

为明确沿路径使用的界，在每点的径向削弱参数为 $p_i$ 时，一个不换层完整水平段的权重和受单层的带场、带削弱横向核控制，因给定整段删弱的配分比随加入非负竖边减小。其点态上界为原全空间 $G(x-y)/2$。若后接一条竖边，则由 Ward 公式，整段及这条竖边的行和至多 $u\chi(h)$，末段位移固定时只用点态界。这里行和使用结束段前的径向参数乘在终点上，正是后接竖边会带的因子，详见所引逐段公式 (4)。

每条从一点到另一层对应点的开路有 $2k$ 个水平段和 $2k-1$ 条竖边，$k\ge1$。若有一段长度按两端最大范数位移超过 $r$，则用[闭路换根](../dimer-hit/bulk.md#闭圈与长段)将其作为最后一段，至多多出 $2k$。这一步须对全部起点平均。最后一段点态上界为 $C X_r/r^3$，其余逐次用行和，合计不超过
$$
 (C X_r/r^3)\sum_{k\ge1}2k (u\chi(h))^{2k-1}
 \le C' u X_r\chi(h)/r^3.
$$
若所有水平位移均至多 $r$，以 $G_r=G\mathbf1_{Q_r}$ 放大逐段的点态界。会合在固定终点的末两段卷积受 $\|G_r\|_2^2=B_r$ 控制，其余用 $X_r$。故合计至多
$$
 \sum_{k\ge1} u^{2k-1} B_r X_r^{2k-2}\le C u B_r .
$$
把这些估计相加，积分并取热力学极限得 (1)。

因此若 $M(h)\lesssim h^{1/5}$，则
$$
 \boxed{\Pi_b(t)\lesssim t^{3/2}\qquad(t\downarrow0).}                    \tag{2}
$$
取 $h=A t^{5/4}$、$r=\lfloor\delta t^{-1/2}\rfloor$，$A$ 大、$\delta$ 小，即有两项小常数条件，因为 $X_r\lesssim r^2$。由 $B_r\lesssim r$ 代入即证。

## 假想无界曲率的纪录尺度

在标准柱曲率创纪录半径 $R\to\infty$，记 $Y=\mathcal T_R$，假设 $Y\to\infty$。写
$$
 H_R=\sqrt{R^3 B_R},\qquad
 u_R=\min\{1/X_R,\sqrt Y/H_R\}.
$$
若采用[大荷轨道估计](../large-charge/trajectory.md)中扩大固定比例的平方和，只会使窗口相差绝对倍率。由轴向单调、真壳比较可见 $B_{A R}\lesssim_A B_R$ 对固定 $A>1$ 成立。取足够小固定 $c>0$，有
$$
 \Pi_b(c\,u_R)\lesssim Y/R^3.                                           \tag{3}
$$
事实上在 (1) 取 $r=R$，$h=\sqrt{Y/(R^3X_R)}$。由[正边界和实场比较](equation.md#两个方向的比较)以及同页 (2) 前的上界，
$$
 M(h)\le W_{5R}+hX_{5R}/2\lesssim \sqrt{Y X_R/R^3},
 \qquad \chi(h)\lesssim X_R.
$$
于是 $u_R M(h)^2\lesssim Y/R^3$，$u_R^2B_R\le Y/R^3$，末项至多 $C/R^3$。这一步实际只需 $Y$ 有正下界。

选整数 $P_R\asymp Y$，按[边际能量上界](../large-charge/proof.md#临界尺度与压强)有 $R E_{P_R}(0)\lesssim P_R$。这里 $E_p(\tau)$ 将所有时间及层内边统一乘 $e^\tau$，$\tau\le0$。由[逐边变分式 (2)](density.md)取统一 $v_e=c\,u_R/(6b)$，在整个负半轴上得
$$
 0\le -\partial_\tau E_{P_R}(\tau)
 \le \frac{C}{u_R}\left(E_{P_R}(\tau)+Y/R\right).
$$
积分、再用电荷凸性，得到任意固定 $A<\infty$ 上
$$
 \boxed{\quad
 \sup_{-A u_R\le\tau\le0}\ \max_{1\le p\le P_R}
       R E_p(\tau)/p \le C_A .
 \quad}                                                                \tag{4}
$$
因此[大荷谱的两个相遇必要条件](../large-charge/proof.md#假想近线性谱所强迫的相遇上界)在这个温度窗口同样成立。原稿中对缝的附加微扰可以再按其能量微分界实施，因为 (4) 已经保留完整的 $P_R$。[内区比较](../large-charge/integrate.md)另给出同量级的无条件温度窗口及单缝的加强。本文与原轨道指数矩方法的两种温度宽度之比为 $\min(H_R/X_R,\sqrt Y)$，其中 $H_R/X_R$ 至少有正常数下界。在 $B_R\asymp X_R^2/R^3$ 时这里只是相同量级。

## 若正场有五次方关系的单侧界

假设 $M(h)\lesssim h^{1/5}$。此输入由[二阶矩体积有界](volume.md)推出，不能仅由零场临界性得到。用 (2) 取 $v_e$ 同阶于 $(P_R/R^3)^{2/3}$，与上节相同的证明给
$$
 \sup_{-A P_R^{2/3}/R^2\le\tau\le0}\ \max_{1\le p\le P_R}
       R E_p(\tau)/p\le C_A .                                            \tag{5}
$$
所以在 (4) 和 (5) 的两种宽度中可取较大者。变化幅度足够小时还可得到加法型估计。由[密度的三次矩](density.md#一种可用的密度标度)，$-\partial_\tau E_p\lesssim R^{4/3}E_p^{1/3}$ 在 $E_p$ 有界时成立，故 $E_p(\tau)^{2/3}\le E_p(0)^{2/3}+C R^{4/3}|\tau|$。若再有一个温度质量下界 $m_{\rm ax}(b-s)\gtrsim s^\nu$，则在假想纪录尺度
$$
 \mathcal T_R\lesssim R^{\,3-3/(2\nu)} .
$$
这是因为 $m_{\rm ax}(b e^{-P_R^{2/3}/R^2})\le E_1(-P_R^{2/3}/R^2)\lesssim R^{-1}$。未在此证明要求的温度质量下界。

这类窗口用双层压强控制贯穿长度的上尾或均值。它们本身不保证两条不同贯穿迹必须相遇，也没有把正场体积有界反推为临界柱曲率有界。
