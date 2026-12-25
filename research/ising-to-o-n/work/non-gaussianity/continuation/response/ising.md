# 任意分量的有号大场与双层临界窗口

**研究推导，待复核。** 固定整数 $N\ge3$。本页从 Ising 的两副本思路出发，改用[双层极点](../../../dimer-hit/crossover.md)作为四阶亏损的探针。对一般 $N$ 得到主磁倾斜下的全部分量估计，允许把两个副本的所有内部轴同时耦合。空间上在任何固定有限分块得临界窗口的确切主项，并在原来的逐点耦合上得带有全部非主模行列式的下界。后者尚缺匹配的上界，也未证明排除高斯性所需的压力控制。

## 单层与实场

设 $Y_i$ 为零场有限铁磁球面图上自旋乘逐点正常数，$i$ 在任一观测窗内，写
$$
 K_{ij}=\mathbb E Y_i^1Y_j^1,\qquad K v=v,\qquad v_i>0,\qquad
 \|v\|_2=1,\qquad \|K\|_{\rm op}=1.
$$
取 $M=\sum_i v_iY_i$，$d=1-\mathbb E(M^1)^4/3$，$\eta=d^{1/4}$。这几项约定也适用于固定观测窗的热力学极限。向量场 $b$ 的读数记为 $A_b=\sum_i b_i\cdot Y_i$，置
$$
 p(b)=\log\mathbb E e^{A_b},\qquad
 K[b]=\sum_{ij}K_{ij}b_i\cdot b_j,\qquad
 L(b)=\max_i |b_i|/v_i .
$$
实场 $t v e_1$ 下的累积量写 $\kappa_t$。以下常数 $C$ 可取纯数。任意 $t\in\mathbb R$、$L(b_j)\le1$、$m\ge4$ 有
$$
 \boxed{\quad
  |\kappa_t(A_{b_1},\ldots,A_{b_m})|
      \le m! (C\eta)^m .
 \quad}                                                            \tag{1}
$$
特别地，沿 $d\to0$，对有界 $L(b)$ 以及 $|t|\le C_0/\eta$，
$$
 p(tve_1+b)-p(tve_1)
   = t\sum_i v_i b_i^1+\tfrac12 K[b]+O_{C_0,L(b)}(\eta).             \tag{2}
$$
这里第一轴只是记号，允许随图改变。更一般地，对 $t=o(\eta^{-2})$，减去真实均值后的任意有限组此类读数，在协方差收敛的子列上仍有零场高斯极限。另有一条**全实轴**的估计。假如 $b_i$ 共用一根正交空轴，则
$$
 \boxed{\quad p(b)\le \tfrac12 K[b]+ C d L(b)^4 .\quad}             \tag{3}
$$
式 (3) 允许 $L(b)$ 远大于 $\eta^{-1}$，也允许系数变号。

### 锥内矩阵与复变量

沿用[两枚磁读数](../../skew/triple.md#两枚磁读数)中 Helton–Vinnikov 定理的用法。记 $Y_i^\perp$ 为第一轴外的各分量，取
$$
 W=\sum_i(-\mathrm i r_iY_i^1+c_i\cdot Y_i^\perp),\qquad
              |r_i|+|c_i|\le v_i
$$
且 $r_i,c_i$ 为实。由[实铁磁图](../../../continuity/cone-source.md#实铁磁图)，$\mathbb E\exp(-\mathrm i x M^1+yW)$ 有实系数多项式在紧集上一致逼近，在 $\operatorname{Im}x>|\operatorname{Im}y|$ 内无零点。窗外零系数可先在主窗加入处处正的小尾，再取极限。无限体积时按观测窗取对角逼近。每个非平凡逼近因而可写成
$$
                P(x,y)=a\det(H+xI+yB),\qquad
                \|B\|_{\rm op}\le1 ,
$$
$H,B$ 实对称，略去起初原点为零的逼近。令 $D_t=(H+\mathrm i t I)^{-1}$，有
$$
 \|D_t\|_{S_4}^4
  =\sum_{j}(\lambda_j(H)^2+t^2)^{-2}
    \le\operatorname{tr}H^{-4}\ \longrightarrow\ d/2 .
$$
最后一步是对数在 $x$ 方向的四阶导数。对 $m\ge4$，
$$
 \left|[y^m]\log P(\mathrm i t,y)\right|
   =\frac1m|\operatorname{tr}(D_tB)^m|
   \le\frac1m\|D_t\|_{S_4}^m .
$$
取极限得到 $W$ 重复 $m$ 次的估计。用实极化把各 $W$ 分开，代价至多 $m^m/m!$，再将实读数分成纵横两项并乘回相位，至多再付 $2^m$，即得 (1)。这里每一方向单独使用一对矩阵，不要求不同方向的表示相容。

沿第一轴求导就是再放入一枚 $M^1$。三阶累积量零场为零，故三阶有界于 $C|t|d$，二阶与零场之差有界于 $Ct^2d$，一阶与线性预报之差有界于 $C|t|^3d$。其余项在 $C\eta L(b)<1/2$ 时由 (1) 求和。这也证明了对数泰勒级数在所用范围内收敛到相应值，先在原点邻域取对数，再把级数的指数解析延拓即可。由此得 (2) 及较大场下中心化后的结论。

对 (3)，旋转使空轴为第一轴，令 $W=A_b/L(b)$，略去 $b=0$。在 $x=0$ 取 $T=H^{-1}B$。任意复数 $z$ 满足
$$
 \log|1+z|\le
 \operatorname{Re}(z-z^2/2+z^3/3)+C |z|^4 ,
$$
由 $|z|\le1/2$ 的泰勒余项及其余处的粗界即得。逐个用于 $yT$ 的特征值，四次和至多 $|y|^4\operatorname{tr}H^{-4}$。确实在酉三角化后，对角元绝对值四次和受矩阵的 Schatten 四范数四次方控制，取对角可写成酉共轭平均。前三次为 $\log(P(0,y)/P(0,0))$ 的泰勒项。取极限，奇次消失，取 $y=L(b)$ 即得 (3)。只在原点控制四阶而不处理较远的零点，不能直接把对数的幂级数用到这里。

### 保留任一分量的空间谱隙

再假设 $K|_{v^\perp}\preceq(1-\gamma) I$，$\gamma>0$。不论实场 $b$ 是否有空轴，均有
$$
 2p(b)\le \|b\|_2^2-\frac{\gamma}{N}\|(I-vv^{\mathsf T})b\|_2^2
                              +C d L(b)^4 .                          \tag{4}
$$
这里投影仅作用空间指标。选一分量 $r$ 使其正交部分平方范数最大。固定该轴全部自旋坐标，余下为半径已知的铁磁球面图。把各点余场转到同一正向只增大条件配分。可把所有边和线性场展开，用各点球面偶矩的配对式，开链端的内积至多为两模之积，闭圈的权不变。固定轴上的场因子为正，故此比较可积分。于是 $p(b)$ 至多为二维场 $(b_i^r,\sqrt{|b_i|^2-(b_i^r)^2})$ 的压力。因 $N\ge3$ 可用 (3)，第一坐标给出所需谱隙，第二坐标只用 $\|K\|\le1$。正交方向全部旋到同一方向的粗比较若连所选分量一同转动，会丢失这项。

## 固定空间分块的双层窗口

令 $d\to0$，$\gamma$ 一致为正。将观测窗分成固定个数 $k$ 的不交块 $B$，各块的 $\sum_{i\in B}v_i^2$ 一致下界为 $\rho>0$。$P$ 是正交投影到 $v1_B$ 张成的子空间，$\theta_1=1,\theta_2,\ldots,\theta_k$ 为 $PKP$ 在其上的特征值。给两份独立副本加耦合
$$
 W_P=\sum_{ij}P_{ij}Y_i\cdot Y'_j,\qquad
 Z_P(q)=\mathbb E e^{q W_P}.
$$
这仍是铁磁耦合，按块用 $v_i v_j/\sum_{a\in B}v_a^2$ 连边。每块内所有分量同强度。

按[重叠极点下界](../../../loop/overlap.md)及实锥的一元限制，写
$$
 \mathbb E e^{t M^1}=\prod_j(1+p_j t^2/2),\qquad
          \sum_j p_j=1,\qquad \sum_j p_j^2=d .
$$
这里 $p_j$ 由正数递减排列，不足补零。有限窗口读数有界，配分是至多一阶的偶整函数，零点均在虚轴，故按相反根成对的 Hadamard 分解没有额外二次指数。取子列使每个 $p_j/\sqrt d\to a_j$，令
$$
 {\cal L}(u)=\exp\left(-\tfrac18(1-\textstyle\sum_j a_j^2)|u|^4\right)
       \prod_j(1+a_j|u|^2/2)e^{-a_j|u|^2/2},\qquad
 {\cal I}(s)=(2\pi)^{-N/2}\int_{\mathbb R^N}
              e^{s|u|^2}{\cal L}(u)^2\,du .
$$
则存在绝对常数 $s_0>0$，对任意固定 $|s|<s_0$ 有
$$
 \boxed{\quad
 \eta^N Z_P(1+s\eta^2)=
 {\cal I}(s)\prod_{j=2}^k(1-\theta_j^2)^{-N/2}+o(1) .
 \quad}                                                             \tag{5}
$$
阈值 $s_0$ 可与块数及其质量无关，误差不作此要求。在 $q=1$ 的加权律下
$$
   (\eta M,\eta M',\eta^2 W_P)\ \Longrightarrow\
          (u,u,|u|^2),\qquad u\ \text{有密度}\
                 {\cal L}(u)^2\big/\int{\cal L}^2 .                  \tag{6}
$$

### 两种衰减一起使用

先记 $a_i=|b_i|$。逐点对齐及正场单腿交错给
$$
 p(b)\le p(ae_1)\le \tfrac12 a^{\mathsf T}Ka,\qquad
 E(a)=\tfrac12 a^{\mathsf T}Ka-p(ae_1)\ \text{逐坐标非减}\quad(a\ge0).
$$
后一条只用 $\langle Y_i^1\rangle_{ae_1}\le(Ka)_i$，即[单腿分式](../../larger/ward.md#横向平方和的微分)在 $t=1$ 时把分母降为一。对 $t\ge0$，由 $x-\log(1+x)\ge x^2/(2(1+x))$ 及 $p_j\le\eta^2$ 得
$$
 E(tv)\ge \frac{\eta^4t^4}{8(1+\eta^2 t^2/2)}.                      \tag{7}
$$
同一乘积给出 $\exp[-E(|u|v/\eta)]\to{\cal L}(u)$，局部一致。先截前 $J$ 项，余项在二次项后的误差由 $C|u|^6/\sqrt J$ 控制，用了 $\sum_j (p_j/\eta^2)^2=1$。

取 $PKP$ 的实标准正交特征基 $b_1=v,b_2,\ldots,b_k$，令
$$
 x=(\xi,\zeta_2,\ldots,\zeta_k)\in(\mathbb R^N)^k,\qquad
 \zeta=(\zeta_2,\ldots,\zeta_k),\quad T=|x|,\quad
 b=\sqrt q\left(v\xi+\sum_{j=2}^k b_j\zeta_j\right).
$$
此时 $L(b)\le\sqrt{q/\rho}\,T$。设 $F=-T^2+2p(b)$，$q=1+s\eta^2$。由 (4)，
$$
             F\le s\eta^2 T^2-c|\zeta|^2+C_\rho\eta^4T^4 .          \tag{8}
$$
又有绝对常数 $c_0>0$ 使对充分小的 $\eta$，
$$
             F\le C-c_0\eta^2 T^2 \qquad(|s|<s_0).                  \tag{9}
$$
确实 $a_i/v_i$ 在每块为常数。若各块均至少 $\sqrt q T/2$，则从 $s\eta^2T^2$ 扣除 $2E(\sqrt q T v/2)$，由 (7) 在 $\eta T\ge1$ 时可扣去绝对常数乘 $\eta^2T^2$。否则
$\|a-\sqrt q T v\|^2\ge \rho q T^2/4$。因 $a\ge0$ 且 $\|a\|=\sqrt q T$，其垂直于 $v$ 的部分平方范数至少为上述距离平方的一半。故二次项本身已可扣除 $\gamma\rho q T^2/8$，这对固定分块足够。

在 (8) 中若 $|\zeta|\ge C_1(1+\eta^2T^2)$，取足够大的固定 $C_1$ 即得 $F\le-c'|\zeta|^2$。与 (9) 平均即可。反之 (9) 本身还可支付 $c'|\zeta|$。于是换元 $u=\eta\xi$ 后总有
$$
              e^F\le C'\exp(-c'|u|^2-c'|\zeta|),                    \tag{10}
$$
其中常数可依赖分块及谱隙。单有 (9) 会给 $k-1$ 枚非主模各付出 $\eta^{-N}$ 的代价。

### 高斯积分

写 $X_j=\sum_i b_{j,i}Y_i$，$X_1=M$，把 $X_j$ 拼成 $X$，副本同理。平方完成给
$$
 \eta^N Z_P(q)=\pi^{-Nk/2}\int du\,d\zeta\ e^F\
        \mathbb E_b^{\otimes2}\exp[-q|X-X'|^2/4] .                    \tag{11}
$$
$\mathbb E_b$ 为实场 $b$ 的倾斜。再取子列使各 $\theta_j\to\theta_j^*$。对固定 $u,\zeta$，把 $\sqrt q v\xi$ 看成主场，余项为有界 $L$ 的场，由 (2) 有
$$
 e^F\to e^{s|u|^2}{\cal L}(u)^2
                \exp\left[-\sum_{j\ge2}(1-\theta_j^*)|\zeta_j|^2\right].
$$
在 $\mathbb E_b$ 下，
$$
          X-(\sqrt q\,\xi,\sqrt q\,\theta_2\zeta_2,\ldots,
                 \sqrt q\,\theta_k\zeta_k)
$$
由 (2) 对再加有界场的差分趋于独立高斯，逐分量方差为 $\theta_j^*$。于是 (11) 中期望趋于 $\prod_j(1+\theta_j^*)^{-N/2}$。由 (10) 支配收敛，对 $\zeta$ 作高斯积分即得 (5)，结果对所有特征值子列相同形式。加入 $(\eta M,\eta M',\eta^2W_P)$ 的有界连续测试可逐点再乘以测试在 $(u,u,|u|^2)$ 之值，给出 (6)。

## 三维临界图上的逐点耦合

使用[偶周期磁化率阈值、态、场单位与 W](../README.md#阈值态与单位)。以下给出 **W 的必要条件**，不假定磁化率阈值等于自发磁化起点。取任一列满足
$$
       X_r/X_R\le C(r/R)^\alpha\qquad(1\le r\le R),\quad \alpha>0,
                                                                    \tag{12}
$$
例如 [向上纪录](../entropy.md) 可取 $\alpha=1$。取子列使归一场及矩有极限，记 $D=[0,1)^3$、$D_R=R D\cap\mathbb Z^3$。对 $i,j\in D_R$ 置
$$
 C_{ij}=\nu(s_i^1 s_j^1),\qquad h_i=\sum_{j\in D_R} C_{ij},\qquad
 H=\sum_{i\in D_R}h_i,\qquad
 Y_i=s_i/\sqrt{h_i},\qquad v_i=\sqrt{h_i/H}.
$$
因此 $K_{ij}=C_{ij}/\sqrt{h_i h_j}$，$Kv=v$，$K$ 与行随机矩阵相似，$M=\sum_{D_R} s_i/\sqrt H$ 就是单分量方差归一的盒磁化。取真实的逐点双层耦合
$$
              W_I=\sum_{i\in D_R}\frac{s_i\cdot s_i'}{h_i}.
$$
读数 $h_i$ 由零场二点给定。引入极限场第一分量在 $D$ 的二点核 $c(x,y)$，令
$$
 h(x)=\int_D c(x,y)\,dy,\qquad
 T(x,y)=\frac{c(x,y)}{\sqrt{h(x)h(y)}}.
$$
$T$ 是 $L^2(D)$ 上的紧正算子，特征值 $1=\lambda_1>\lambda_2\ge\cdots\ge0$。在 W 下，$d\to0$，再取前述 $a_j$ 子列，有
$$
 \boxed{\quad
 \liminf_R d^{N/4}\,
        \nu^{\otimes2}\exp[(1+s\sqrt d)W_I]
     \ \ge\ {\cal I}(s)\prod_{j\ge2}(1-\lambda_j^2)^{-N/2}
          \qquad (|s|<s_0).
 \quad}                                                             \tag{13}
$$
右边在 $T$ 不是 Hilbert–Schmidt 算子时按正无穷理解。即使没有二点平方尾部条件，也有这个版本。对离散盒取固定二进分块，改用
$$
 W_P=\sum_{B}
       \frac{(\sum_{i\in B}s_i)\cdot(\sum_{i\in B}s'_i)}
                                {\sum_{i\in B}h_i}
$$
就有 (5)、(6) 的等式结论。

### 从连续二点到分块谱隙

离散二点测度在场单位下是
$\sum_{i,j} C_{ij}\delta_{(i/R,j/R)}/(R^3\mathcal X_R)$，其中 $\mathcal X_R=NX_R/2$。在有界区域，(12) 控制相对宽度 $\delta$ 的对角带质量为 $O(\delta^\alpha)$，对角带外的极限按[重构与离开对角的解析性](../README.md#必须再证什么)有解析密度。二点非负且位移单位盒质量为 $1/N$，故密度非恒零，解析性给出几乎处处严格为正。各固定分块的二点质量遂收敛。盒磁化的四阶矩也可用平滑测试逼近。确实 $h_i\le C\mathcal X_R$，相对体积趋零的边界层在场单位下二阶矩趋零，四阶矩由非负窗的 Lee–Yang 上界控制，有号误差按绝对值窗控制。于是 $H/(R^3\mathcal X_R)\to\int_{D^2}c>0$ 且 W 给 $d\to0$。

$h$ 有正底，因为对每个 $x\in D$，$D-x$ 包含边长 $1/2$ 的某个坐标卦限小盒，而位移密度在每个这样的小盒积分为正。上界来自位移测度局部有限。截去对角带后核有界，带内核由 Schur 界给算子范数 $O(\delta^\alpha)$，故 $T$ 紧。它的正半定性由二点协方差得到。记 $w=\sqrt h$，则 $Tw=w$，且
$$
 \langle wf,(I-T)wf\rangle
    =\tfrac12\int_{D^2}c(x,y)|f(x)-f(y)|^2\,dx\,dy.
$$
故特征值一是单的，谱隙严格正。

固定分块 $B$ 质量 $\sum_{i\in B}v_i^2$ 收敛到 $\int_B h/\int_D h>0$。在各块标准化的 $v1_B$ 基上，$PKP$ 的矩阵元为
$$
 \frac{\sum_{i\in B,j\in B'} C_{ij}}
      {\sqrt{(\sum_{i\in B} h_i)(\sum_{j\in B'} h_j)}} ,
$$
逐项收敛到 $T$ 在标准化的 $w1_B$ 基上的压缩。因此压缩有一致谱隙。这足以用于 (5)，因为 (4) 所保留的坐标与 (9) 的模长向量都在 $P$ 的像内，余下各处只用 $\|K\|\le1$。无需从分块谱隙推回离散全空间谱隙。

### 取尽分块

对任意正半定实矩阵 $A\preceq I$ 和 $q\ge0$，两份独立副本的指数展开逐次给
$$
 Z_A(q)\le Z_I(q).
$$
确实把全部 $Y_i$ 拼成一根向量，$m$ 阶矩张量记为 $U_m$，第 $m$ 项除去 $q^m/m!$ 即
$\langle U_m,(A\otimes I_N)^{\otimes m}U_m\rangle$，至多为 $\|U_m\|^2$。令 $A=P$。连续端的二进分块子空间递增稠密，因为 $w$ 有正的上下界。按极小极大原理每一序号的压缩特征值单调趋于全算子特征值。先对固定分块用 (5)，再取尽分块即得 (13)。

**缺口。** (13) 是沿 W 候选列从单层亏损推出的下界，不能倒过来用作亏损的正底。若在 (12) 的某列证明 $Z_I(1)$ 有界，就能排除 W。若 $T$ 不是 Hilbert–Schmidt，只需 $Z_I(1)=O(d^{-N/4})$ 也能排除该候选。这里的压缩比较方向相反，(10) 的常数还依赖每块的最小质量，未给出逐点耦合的上界。Ising 的相交概率论证在原图就取得四阶亏损，连续球面缺少的仍是原图控制。
