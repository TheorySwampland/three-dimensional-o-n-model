# 假设温带中的单位流与实际开迹分离

研究推导，待复核。本页把[正偶重边的统一估计](parity.md)、[整条边的奇偶偏差](sign.md#普通双流上的含义)和[温度导数的单位流](../../../ising-to-o-n/work/infrared/sharpness/flow.md)合用。一个假设温带中的单位流必须在同一张无向表上避开实际开迹的邻域，且很多奇重步上两份物理流哪一份取奇重几乎像公平选择。后者只说单边边缘，不要求各边独立。

## 两种路

固定 $[a,b]\subset(\beta_\chi,\beta_c)$。取 $R=2^n$，两端 $x=0,y=4Re_1$。先取充分大的有限自由盒，在均匀耦合 $\beta\in[a,b]$ 上按 $p=x-y$ 选取无向总重数 $k$。条件于 $k$，取均匀定向使净流出量为 $p$。记 $j_e$ 为每条边的条件平均净流，$b_e$ 为该边全部编号方向之积的条件均值。$b_e$ 只在下文第二种条件中出现。

* 按均匀定向作均匀的入出配对，在 $x,y$ 留出首尾端头，产生一条实际的开迹 $P$。另取 $m$ 次这样的条件独立样本，统记为 $P_1,\dots,P_m$。
* 只用给定的 $k$ 和 $j$，从有向非负流 $|j|$ 中去掉循环，再分解成自避路权的和，按此条件分布独立抽一条自避路 $\Gamma$。流在每边按 $j_e$ 的符号定向，总路权为一。于是 $\Pr(e\in\Gamma\mid k)\le |j_e|$。任一种只依赖 $k$ 的分解均可。

从 $\Gamma$ 首次到达 $\partial Q_{2R}$ 前的最后一次 $\partial Q_R$ 出发，取紧接着的 $R$ 步为 $I$。所有步的两端均在两层之间。

## 结论

对几乎每个 $\beta\in[a,b]$，存在下密度至少 $1/2$ 的指标集，使沿这些指标、先送盒极限，再令 $n\to\infty$ 时，以下事件概率趋于一。可取某些随指标趋于无穷的 $m=m_n$ 和 $L=L_n$。

在 $I$ 中至少有 $10^{-5}R/2$ 个不同的边 $e$ 同时满足
$$
 \begin{aligned}
    & k_e\text{ 为奇数},\qquad b_e^2\le R^{-1/2},\\
    & \operatorname{dist}_\infty(e,P_j)>L\qquad(1\le j\le m).
 \end{aligned}                                                       \tag{1}
$$
这里可以将趋于一解释为对所有充分大盒取概率下极限。距离取端点至路径顶点集的最小值。给定总表，若再按物理双流分色，则上述键上第一份流取奇重的条件概率为 $(1+b_e^2)/2$。若 (1) 中另加条件“$e$ 在一次均匀配对开迹上的条件通行概率至多 $\epsilon_n$”，也可取某个 $\epsilon_n\to0$。

## 选择尺度

记 $g(r)=G_\beta(re_1)$，
$$
      d_n=R^{-2}\sum_{z\in Q_R}G_b(z),\qquad
      q_n=1+\limsup_\Lambda\mathbb E_p\sum_{e\in\mathcal A_R}j_e^2/k_e ,
$$
其中 $\mathcal A_R$ 取两端均有 $R\le |z|_\infty\le2R$ 的边，$0/0=0$。有限盒期望的极限由温度导数的逐边公式和固定荷自由极限存在。对 $\log G(x,y)$ 积分，保留这些边，使用[倒数和的点态下界](../../../ising-to-o-n/work/infrared/inverse.md#结论)，得 $\int_a^b q_n\,d\beta\lesssim1+n$。由[内壳估计](../../../ising-to-o-n/work/os/temperature.md)，$\sum_n d_n<\infty$。从而几乎处处有
$$
       \sum_n q_n d_n/n<\infty,\qquad q_n\le C_\beta(1+n)^3 .
$$
第二式用 Markov 后求和。第一式推出 $q_n d_n$ 的算术平均趋零，故除去零密度指标可使 $q_n d_n\to0$。另一方面，$g$ 轴上不增且 $g(r)\gtrsim (1+r)^{-3/2}$。对 $\log(g(2R)/g(4R))$ 求和，用望远镜相消可见 $g(2R)/g(4R)>16$ 的指标上密度至多 $3/8$。以下沿剩下的指标。

## 开迹邻域的代价

对任意边 $e=uv$，记 $N_e(P)$ 为开迹使用该边的编号箭头数。由[边的访问矩](../../../ising-to-o-n/work/infrared/sharpness/edge.md#有限图的关系)，
$$
 Z^2 G(x,y)\mathbb E_p N_e(P)
    =\frac{J_e}{2} Z^2\big(G(x,u)G(y,v)+G(x,v)G(y,u)\big).
                                                                        \tag{2}
$$
本式右边的 $G$ 都是有限盒核。并且对任意另一边 $f$，包括 $f=e$，
$$
              \mathbb E_p [k_f N_e(P)]\le C_{a,b}\mathbb E_p N_e(P).
                                                                        \tag{3}
$$
对 (2) 两侧以 $J_f\partial_{J_f}$ 微分，左侧在期望内恰多出 $k_f$。右侧每个 $ZG(i,j)$ 的对数导数有统一上界。确实带荷分子加上 $C_f$ 时，按[带电配对](../../../ising-to-o-n/work/loop/overlap.md)至多出现 $G(i,j)G(f)$ 和一对把 $i,j$ 分别连到 $f$ 两端的二点积。由[带荷三角乘积](../../../ising-to-o-n/work/infrared/charged.md#条件下界)和单键下界 $G(f)\ge I_1(a)/I_0(a)$，后一项也是 $O_a(G(i,j))$。

设 $1\le L\le R/4$。统计 $\mathcal A_R$ 中与 $P$ 距离至多 $L$ 的边，每个开迹步至多涉及 $C(1+L)^3$ 条边。对这些 $e$ 应用 (3)，再用 (2) 和选定的轴向界，得到
$$
 \limsup_\Lambda \mathbb E_p\sum_{e\in\mathcal A_R}
          k_e\mathbf1_{\{\operatorname{dist}(e,P)\le L\}}
       \le C(1+L)^3 R^2 d_n .                                        \tag{4}
$$
为看清位置比较，能贡献的开迹步两端距 $x$ 至少 $R/2$、至多 $3R$，距 $y$ 至少 $R$。在两端中至少有一端到它所配的源有距离至少 $2R-1$，因两源相距 $4R$，一步只差一。这个因子以 $g(2R-1)\le C g(2R)$ 控制，与分母之比有界。另一因子至多 $C d_n/R$，只须用[轴向位置比较](../../../ising-to-o-n/work/infrared/scale.md)和 $Q_R$ 内一个边长与 $R$ 同阶的小立方体求和。涉及的集合随 $R$ 增大，但每次先取固定位置的有限盒极限。

由条件独立与 Cauchy，
$$
  \limsup_\Lambda\frac1R\mathbb E_p
    \#\{e\in I:\min_{1\le j\le m}\operatorname{dist}(e,P_j)\le L\}
                \le C\sqrt{q_n m(1+L)^3d_n}.                         \tag{5}
$$
故 $m,L$ 可同时缓慢增至无穷，使右边趋零。同理，若 $p_e(k)=\Pr(N_e(P)>0\mid k)$，则
$$
       \limsup_\Lambda\frac1R\mathbb E_p\sum_{e\in I} p_e(k)
                 \le C\sqrt{q_nd_n}.
$$
这就给出结论中再加的通行概率条件。

## 奇重边

由[方向乘积的估计 (3)](sign.md#普通双流上的含义)，
$$
     \limsup_\Lambda\mathbb E_p\#\{e\in\mathcal A_R:
                  k_e\text{ 奇},\ b_e^2>R^{-1/2}\}
         \le C R^{1/2} q_n=o(R).
$$
对[正偶重边的估计 (1)](parity.md#结论)取 $L=R$，起点允许在整个 $\partial Q_R$，再用 $G(x,y)^{-1}=O(R^{3/2})$。以趋于一的概率，$I$ 的步中多于 $10^{-5}R$ 步是奇重边，因为 $I$ 不走零重边。最后并用 (5) 和上述例外计数即可得到 (1)。

这些自避路是从平均净流分解出来的。结论没有说同一张表上的多条实际开迹彼此分离，也没有说温度导数的平均流必须经过任何一条已抽到的开迹。
