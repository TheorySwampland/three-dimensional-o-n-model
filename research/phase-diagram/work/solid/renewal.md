# 在当前余图重抽根闭迹的删点过程

研究推导，待复核。三维最近邻零场 XY。这里用[根闭迹损耗](../erosion/price.md#有限图与单点行和)构造一个逐步更新的点集。目标是压低真实自由立方盒的点积和，同时控制**每个指定位置**被影响的概率和所有小块内的点数，供[近乎保留原二点的降键](contrast.md)使用。

[Graham，定理 1 及第 3 节](https://hexagonmath.org/pdf/2612.03136v1#page=2)的锐性定理假设 $d\ge5$，使用整格平方泡图的数值上界。这里保留截断泡图的实际大小。下面的二点降低在有限图内成立，不用对三维整格平方泡图假定可和。

## 每步的平均损耗

任意有限零场铁磁 XY 图，点数 $V$，原点积矩阵 $G$。从 $S_0=\varnothing$ 开始。在第 $k$ 步给定当前删点集 $S_k$，在原来的全部点上均匀取根 $j$。若 $j\in S_k$ 则不动。否则，在**当前诱导余图**上按[双副本的根闭迹](../../../ising-to-o-n/work/xy-threshold/closed.md#闭迹测度)在 $j$ 取一条零场闭迹，把其访问的点集加到 $S_k$ 中，得到 $S_{k+1}$。余图点积矩阵写作 $G_k$，删掉的行列全部置零。记 $U_k=\sum_{x,y}(G_k)_{xy}$。则 $n\ge1$ 时
$$
 \boxed{\qquad
       \mathbb E U_n\le \frac{1}{U_0^{-1}+n/(2V^2)},\qquad
       \Pr(v\in S_n)\le \frac nV\sum_j G(j,v)^2 .
       \qquad}                                                     \tag{1}
$$

事实上[固定根损耗 (2)](../erosion/price.md#有限图与单点行和)同时给出
$$
 \begin{aligned}
   \mathbb E[U_k-U_{k+1}\mid S_k]
      &\ge\frac1{2V}\sum_j\Big(\sum_v(G_k)_{jv}\Big)^2
                               \ge \frac{U_k^2}{2V^2},\\
   \Pr(v\in S_{k+1}\setminus S_k\mid S_k)
      &=\frac1V\sum_j (G_k)_{jv}^2 .
 \end{aligned}
$$
第一行取期望用 Jensen，得到 $u_k=\mathbb E U_k$ 满足 $u_{k+1}\le u_k-u_k^2/(2V^2)$，对正值取倒数相减即可。第二行用 Ginibre 去掉删点，再相加。根若已删除，两行中该根的贡献都为零。

## 局部尾界

取边长至多 $C_0 R$ 的三维格子自由盒。记全格轴值 $g(r)=G_\beta(0,r e_1)$，全格截断平方和
$$
                   B_l=\sum_{z\in Q_l}G_\beta(0,z)^2 .
$$
$0<\beta\le\beta_c$，固定 $1<p<3/2$ 使 $g(l)\le C(1+l)^{-p}$，由[严格幂次](../xy/endpoint.md#结论)及 Ginibre 可取。写 $b=n B_{\lceil C_0 R\rceil}/V$。对任意边长至多 $l$ 的格子立方块 $T$，$l\ge1$，有
$$
     \boxed{\quad
     \Pr\left\{|S_n\cap T|> C b |T|+u l^{3-p}\right\}
                     \le e^{-c u}\qquad(u\ge0).
           \quad}                                                   \tag{2}
$$
允许与原盒取交。对 $t=c l^{p-3}$ 取 $c$ 充分小，则 $4t^2 |T|B_{\lceil l\rceil}\le1/2$。在当前余图按[保留根的指数矩 (3)](../erosion/window.md#一个保留根的指数矩)，
$$
    \mathbb E\left[e^{t|(S_{k+1}\setminus S_k)\cap T|}\mid S_k\right]
       \le 1+\frac{Ct}V \sum_j\sum_{v\in T}(G_k)_{jv}^2
       \le \exp\left(\frac{Ct}V B_{\lceil C_0 R\rceil}|T|\right).
$$
迭代后用 Markov 得 (2)。特别地，以趋于一的概率，对任意中心和 $1\le l\le C_0R$ 同时有
$$
        |S_n\cap T|\le C(b l^3+l^{3-p}\log R).                     \tag{3}
$$
对相交的整点块作多项式次并集界即可。$n$ 可任取预定正整数，没有把不同步的闭迹当成独立样本。

## 取尺度和根数

以下假设 $\beta_\chi<\beta\le\beta_c$。固定充分小的 $\eta>0$，可取一组有严格正下密度的整数 $k$，使 $R=2^k$ 满足
$$
     g(r)\le C (R/r)^{3/2+\eta}g(R)\quad (1\le r\le R),\qquad
                         g(R)\le C g(4R).                          \tag{4}
$$
事实上[倒数和 (2)](../../../ising-to-o-n/work/infrared/inverse.md#结论)给 $g(2^k)\ge c 2^{-3k/2}$。序列 $\log_2(2^{(3/2+\eta)k}g(2^k))$ 至少以 $\eta k-O(1)$ 增长，单步向上的增量不超过 $3/2+\eta$，故从开头算的纪录指标有正下密度。这给第一式，二进之间用不增性。前 $k$ 步中 $\log_2(g(2^j)/g(2^{j+2}))$ 之和至多 $3k+O(1)$，故在第二式取足够大的常数，只须再去掉小于上述下密度一半的上密度。

取 $\Lambda=Q_{AR}$，$A$ 为充分大的固定整数，$V=|\Lambda|$。令 $I=Q_{R/16}$，$I'=R e_1+I$，考察 $x\in I,y\in I'$。记 $g=g(R)$。在这些尺度，
$$
 \begin{aligned}
   c g\le G_\Lambda(x,y)&\le Cg,\\
   X:=\sum_{z\in Q_{2AR}}G_\beta(0,z)&\le C_A R^3g,\qquad
   B_{2AR}\le C_{A,\eta} R^{3+2\eta}g^2 .
 \end{aligned}                                                       \tag{5}
$$
全格上下界用[位置比较](../../../ising-to-o-n/work/infrared/scale.md)及 (4)。截去盒外时，普通链[触面损失](../xy/inside.md#带根闭迹与内部二荷)至多 $6g(\lfloor AR/2\rfloor)$，由[尺度下降 (6)](../../../ising-to-o-n/work/continuity/prediction.md#逐点的尺度比较)取 $A$ 大后至多 $g(4R)/2$。两项和式直接用 (4) 分壳，此处取 $\eta<1/2$。

给定常数 $C_1\ge1$，取 $n=\lceil C_1/g\rceil$，记 $S=S_n$。由 (1)、(5)，
$$
   \mathbb E\frac{U_n}{V^2}\le 2g/C_1,\qquad
   \sup_v\Pr(v\in S)\le b\le C R^{-p+2\eta} ,                     \tag{6}
$$
其中 $b=n B_{2AR}/V$。另有 (3) 的同时界。$C_1$ 在选尺度常数和盒宽倍数之后确定。

## 将接触键恢复一部分

记 $D$ 为与 $S$ 接触的全部无向最近邻键，$G^{(s)}$ 为把 $D$ 上强度统一取成 $0\le s\le\beta$、其它键保持 $\beta$ 所得的盒内点积。取
$$
          s_0= R^{p-3/2-3\eta}.
$$
有
$$
   \boxed{\qquad
       \mathbb E\,\frac1{|I|\,|I'|}\sum_{x\in I,y\in I'} G^{(s_0)}(x,y)
                        \le C_A g/C_1+o(g).
             \qquad}                                                \tag{7}
$$
在 $s=0$，两窗不交，故这部分直接由 (6) 第一项控制。即使端点属于 $S$，它在 $G^{(0)}$ 的非对角行也为零。

对 $v\in S$，向 $v$ 外走第一步的[单点不等式](../../../ising-to-o-n/work/infrared/scale.md#首次越界与临界下界)给
$$
                  \sum_x G^{(s)}(v,x)\le 1+3s X .
$$
任一其它点行和至多为 $X$。对 $D$ 的每一条键，普通[四点配对上界](../../../ising-to-o-n/work/infrared/sharpness/bubble.md#闭迹损耗)给该键对两窗二点和的导数至多 $(1+3sX)X$。积分后平均，以 $\mathbb E |D|\le 6bV$ 及 (5) 得
$$
   \frac{\mathbb E |D|}{|I|\,|I'|}
        (s_0 X+\tfrac32 s_0^2 X^2)
                \le C g\, b(s_0+s_0^2R^3 g)=o(g).
$$
最后 $b s_0^2 R^3g\le C R^{-4\eta}$。故 (7) 成立。这里给出多项式的正下界，没有将 $s_0$ 换成一个与尺度无关的正数。
