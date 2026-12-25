# 终点横向磁化率与两种稀疏记录

**研究推导，待复核。** 沿用[终点估计](endpoint.md)的三维各向同性模型，$N\ge3$，$\beta$ 在任一正紧区间。设 $M(h)$ 是正场磁化，$m=M(0+)$，$A(h)=\mu_h(X_0^2-W_0^2)$，$W$ 横向。对每个 $d>135/7$ 有
$$
   \boxed{\qquad
     A(H)>16 m^2\quad\Longrightarrow\quad
       M(H) A(H)^{(d-1)/4}\le C_d H
                      \qquad (0<H\le1).
    \qquad}                                                         \tag{1}
$$
特别是当 $m=0$ 时，
$$
    \boxed{\qquad M(H)\le C_d H^{1/d},\qquad
                      A(H)\le C_d H^{4/(d+1)} .\qquad}              \tag{2}
$$
证明合用[整列和同号荷的平均下界](../center/pair.md)与[按预测调整揭示概率](../center/adaptive.md)。估计只沿各向同性轴进行，终点幂没有从这里传给整个易平面压强。

## 分段所用的两式

在有限偶周期立方图上写 $M,A$ 表示该图的读数，令 $Y$ 横向、垂直于 $W$，
$$
                 B=\frac{hM}V\operatorname{Var}\sum_i Y_i^2 .
$$
余项先固定各正参数送 $V\to\infty$，在正紧区间上一致。对充分小的 $u>0$，用以下输入。

* 当 $u^{8/5}\le M\le 2u$、$A\le2u^4$、$u^{40}\le h\le M u^{18}$ 时，由[整列和同号荷 (1)](../center/pair.md#平均的同号荷下界与整列估计合用)，
  $$
                         B\le C u^{8+10^{-6}}+o_V(1).               \tag{3}
  $$
* 设 $0<p\le q\le M^2\sqrt p$、$h\le p$、$t=h/q\le M$、$p\le M^{4+\eta}$，$\epsilon,\eta>0$ 固定，$\eta\le1$。由[自适应揭示 (5)](../center/adaptive.md#把两种密度用于方差)，
  $$
     B\le C_{\epsilon,\eta}\left[
       \frac h{p M} + M t^{1/3}p^{1-\epsilon}M^{-4}
       +\frac q p M^2 p^{1/2-\epsilon}
       + M p^{5/8-\epsilon}\right]+o_V(1).                          \tag{4}
  $$

两文写 $N\ge4$。说明在这里 $s=0$ 时也能用到 $N=3$。对 (3) 的初始双端点转动及给定记录后的配对，直接用[终点估计的三轴版本](endpoint.md#有限图上的两项输入)。整列估计和同号荷平均下界只要给定 $X,W$ 平面外所有坐标，再读圆周上两组符号的 Ising 图、同一个强平面的荷源多项式。其大谱尾来自[三轴下的谱估计](spectral.md#结论)。[二次信号 (3)](../center/sensitive.md#两种强度)涉及的 $X^2-W^2$ 低频只用强平面及剩余的空轴 $W$，在 (3) 的使用中其他测试可限于 $X,W,Y^k/c_k$。这些量的次高斯及零模输入见[三轴测试](oblique.md#两种角度及一个后验量)与[平方读数的逐行比较](../center/factor.md#二次谐波行和)。高斯记录的撤点和辅助源抽样误差均只读 $Y$ 与给定平面外全部坐标后的圆周图。故 (3) 的各项与原式相同。

对 (4)，[顺序分部](../center/triangular.md)本就容许 $N=3$，只需在上段的三个坐标上使用[精确记录](../center/precise.md#隔开有限圈后的角度展开)的互信息证明。三分量的单点 $Y$ 在 $[-1,1]$ 上均匀，正交多项式为规范 Legendre，多项式系数指数上界和按旋转次数截断的估计仍适用。自适应互信息只将其中的均方后验界改成带历史指示的版本，探针族可限于 $X,Y^k/c_k$。缺口矩阵只需空轴 $W$，见[两个缺口](../center/deficit.md#单点下界留下的另一项)。这些均无需额外一轴。

## 在横向磁化率较大时

只需考虑 $135/7<d<39/2$。取充分小的固定 $\gamma>0$，其大小只依赖 $d$。在有限图设
$$
        u^2/3\le M\le 2u,\qquad A\le 2u^4,\qquad
        c u^{46}\le h\le 2M u^{d-1}
$$
其中 $c>0$ 固定。则存在 $\gamma'>0$ 使
$$
                       B\le C_d u^{8+\gamma'}+o_V(1).               \tag{5}
$$

对 $M\ge u^{8/5}$ 且 $h\ge u^{40}$，直接用 (3)。其余取
$$
         p=\frac{h}{M u^{8+\gamma}},\qquad
         q=p\max\{1,\ u^{(25-d)/2+\gamma}M^{-2}\}.
$$
有 $c' u^{37}\le p\le 2u^{d-9-\gamma}$，且 $p/M^4\le C u^{d-17-\gamma}$。于是可取固定小 $\eta$。又
$$
        \frac q{M^2\sqrt p}
        \le C\max\left\{u^{(d-9-\gamma)/2}M^{-2},\
                                  u^{8+\gamma/2}M^{-4}\right\}
                   =o(1).
$$
其余前提显然满足。应用 (4)，暂略 $p^{-\epsilon}$。第一项为 $u^{8+\gamma}$。第二项至多
$$
             C u^{(7d-63)/6-\gamma}M^{-2}
                     \le C u^{(7d-87)/6-\gamma}.
$$
第三项至多 $M^2\sqrt p+C u^{8+\gamma/2}$。当 $M\le u^{8/5}$ 时，这里留下的 $M^2\sqrt p$ 和 (4) 末项分别至多
$$
              C u^{16/5+(d-9-\gamma)/2},\qquad
              C u^{8/5+5(d-9-\gamma)/8}.
$$
当 $h<u^{40}$ 时，因 $p\le 3u^{30-\gamma}$，也足够。以上诸指数在 $\gamma>0$ 充分小时都严格大于八。由 $p^{-\epsilon}\le C u^{-37\epsilon}$，最后取充分小的 $\epsilon$，即得 (5)。

## 第一次到达终点读数

回到无限图，令 $u=A(H)^{1/4}$，则 $u^2\le M(H)\le u$、$m<u^2/4$。取 $h_0$ 使 $M(h_0)=u^2/2$，由[撤场模](oblique.md)有 $h_0\ge c u^{46}$。若
$$
                      H/M(H)\le u^{d-1},
$$
则在 $h_0\le h\le H$ 有 $h/M(h)\le u^{d-1}$，因为 $M(h)/h$ 不增。对所有充分大的有限图，在这段上 $u^2/3\le M\le2u$ 且 $h/M\le2u^{d-1}$，只需在两个端点用体极限。下端的有限图 $A$ 至多为 $M^2$，可取小于 $u^4/3$，上端 $A$ 大于 $2u^4/3$。在有限图中从 $h_0$ 起到 $A$ 首次达到 $2u^4/3$ 为止应用 (5)。由协方差 Cauchy 及 $hM'\le M$，$h|A'|\le N\sqrt B$，故
$$
                u^4/3\le C_d u^{4+\gamma'/2}\log(2/u)+o_V(1).
$$
先送体积趋于无穷，这在小 $u$ 时矛盾。$u$ 远离零时 $H\ge h_0$ 直接给 (1)。以 $M^4\le A\le M^2$ 即得 (2)。
