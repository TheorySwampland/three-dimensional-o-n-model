# 以终点横向磁化率为准的小场幂

**研究推导，待复核。** 三维最近邻球面铁磁，$N\ge3$，$\beta$ 限于正紧区间。正场沿 $X$，$Y$ 为任一横轴，$M(h)=\mu_h X_0$，$m=M(0+)$，$A(h)=1-N\mu_h Y_0^2$。有
$$
 \boxed{\quad
       A(H)>16 m^2\quad\Longrightarrow\quad
       M(H) A(H)^{14/3}\le C H\log^{10}(2/H)
                      \qquad (0<H\le1).
       \quad}                                                       \tag{1}
$$
特别地，若 $m=0$，
$$
 \boxed{\qquad
       M(H)\le C[H\log^{10}(2/H)]^{3/59},\qquad
       A(H)\le C[H\log^{10}(2/H)]^{6/31}.
       \qquad}                                                      \tag{2}
$$
$M^4\le A\le M^2$ 见[实际场的读数](modulus.md#有限体积的目标)，所以 (1) 推出 (2)。这里仅改进了靠近零磁化点及零磁化时的估计。[全温区撤场模](oblique.md)中的常数项为 $m$，不能从 (1) 直接改进其指数。

## 有限图上的两项输入

用正场的有限偶周期立方图，体积为 $V$，本节 $M,A$ 均按该图计算。令 $h\le p\le1/2$、$t=h/p$、$\ell=\log(2/h)$，写
$$
                   B=\frac{hM}V\operatorname{Var}\sum_iY_i^2 .
$$
以密度 $p$ 独立抽样，取[二值探针](../center/probe.md)所用的高斯噪声记录。将用下列两个界。

* 若 $t\le M$、$p\ell^2\le M^4$，由[缺口的有限图估计 (3)](../center/deficit.md#有限图估计)在 $s=0$ 得
  $$
          B\le C\left[\frac tM+ t^{1/3}p M^{-3}\ell
                          +M^2\sqrt p+M p^{5/8}\ell\right]+o_V(1).    \tag{3}
  $$
* 若 $\sqrt p\le r\le c_0 M^2/\ell$、$\sqrt p\le c_0 M^3/\ell$、$t\ell\le M^3$，由[按点选择尺度 (3)](../center/coarse.md#按点选择尺度)在 $s=0$ 得
  $$
       B\le C\left[
           \frac tM+A r\ell+\frac{M^2p}r+\frac h{M r^2}
                     +\ell^4\left(\frac p{M^2}+\frac h{M^9}\right)
                     +h^5\right]+o_V(1).                            \tag{4}
  $$

两页原文允许零场外的易平面势，列出的范围为 $N\ge4$。各向同性 $s=0$ 时两式均可用至 $N=3$，在此说明。全程留 $X,Y,W$ 三根轴，$W$ 为空轴。记录的全部谱与尾界所需的梯度和零模估计见[两种角度](oblique.md#两种角度及一个后验量)中横轴那行，三分量成立。(3) 所需的矩阵缺口只用 $X,Y$ 及空轴 $W$。它的撤点公式在[一次撤点 (3)、(4)](oblique.md#一次撤点)取横轴、$c=0$ 后正是原式，带局部磁化的分母误差同所引缺口证明，只须对给定 $X,W$ 平面外全部坐标的圆周作独立抽样。

对 (4)，[弱轴旋转 (2)](../center/weaker.md#旋转)所需第二实弱轴在 $s=0$ 由[一对配对标签 (8)](virtual.md#加入独立高斯噪声)精确代替，改变噪声尺度仅把其中对角指示的系数改成噪声方差。至多两处记录的撤去同该页。此后的给定全表圆周估计、两点强制、端点分类和标签矩阵界见[强制加入两点](modulus.md#强制加入两点)及[划分端点](modulus.md#划分端点)，从三根轴起成立。特别 (4) 的逐点选尺度还用了 $2H_{ij}^a\le b_j^a$。这是[两路表示 (1)](virtual.md#条件图和一对标签)给出的
$$
        2H_{ij}^a=\langle(W_i^2-Z_i^2) W_j W_a\rangle
                  \le\langle W_i^2 W_j W_a\rangle\le b_j^a .
$$
$Z$ 只出现一对，第一步删掉非负配对项，第二步用给定其余坐标和 $|W|$ 后的符号非负二点。余下的矩阵谱分解只涉及 $K_{ij}=\langle W_i W_j\rangle$，$A$ 的识别只用圆周，故可原样使用。上述余项在给定参数正紧区间时一致趋零。

## 终点与中间点

设 (1) 前提成立。令
$$
    u=A(H)^{1/4},\qquad L=\log(2/u).
$$
有 $u^2\le M(H)\le u$，且 $m<u^2/4$。在 $[0,H]$ 取 $h_0$ 使 $M(h_0)=u^2/2$。正场磁化连续非降，且由[全温区撤场模 (1)](oblique.md#斜轴下的一次撤点与二值探针)，
$$
     h_0\ge c u^{46}.
$$
故 $L$ 有界时 (1) 显然。以下取 $u$ 充分小。若
$$
                     \frac H{M(H)}\le u^{56/3} L^{-10},              \tag{5}
$$
则在整段 $h_0\le h\le H$ 有
$$
       u^2/2\le M(h)\le u,\qquad
       \frac h{M(h)}\le\frac H{M(H)},\qquad \ell\le C L .
$$
中央一式由纵横比较 $hM'(h)\le M(h)$ 先在有限体积成立，再取体极限。它使低磁化一段也能用终点的横向磁化率，不需要在所有中间点限制 $hM(h)$ 为同一个值。

先固定这样的 $H,h_0$，回到有限图。在这段闭区间，充分大体积使 $u^2/3\le M\le2u$ 且 $h/M\le 2u^{56/3}L^{-10}$。只需在两个端点取极限。选
$$
             t=M u^8 L^{-3},\qquad
                p=\frac h{t}\le2 u^{32/3} L^{-7}.
$$
有 $h\le p\le1/2$，$t\le M$、$p\ell^2\le M^4$。对整段证明
$$
           B\le C L^{-3}(u^8+u^4 A)+o_V(1).                         \tag{6}
$$

当 $M\le u^{4/3}$ 时用 (3)。第一项为 $u^8 L^{-3}$。第二项至多
$$
               C u^{40/3}M^{-8/3}L^{-7}\le C u^8 L^{-7}.
$$
其后两项分别至多 $C u^8 L^{-7/2}$ 和 $C u^8 L^{-27/8}$。当 $M\ge u^{4/3}$ 时用 (4)，置 $r=u^4 L^{-4}$。此时 $\sqrt p\le r\le c_0 M^2/\ell$ 且 $\sqrt p\le c_0 M^3/\ell$、$t\ell\le M^3$。用 $M\le2u$ 及 (5) 对有限图的放宽，有
$$
 \begin{aligned}
       A r\ell&\le C A u^4 L^{-3},&
          M^2 p/r&\le C u^{26/3} L^{-3},\\
       h/(M r^2)&\le C u^{32/3} L^{-2},&
         \ell^4(p/M^2+h/M^9)&\le C u^8 L^{-3}.
 \end{aligned}
$$
这证得 (6)。

## 积分

对有限图，按协方差 Cauchy 与纵横比较，
$$
           h|A'(h)|\le N\sqrt{B},\qquad
      h\left|\frac d{dh}\sqrt{u^4+A(h)}\right|
                  \le C u^2 L^{-3/2}+o_V(1).
$$
右边的 $u$ 始终由无限体积终点给定。先积分再取体积无穷，因 $\log(H/h_0)\le C L$，得到
$$
             \sqrt2\,u^2\le \sqrt{5/4}\,u^2+C u^2 L^{-1/2}.
$$
这里下端用 $A(h_0)\le M(h_0)^2=u^4/4$。这在小 $u$ 时矛盾。因此 (5) 不成立。若 $H$ 不小于 $u^{56/3}$ 则 (1) 直接成立，否则 $L\le C\log(2/H)$。合并即得 (1)。
