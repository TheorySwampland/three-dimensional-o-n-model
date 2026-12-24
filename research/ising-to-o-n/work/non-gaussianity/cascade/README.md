# 法向很近的振幅点对只需再检验更远的切向距离

**研究推导，待复核。** 在[逐面报告](../discovery/tilt/README.md)中，原有[时刻限制](../discovery/tilt/delay.md)迫使某些振幅协方差在很短的末段内放大。这里证明，若放大确实发生，要么原来的切向距离已很远，要么在这个末段中必须有法向距离更小、相对于新法向距离切向仍很远的另一对。新的检验只看振幅协方差，还没有把它排除。

[两个磁开关](switch.md)把下面的三份后验换成一份，在该实验中可直接对磁读数作四阶交换，保留每个目标的量词，也无需法向距离的额外小负幂。[稀疏的四阶积分](sparse.md)还表明，若四点亏损趋零，两枚未来点要在[共同的异常测量点](common.md)上同时有大响应，且达到指定数量时，这两枚未来点之间的平滑振幅协方差也必须很大。

## 结论

[再次累加协方差](weight.md)和[四阶漂移的精算](drift.md)已把下述 $1/3<\theta<1/2$ 扩展到 $0<\theta<1/2$，只需在 (4) 中改用该文的参数。以下先给出只需一次累加的版本。

用三维最近邻铁磁 $O(N)$，$N=3,4$，在[偶周期磁化率端点](../../continuity/endpoint.md)取全格态。这里不将此端点换成有序阈值或自由磁化率阈值。取[同侧磁窗及前方测量盒](../discovery/front.md#逐面测量)，$D$ 为单色方差归一后的四阶亏损乘两块维数之积。$b=b_R$ 是二荷轴值的平方根，$n=R^3,\ Y=n b^2$。

任取
$$
       \frac13<\theta<\frac12,\qquad
       0<\varepsilon<1/10,\qquad \varepsilon<a<1 .
$$
取充分小固定 $\eta>0$，沿 $b_l\lesssim (R/l)^{1+\eta} b$、$1\le l\le R$ 的二进纪录，作[点对实验](../discovery/tilt/pair.md)，具体速率见下节。对同一报告保留三份后验 $m=AB,A,B$，$C_{jk}^m$ 记该后验振幅协方差。$J_s$ 是当前活跃面。以 $\mathbb E_m$ 表相应先验下的期望，$\lambda_k$ 按下节所述停止。对 $1/R\le v\le1$ 的二进数取
$$
 \begin{aligned}
   \mathcal F_v^m
      &=\frac1Y\,\mathbb E_m\int
            \sum_{k\in J_s}\lambda_k
              \sum_{j\in I:\,(j,k)\in E_v}
                 (C^m_{jk})^2\mathbf1_{\{C^m_{jk}\ge b^2 v^{-1+a}\}}\,ds,\\
   E_v&=\{(j,k):\, k_1\le j_1,\quad
       vR\le 1\vee(j_1-k_1)<2vR,\quad
                           |j'-k'|_\infty>R v^\theta/4\}.
 \end{aligned}                                                       \tag{1}
$$
若 $D/\tau\to0,\ \tau\to0$，则对每个固定 $v_0>0$ 有
$$
  \boxed{\qquad
     \liminf\sum_m\sum_{v\le v_0}
                        v^{-\varepsilon}\mathcal F_v^m\ \ge c>0 .
      \qquad}                                                        \tag{2}
$$
常数可依赖 $\theta,\varepsilon,a,\eta$ 和几何，不依赖 $v_0$。例如可将切向检验限制到 $R v^{2/5}/4$ 以外，原[带内充分条件](../discovery/tilt/pair.md#一个二点检验)从 $R v^{1/2+10\eta}$ 开始检验。新尺度上即使只估二次矩也有幂余量。

取 $0<\varepsilon<1-2\theta$，再将 $\eta$ 取得足够小。排除上述 $D\to0$ 的一项充分条件为
$$
   \mathbb E_m(C^m_{jk}(s))^2\lesssim
                        b^4\left(\frac R{|j'-k'|_\infty}\right)^{4\rho},
                        \qquad \rho=1+\eta,\quad (j,k)\in E_v,
                                                                     \tag{3}
$$
只要求在测量 $k$ 的单位时段中按每个 $v$ 和每档切向间距平均，且只需 $v$ 足够小。事实上去掉指示并用 $\lambda_k\le\tau/Y$，在切向距离为 $Ru$ 量级的档计至多 $C n^2vu^2$ 对，得到 $\mathcal F_v^m\lesssim\tau v^{1-\theta(4\rho-2)}$。这与 (2) 冲突。若 $R^3 b_R$ 的上增长指数等于二，$\eta$ 可事先取得任意小再选纪录，故 (3) 也足够排除这个指数与 W 同时成立。这里只给出归约，(3) 在相应随机报告下仍待证。

## 速率及选择次序

使用[薄层速率 (1)](../discovery/tilt/thin.md#结论)和[三种后验共同的时钟](../discovery/tilt/delay.md#切向距离也小的点对)，在 $\tau/\lambda_k$ 中另加
$$
              \sum_m r_m \sum_{h\in\widetilde I} C_{kh}^m ,
$$
$\widetilde I$ 是[设置](response.md#设置)中的固定加厚盒，$r_m$ 是[三份密度](../discovery/tilt/pair.md#三份协方差)，$r_{AB}=1$。这项对整个实验的逆速率总预算至多多付 $C nY/\tau$。确实按密度换回各自的报告律，后验协方差逐项非负且有非正漂移。三种初值都满足[空带内的二点界](../discovery/tilt/pair.md#点对选择)，在加厚盒上每行和 $O(Y)$。其余只需时钟上界的步骤没有改变。

先作完整实验。当有一个密度首次降至小固定常数 $r_0>0$ 时，另记速率在此后置零的停止实验。按[全程最大相关](../discovery/tilt/clock.md#伴随估计)及 Doob，完整实验的 $AB$ 律中发生停止的概率趋零。以下只在未停止的事件上取原实验的下界；上界用停止实验，三种先验各自都满足[两种时钟上界](response.md#设置)，且报告律互换只付固定常数。对三种先验各自的创新表示要在各自的律下使用。

先固定 $\theta,\varepsilon,a$，再取固定 $L$ 充分大，最后取 $\eta$ 充分小。可要求
$$
   d_\theta=(3\theta-1)/2-20\eta,\qquad
       Ld_\theta>4,\qquad 6\eta+2/L<\varepsilon,\qquad
       a-2\eta>\varepsilon,\qquad
       (8+5L)\eta<\theta/2,\qquad 7\eta<a .
                                                                     \tag{4}
$$

## 两种来源

取 $I_0$ 为报告盒 $I$ 的一个固定内盒，$|I_0|\asymp n$。以下 $t$ 为目标 $i$ 和较早点 $j$ 的法向距离档，和 (1) 的约定相同。限于 $t\le t_0$，$t_0$ 为任意充分小的固定数。令 $V_{ij}=\sum_m r_m C^m_{ij}$，以 $z$ 表本段中的切向距离档。按[几乎每个目标的下界](../discovery/tilt/pair.md#几乎每个目标都需要这些点对)，加上[很晚才放大 (4)](../discovery/tilt/delay.md#切向距离也小的点对)，有
$$
       \liminf\frac1Y\,
          \mathbb E_{AB}\mathbf1_{\{\text{未停止}\}}
             \sum_{i\in I_0}\int\sum_{j\in J_s}
                          \lambda_j V_{ij}^2 \mathbf1_{\{\text{入选}\}}\,ds
                            \ge c_1>0 .                             \tag{5}
$$
这里入选的点对还满足 $z> t^{1/2+10\eta}/2$，当前值至少为 $b^2 t^{-1+7\eta}z^{-1+\eta}$。确实原下界中的例外比例可先取到 $|I_0|/(4|I|)$ 以下，未停止事件的补集只删去趋零的比例；在剩下的点直接用每个目标的固定正倍 $b^2$。$c_1$ 可取为与 $t_0$ 无关。

若 $z>t^\theta$，在每个时刻选承担至少三分之一的那份协方差，因 $r_m\le1$，其值至少为 $V_{ij}/3$。由 $a>7\eta$，这部分对 (5) 的贡献至多 $C\sum_{m,t\le t_0}\mathcal F_t^m$。

若 $z\le t^\theta$，则有 $t^L>1/R$，且在第 $j_1-\lceil t^L R\rceil$ 面末 $s_*$（还未开始时为零），$V_{ij}(s_*)\le t^\delta V_{ij}(s)$，其中 $\delta>0$ 固定。因此对承担至少三分之一的一份，
$$
          C^m_{ij}(s)- C^m_{ij}(s_*)\ge V_{ij}(s)/6 ,
$$
用 $t^\delta/r_0\le1/6$。在相应停止实验的律下，$C^m_{ij}$ 只有非正漂移，故上冲由这段的鞅增量控制。对 $j$ 的活跃时段用 $\lambda_j\le\tau/Y$，取正增量的时间上确界，用 Doob。于是 (5) 中这一部分至多
$$
      C\tau\sum_m\sum_{t\le t_0}\sum_{v\le 2t^L}
                      (\mathcal E^{m,\rm near}_{t,v}
                                    +\mathcal E^{m,\rm far}_{t,v}).
                                                                     \tag{6}
$$
这里用该份后验中 $C^m_{ij}$ 的鞅系数 $\sqrt{\lambda_k}\kappa^m_{ijk}$。[近项](exchange.md#四阶量的成对交换与靠近浅点的测量)只涉及 $|j'-k'|_\infty\le R v^\theta$，远项在补集。两项中的 $i,j$ 均可限于 (5) 所用的几何，此时已满足[分离条件 (4)](response.md#两枚未来点)。特别 $i\in I_0$、$|i'-j'|_\infty\le2R t^\theta$，故浅点及其平滑邻域仍在 $I$ 内。

## 远项换成新的振幅点对

固定一份后验，暂略标号。用[平滑误差 (6)](response.md#两枚未来点)及[截断 (9)](response.md#截断一枚未来点)，这次取 $P=A_j,\ Q=A_i$，得到
$$
  \mathcal E^{\rm far}_{t,v}
      \lesssim \tau v^{10}
           +\frac{b^2 t^{-2\rho}v^{-6\eta}}{Y^2}
             \sum_{i,j}\mathbb E\int_{D(j,v)}
               \sum_{\substack{k\in J_s\\|j'-k'|_\infty>R v^\theta}}
                          \lambda_k c_{\overline A_j k}^2\,ds .
$$
每个 $j$ 至多有 $C n t$ 种 $i$。对 $c_{\overline A_j k}^2$ 依平均的绝对权用 Cauchy，因其为平移核，每个平滑后的位置 $l$ 对全部 $j$ 只付有界常数。它仍是未来点或同面点，法向档 $v'$ 为 $v/2,v,2v$ 之一，且 $|l'-k'|_\infty>R(v')^\theta/4$。记 $\widetilde{\mathcal F}_{v'}$ 为 (1) 去掉指示以后的量。因此
$$
       \mathcal E^{\rm far}_{t,v}\lesssim
          \tau v^{10}+ t^{-2}v^{-6\eta}
                        \sum_{v/2\le v'\le 2v}\widetilde{\mathcal F}_{v'} .
$$
又
$$
         0\le\widetilde{\mathcal F}_v-\mathcal F_v
                           \lesssim \tau v^{a-2\eta}.
$$
只需以阈值乘协方差一次矩，去掉速率后用初值和 $vR$ 厚的薄层行和上界 $C Y v^{1-2\eta}$。

最后由[靠近浅点的估计 (1)](exchange.md)及 (4)，(6) 中近项至多 $C\tau^2\sum_{t\le t_0}t^{Ld_\theta-3}=o(1)$。远项先对 $t$ 求和，对每个 $v$ 有 $\sum_{v\le 2t^L} t^{-2}\lesssim v^{-2/L}$。因此远项至多
$$
       o(1)+C\tau \sum_m\sum_{v\le4t_0^L}v^{-\varepsilon}\mathcal F_v^m ,
$$
其中小于指示阈值的量用 $a-2\eta>\varepsilon$ 求和。与 (5) 中的直接贡献合并，取 $t_0\le v_0,\ 4t_0^L\le v_0$ 即得 (2)。这里只根据原始入选对要求很晚放大，换成新点对后没有再次套用原来的入选条件。
