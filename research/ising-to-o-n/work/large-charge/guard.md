# 保留强场带得到无对数损失的逐点下界

三维最近邻铁磁 XY 取 $\beta=\beta_\chi$。令 $T=\mathcal T_R=\max_{1\le r\le R}\mathcal T_r$，原柱为 $[0,2R+2]\times B_R$，$B_R=[-4R,4R]^2$，侧面自由，两端全固定为 $0,\varphi$。在全格自由穷竭和齐次纵场 $h>0$ 下写
$$
 K_h(x)=\langle\sin\theta_0\sin\theta_x\rangle_h,\quad
 M(h)=\langle\cos\theta_0\rangle_h,\quad
 \chi_h=\sum_x K_h(x)=M(h)/h,\qquad
 V_h(t)=h^2\sum_x K_h(x)(1-\cos(t x_1)).
$$
以下 $|x|$ 是最大模，$e_1$ 沿时间方向。置 $A=T/R^3$，$H_*=\sqrt T/R^2$。

## 结果

固定 $C_0\ge1$。存在只依赖模型和 $C_0$ 的 $\epsilon,c,C>0$。对每个充分大的纪录半径，只要下列任一个条件成立，
$$
      hM(h)\le C_0 A \qquad\text{或}\qquad V_h(1/R)\le\epsilon A,          \tag{1}
$$
就对所有整数 $n\ge1$ 同时有
$$
 \boxed{\qquad K_h(n e_1)\ge c R^{-2} e^{-C n/R} .\qquad}               \tag{2}
$$
还可在同一场上保留一整段质量，
$$
 \boxed{\qquad
 \sum_{n\le |x|\le C R\exp(Cn/R)} K_h(x)\ \ge\ c R e^{-C n/R}.
 \qquad}                                                             \tag{3}
$$
第二种情形尤其适用于 $R\rho(h)\le\epsilon T$，其中 $\rho(h)=\tfrac12 h^2\sum_x x_1^2 K_h(x)$，因为 $V_h(1/R)\le\rho(h)/R^2$。

在 $hM(h)=A$，即使 $\chi_h/R$ 很大，(2) 同时去掉了[有限横向支撑 (1)](aperture.md)中的 $(\chi_h/R)^{-1/4}$ 和指数中的 $\sqrt{(n/R)\log(2R)}$。关键是保留强带，给新增的纵场安排一段恒定角度。强带与新增场间的短距离对因角差为零而消失。远过带宽的项按整个环带的曲率估计。剩下的短距离项只有齐次场对，可用横向有限支撑的反射正性比较。

## 自由柱和有限辅助带

先列出用到的上界。对整数 $p\ge R$，
$$
                  \mathcal T_p\le C(p/R) T.                           \tag{4}
$$
确实，记 $s_l$ 是长度 $l$ 的固定端自由柱曲率除以面积后的无限横宽极限。[平板串联](slab.md)给 $1/s_l$ 超可加，且每个有限截面的面密度不超过 $s_l$。长度 $2R+2$ 时将底面按半径 $\lfloor R/16\rfloor$ 分片，用[六面比较与次可加性](rim.md)，每片至多 $6T$，故 $s_{2R+2}\le C T/R^2$。取 $\lfloor(2p+2)/(2R+2)\rfloor$ 段串联，得 $s_{2p+2}\le C T/(pR)$，乘以 $(8p+1)^2$ 即得 (4)。

固定 $a=1+n/R$，令
$$
 N=\lceil32aR\rceil,\quad w=\lceil e^{K'a} R\rceil,\quad P=(8w+1)^2,
 \qquad z=bN/R,\qquad H=e^{Ka}H_* .
$$
设 $S_+=[2R,4R]\times B_w$，$S_-=[N-4R,N-2R]\times B_w$。先给定任意充分大的常数 $D$，再依次选 $b,K,K'$ 足够大。[有限宽度的下界 (3)](aperture.md)给出
$$
 \log\frac{Z_{H{\bf1}_{S_+}+H{\bf1}_{S_-}}(z/2,-z/2)}
               {Z_{H{\bf1}_{S_+}+H{\bf1}_{S_-}}(0,0)}
       \ \ge\ D P N A .                                               \tag{5}
$$
分子里的参数是虚角的实系数，场因子为 $\exp(H\cos(\theta-\mathrm i v))$。共同平移两个参数不改变配分。式 (5) 是自由侧壁的有限图估计，其中只用到 $A=T/R^3$，没有另用待比较的正场 $h$。$K'$ 在此后仍可增大，并取到 $w\ge N$。其依据是同一原截面的 $q\gtrsim T,\ E_q(R)\lesssim q/R$，在长度 $N$ 处保留此荷，平铺后把硬端替换成两个强带。替换的边缘损失按周长增长。

另有 $h\le C H_*$。在第一种情形，由[单点判据 (5)](site.md)，解 $h_0M(h_0)=A$ 有 $\chi_{h_0}\ge cR$，从而 $h_0\le C H_*$。$M$ 非减，故 $h\le C_0 h_0$。在第二种情形，由[单频比较 (1)](frequency.md)，取 $\epsilon$ 小于该式的下界常数即可。

## 给新增场安排恒定角度

令 $d_\pm(x)=\operatorname{dist}_\infty(x,S_\pm)$，置
$$
 p(d)=\min\{1,(2-8d/N)_+\},\qquad
 f(x)=\tfrac12[p(d_+(x))-p(d_-(x))].
$$
两支撑分离，$f$ 在距各带 $N/8$ 以内恒为相应的 $\pm1/2$，在两带 $N/4$ 邻域之外为零。$|\operatorname{supp}f|\le C P N$，$zf$ 的 Lipschitz 常数至多 $u=8b/R$，振幅不超过 $z/2$。

将辅助柱补入任意充分大的自由盒，**原来的场 $H$ 不动**，在盒内每点另加 $h$，包括两带本身，角系数取 $zf(x)$。按[纯虚偏移单调性](../lee/potential.md)，(5) 的下界仍成立。同一格点两个标签取相同角，故可用[开路上界 (1)](../lee/screen.md)，得到
$$
 D P N A\le \tfrac12\sum_{x,y} l_x l_y K_l(x,y)
                   [\cosh(z(f(x)-f(y)))-1],
 \quad l_x=h+H{\bf1}_{S_+\cup S_-}(x).                                 \tag{6}
$$
这里 $K_l$ 为有限盒中全部实场对齐时的核。

写 $Q_j=[-j,j]^3$。若一端在 $Q_{40w}$ 之外，则另一端必属 $\operatorname{supp}f\subset Q_{8w}$ 才有贡献。先用 $e^z$ 控制角因子。删去这两组以外的场使横向核逐项增大，剩下的和即两组场的曲率。用[六面比较](rim.md)及 (4)，这部分至多
$$
          6e^z\mathcal T_{8w}\le C e^z(w/R) T\le \tfrac14 D P N A.       \tag{7}
$$
最后一步因 $P N A\ge c(w/R)^2 aT$、$z\le33ba$，只需依 $b,D$ 再增大 $K'$。这在任意外盒上成立，避免了对无限多个远点各付一次虚角代价。

在 $Q_{40w}$ 内以齐次 $h$ 的核上界 $K_l$，再送外盒到全格。此时所有内部求和均为有限和。若至少一个因子为强带场 $H$，角差非零就有 $|x-y|\ge N/8\ge n$。定义
$$
                      S=\sum_{n\le |x|\le 80w} K_h(x).
$$
对每个位移，起点或终点至少有一个在 $\operatorname{supp}f$，故至多 $C P N$ 对。所有 $|x-y|\ge n$ 的项，包括两个普通 $h$ 标签的项，总计至多
$$
                 C P N e^z(H+h)^2 S\le C P N A e^{C a} S/R.            \tag{8}
$$
这里以及下文指数常数可依赖已固定的 $D,b,K,K'$。

## 短距离的横向有限平均

剩余项除以 $P N$ 后至多
$$
 C h^2\sum_{|x|<n}K_h(x)(\cosh(u|x|)-1).                               \tag{9}
$$
本式的前置常数与 $D$ 无关。按达到最大模的坐标分开，再利用立方对称。为保留有限横向范围，取 $W=\{1,\ldots,2n\}^2$，
$$
 d_j=\frac1{|W|}\sum_{y,y'\in W} K_h(j,y-y')
    =\sum_{v\in\mathbb Z^2}K_h(j,v)\prod_{i=1}^2(1-|v_i|/(2n))_+ .
$$
当 $|v|< n$ 时权至少 $1/4$。故 (9) 至多 $C h^2\sum_{|j|< n} d_j(\cosh(uj)-1)$。而 $d_j=\int_{[0,\infty]}e^{-|j|E}\,d\nu(E)$，取 $e^{-0\cdot\infty}=1$。为此在有限自由截面两侧各放半层场，用正半定的归一化时间传递，以 $|W|^{-1/2}\sum_{y\in W}Y_y$ 乘首向量作两端向量。先送时间到无穷，再穷竭截面，取谱参数 $e^{-E}\in[0,1]$ 的弱极限即可，见[同点轴向比较](site.md)。因 $d_j\le\sum_{x_1=j}K_h(x)$，总和至多 $\chi_h$。

将积分分成 $E\ge2u$ 与 $E<2u$。对前者可把 $j$ 延到全轴。当 $u\le1$ 时，
$$
 \begin{aligned}
 \sum_{j\in\mathbb Z}e^{-|j|E}(\cosh(uj)-1)
 &\le C \sum_{j\in\mathbb Z}e^{-|j|E},\\
 \sum_{j\in\mathbb Z}e^{-|j|E}(\cosh(uj)-1)
 &\le C b^2 \sum_{j\in\mathbb Z}e^{-|j|E}(1-\cos(j/R)).
 \end{aligned}
$$
确实，令 $r=e^{-E}$，双曲余弦差和余弦差的加权和各除以未加权和后分别是
$$
 \frac{2r(\cosh u-1)}{(1-r)^2-2r(\cosh u-1)},\qquad
 \frac{2r(1-\cos(1/R))}{(1-r)^2+2r(1-\cos(1/R))}.
$$
用 $E\ge2u$、$b\ge1$ 即得，常数绝对。于是快谱对 (9) 的贡献在第一种情形至多 $C C_0 A$，在第二种情形至多 $C b^2 \epsilon A$。先选 $D$ 使第一项至多 $D A/4$，定好 $b$ 后再取 $\epsilon$ 使第二项也至多 $D A/4$。$R$ 的起点可依赖这些常数。

对慢谱，将非负的 $j<n$ 移到 $j+n$，得
$$
 h^2\sum_{|j|< n}d_j^{<}(\cosh(uj)-1)
 \le 2 h^2 e^{3un}\sum_{j=n}^{2n-1}d_j
 \le C e^{C a} (A/R) S .                                              \tag{10}
$$
最后一步只用 $h^2\le C A/R$ 及三角权的有限支撑。此处若直接用无限横向行和，移过去的点可能超出 (8) 的范围。

把 (7)–(10) 代入 (6) 得 $S\ge c R e^{-C a}$，即 (3)。反射正性与立方对称给 $K_h(x)\le K_h(n e_1)$ 对所有 $|x|\ge n$ 成立，证明见[单点判据 (4)](site.md)。而 $(160w+1)^3\le C R^3 e^{C a}$，故 (2) 成立。所有辅助尺寸都是先给定原截面 $R$、场 $h$ 和指定点 $n$ 后选取的有限数。取全格极限不改变原自由柱能量，常数不随 $n$ 增长。

## 消去关于场强的先验估计

事实上上文对 $h/H_*$ 引用的两个输入都可省去。将 $h\le C H_*$ 留待最后，在 (8)、(10) 右侧多带一个 $1+(h/H_*)^2$ 即可。先对 $C_0=1$ 取 $n=R$，得
$$
 S\ge cR/[1+(h/H_*)^2].
$$
由立方对称及[单频比较的平均步骤](frequency.md)，
$V_h(1/R)\ge c h^2\sum_{|x|\ge R}K_h(x)$。确实 $V_h(t)$ 在 $0\le t\le\pi$ 非减，可在 $[0,1/R]$ 上平均再用 $1-\sin v/v\ge c$ 于 $|v|\ge1$。于是只要 $V_h(1/R)\le\epsilon A$，就有
$$
 \epsilon\ge c\,\frac{(h/H_*)^2}{1+(h/H_*)^2},
$$
取足够小的固定 $\epsilon$ 即得 $h\le C H_*$。若 $hM(h)\le C_0 A$，改取 $h'=\epsilon h/(2C_0)$，则 $V_{h'}(1/R)\le2h'M(h')\le\epsilon A$，故 $h\le C(C_0) H_*$。将此代回对应的 (8)、(10) 即可。这个证明也重新得出单频下界 $R^3V_h(1/R)\ge c\min(T,h^2 R^4)$。

## 对临界问题的含义

令 $L=(hM(h))^{-1/3}$，$h_0M(h_0)=T/R^3$。沿无界纪录在 $h=h_0$ 有 $L=R/T^{1/3}$，$T\le CR$ 保证 $h_0\to0$、$L\to\infty$。给定 $B>0$，(2) 给
$$
 L^2 K_{h_0}(\lceil B L\log(2L)\rceil e_1)
 \ \ge\ c T^{-2/3}\exp[-C_B T^{-1/3}\log(2L)].                         \tag{11}
$$
另取较弱的场，使 $R/L=\min(T^{1/3},\log(2R))$，仍满足 (1)。若对某 $0<\alpha\le1$、$c_1>0$ 和所有充分小场有
$$
 L^2 K_h(\lceil B L\log(2L)\rceil e_1)
 \le C\exp[-c_1(\log(2L))^\alpha],
$$
则 $\mathcal T_R\le C'(\log(2R))^{3(1-\alpha)}$。确实，取上述较弱场并记 $s=R/L$，则
$c_1(\log(2L))^\alpha\le C+2\log s+C_B\log(2L)/s$。由于 $s\le\log(2R)$，有 $s\le C'(\log(2R))^{1-\alpha}$，对充分大纪录只能是 $s=T^{1/3}$，再对历次纪录取最大值即可。$\alpha=1$ 即[单点判据 (A)](site.md)的充分性。

本页主证明在引用临界纪录荷窗与自然场下的磁化率下界时沿用了 $\beta_\chi$ 的输入。后一输入可以如上消去。比较本身并不排斥有序相中的慢衰减。未能由临界性证明 (11) 左端有足以矛盾的上界，尤其没有把正场下的二阶矩长度直接当成指数衰减长度。
