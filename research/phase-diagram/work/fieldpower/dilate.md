# 在已选的路径上放大角场

研究推导，待复核。取[场腿路径](bridge.md)上的记号，$N\ge3$。以下只改变条件圆周的场强，保留原图在 $h$ 时的所有路径概率和平方长度。在第 $p$ 次访问前的表 $a=a^{[p,n]}$，记
$$
 x_p(s)=m_{x_p}(a;sh),\qquad
 Q_p=C_2^{\rm unit}(x_p;a,h),\qquad D_p=C_3^{\rm unit}(x_p;a,h).
$$
本页等式右边的 $x_p$ 下标指访问的格点，$x_p(s)$ 则是乘回半径的磁化。令
$$
 d_p=1-h\partial_h\log x_p(1),\qquad
 L_p(t)=\exp\left(-\int_1^t\sum_{l\ge p}\kappa_l(sh)\frac{ds}{s}\right),
                  \qquad t\ge1.
$$
在 $\kappa_l(sh)$ 内，对同一份长度在场 $sh$ 重算配分比的对数导数。对齐次偶周期图，$0<h\le1$，有
$$
     \boxed{\begin{aligned}
          \mathbb E_\sigma\sum_p Q_p L_p(t)
                            &\le C t^{-3/5}\frac{M^{11/5}}h,\\
          \mathbb E_\sigma\sum_p Q_p d_p^{-3/10}
                            &\le C \frac{M^{11/5}}h .
     \end{aligned}}                                                \tag{1}
$$
所以在[同阶序列](bridge.md#按实际导数选择访问)上，按 $\kappa_p(h)$ 抽样的访问点，其尚未读取的路径上的 $\kappa_l(h)$ 总和的条件均值不会趋零。精确地，这一条件均值小于 $\delta$ 的概率至多 $C\delta^{3/10}$。并且对任意 $0<c<3/5$，在同一带标记概率下
$$
         \Pr_*\left(\int_1^t\sum_{l\ge p}
                 \kappa_l(sh)\frac{ds}{s}\le c\log t\right)
                                    \le C t^{c-3/5} .               \tag{2}
$$
这里用的是原场的标记，即使 $th>1$ 也可用。

## 给定当前位置

由[路径条件转移](bridge.md#两个方向上的总量)，给定当前表、位置和过去，余路按从当前角腿走到场腿的权归一抽取。调场后沿路所有步的真空配分比变化之积恰是 $L_p(t)$，末端的显式场腿给出另一因子 $t$。故
$$
        \mathbb E[L_p(t)\mid\text{当前及过去}]
                  =\frac{x_p(t)}{t x_p(1)}=:r_p(t),\qquad
        \mathbb E\left[\sum_{l\ge p}\kappa_l(h)
                  \,\middle|\,\text{当前及过去}\right]=d_p .
$$
这里在当前次取走长度之前条件化。$\kappa_p(h)$ 本身未必由这些资料决定，但有 $\kappa_p(h)\le C Q_p$，故可以先上估再条件化。

固定当前角表，省略下标，写 $x=x(1)$。由[圆周场强比较](../disorder/average.md#角模型的局部导数)的同号 $k$ 次单项式估计及[双角二次幂界](../disorder/average.md#微分后的路径传播)，
$$
          x(t)\le t x,\qquad x(t)^9\le t^3 D,\qquad x Q^2\le D .
$$
前两式分别取 $1/2$ 次幂相乘，再乘 $Q$，得 $x(t)^5 Q\le t^2 D$。因此
$$
           x Q r(t)\le t^{-3/5}Q^{4/5}D^{1/5}.                    \tag{3}
$$
另由[单点谱表示](../../../ising-to-o-n/work/lee/response.md#单点谱表示)，$s\mapsto x(\sqrt s)/\sqrt s$ 在正实轴凸。当前固定半径可直接并入圆周键和场的系数。取 $s=1$ 的支撑线即得
$$
          r(t)\ge 1-\tfrac12(t^2-1)d .
$$
在 (3) 中取 $t=(32 D/(x^5 Q))^{1/3}$，由 $D\ge xQ^2\ge x^5 Q$ 知 $t>1$。此时 $r(t)\le1/2$，故
$$
          d\ge c(x^5 Q/D)^{2/3},\qquad
          x Q d^{-3/10}\le C Q^{4/5}D^{1/5}.                        \tag{4}
$$
这些点上的半径在有限图中几乎处处为正。

## 回到桥概率

把 (3)、(4) 用于[访问式 (3) 与单位角矩 (4)](bridge.md#两个方向上的总量)，两处相同的费用为
$$
          \frac1{hM}P_i^\circ(Q^{4/5}D^{1/5})
             \le \frac C{hM}(M^3)^{4/5}(M^4)^{1/5}
             = C M^{11/5}/h .
$$
这证明 (1)。同阶序列上 $\mathbb E_\sigma\sum_p\kappa_p(h)$ 一致离零，用 $\kappa_p(h)\le C Q_p$ 和 Markov 即得两条概率界。

若把 $L_p(t)$ 换成整条路上的 $L_0(t)$，第一式仍成立，因为额外积分非负。但即使 $p=0$，该倾斜也没有把整张球面的半径律换到新场。因而这里没有把 $\mathbb E_\sigma L_0(t)$ 识别为原模型的 $M(th)/(tM(h))$。
