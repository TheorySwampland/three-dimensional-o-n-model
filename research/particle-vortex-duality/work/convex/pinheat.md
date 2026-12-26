# 趋零的局部改温如何固定单侧真空

**研究定理，推导待复核。** 沿用[任意速度的小剂量](moving.md)的记号，$L\to\infty,\ a=a_L\downarrow0$，$b_L=a^2L^3$。以下直接在单侧连续真空中操作，热场用共同加法中心。取严格正的实 Schwartz 函数 $\theta$，$\theta\le1$，记
$$
       R_L(\theta)=-T(\theta(\cdot/L))/(2e),\quad
       d\mathbb Q_L^\pm=
        \frac{e^{\pm\tau R_L(\theta)}}
             {E_\pm e^{\pm\tau R_L(\theta)}}\,d\mathbb P_\pm,\qquad
        D_-(\tau)=P(t-\tau)-P(t)+\tau r_- .
$$
$R_L$ 在本页是广延量。可先截断 $\theta$，由[任意热窗的压强界 (1)](../gauge/thermal.md#结论)对任意实倍数的指数取极限。具体地，尾部差的两种符号的任意固定倍数对数矩上界均随其 $L^1$ 范数趋零，先固定 $L$ 即可。取
$$
           \tau=\tau_L\downarrow0,\qquad a^2=o(\tau).
$$
在左侧还要求 $D_-(\tau)=o(a^2)$。总能取到这样的 $\tau$，因为 $D_-(x)=o(x)$，可取 $\tau/a^2$ 充分慢地趋向无穷。右侧无需此额外条件。

## 压强与局部平衡

任一固定光滑紧支磁窗 $F$ 都有
$$
       \boxed{\quad
       \lim_L b_L^{-1}\log E_{\mathbb Q_L^\pm}
                      e^{aJ(F(\cdot/L))}
                  =\tfrac12\sigma_\pm\|P_TF\|_2^2 .
         \quad}                                                     \tag{1}
$$
若 $b_L\to\infty$，则在 $\mathbb Q_L^\pm$ 下，$(\Gamma_L,Y_L/a)$ 有速度 $b_L$ 的完整大偏差原理，速率为
$$
       \boxed{\qquad
          \begin{cases}
               \mathcal B_\pm(v),&\Gamma=\Gamma^\pm,\\
               +\infty,&\text{其它}.
          \end{cases}
               \qquad}                                             \tag{2}
$$
再归一倾斜以 (1) 的实指数，磁极小点唯一且为 $\sigma_\pm P_T F$。当 $\sigma_\pm>0$ 时磁速率就是 $\mathcal B_\pm(v-\sigma_\pm P_TF)$。这在两端留数不同的热折点也可分别使用。

## 右侧与左侧的下界

在有限环面，模长固定后的实磁源配分比随模长不增，由[条件角比较](domination.md#先比较压力后选取切态)和无磁源径向 FKG 可知，实磁源的归一矩母函数随各站的质量参数不减，允许热场强度符号不定。每个固定 $L$ 的局部质量改权可传入单侧真空。因而右侧 (1) 的归一矩母函数夹在 $\mathbb P_+$ 和任意固定更大质量 $t+\delta$ 的右侧真空间，对一切充分大 $L$ 成立。对两者使用[任意实振幅极限 (8)](../guard/equality.md#全空间的任意小振幅)，再送 $\delta\downarrow0$，由右连续性得右侧 (1)。

左侧令 $X=J(F(\cdot/L))$，$\bar R=R_L(\theta)-r_- L^3\int\theta$。由[固定模长的实源估计](joint.md#先固定全部标量模长)和热窗压强界，
$$
       \log E_- e^{aX-\tau\bar R}\ge \tfrac12 a^2 E_-X^2,\qquad
       0\le\log E_- e^{-\tau\bar R}\le
                                L^3 D_-(\tau)\int\theta .
$$
最后用 $D_-(s\tau)\le sD_-(\tau)$ 于 $0\le s\le1$。除以 $b_L$，由[左真空长波协方差](../current/boost.md#结论)及 $\tau$ 的条件，即得左侧 (1) 下界。

## 左侧的上界

取任一光滑紧支 $0\le\phi\le\theta$ 和 $k>0$。由逐站质量序，在 $k a^2\le\tau$ 时负的质量位移可以换成 $-ka^2\phi$ 而增加归一磁矩母函数。将分母以热均值的 Jensen 下界替换，再用[任意尺度的联合上界 (1)](moving.md#任意速度的压强上界)，左侧 (1) 的上极限至多
$$
      \sup_{\operatorname{div}v=0,\ r_-\le r\le r_+}
           \left\{\langle F,v\rangle
             -\int\left[k\phi(x)(r(x)-r_-)
                       +\frac{|v(x)|^2}{2\lambda_t(r(x))}\right]dx\right\}.
$$
在右端的配对中将 $F$ 换成 $P_TF$。去掉无散条件，逐点极大化，得上界
$$
            \int\max_{r\in[r_-,r_+]}
               \left[\tfrac12\lambda_t(r)|(P_TF)(x)|^2
                                     -k\phi(x)(r-r_-)\right]dx .
$$
令 $k\to\infty$，在 $\phi>0$ 处逐点取到 $r_-$ 的值。因 $\lambda_t$ 连续有界，且[左端精确系数](left.md#结论)为 $\lambda_t(r_-)=\sigma_-$，再取 $\{\phi>0\}$ 耗尽全空间即可。这一步解释为何对一般 $F$ 需要覆盖整个横向投影。若只关心 (1) 且 $F$ 已经无散，$\theta$ 在该窗支撑上严格正即足够。

## 完整大偏差

在 $\mathbb Q_L^\pm$ 下，磁边缘由 (1) 给 $\mathcal B_\pm$。对有限组光滑窗，线性倾斜到目标，按任意正、负方向差商得到倾斜集中，从而给开集下界。相应场 $\sigma_\pm P_T F$ 在有限代价空间稠密。局部上界由指数 Markov 对测试取上确界，强分布拓扑的指数紧性按[联合闭集上界](moving.md#联合闭集上界)所用 Hermite 坐标法，因任意局部质量表仍有相同 Maxwell 上界。强紧集上可数个光滑测试即决定拓扑，故得磁场的完整结论。

现证 $\Gamma_L$ 偏离 $\Gamma^\pm$ 在 $b_L$ 速度下为负无穷上界。记 $\varepsilon=\pm1$，$r_*=r_\pm$，取相应侧。按热窗压强界及 Jensen，
$$
         \log E_\pm\left(\frac{d\mathbb Q_L^\pm}
                                  {d\mathbb P_\pm}\right)^2
                    =o(\tau L^3).
$$
因为 $P(t+2\varepsilon\tau)-P(t)-2\varepsilon\tau r_*=o(\tau)$。故[体积好率的上界](equilibrium.md#联合大偏差)在避开 $I=0$ 的核紧集的任一闭集上，按 Cauchy 仍给严格负的体积速率。

对任一光滑紧支 $0\le\phi\le\theta$，有
$$
      E_{\mathbb Q_L^\pm}
        \exp\{-\varepsilon\tau[R_L(\phi)-r_* L^3\int\phi]\}
                              \le e^{o(\tau L^3)} .
$$
确实改权后的分子只含 $\varepsilon\tau(\theta-\phi)$，用同一热压强界。故热斜率向端点内侧偏差至少固定量的事件，概率至多 $e^{-c\tau L^3}$。将 $R_L(\phi)/L^3$ 换成局部经验测度的积分一光滑窗读数，按[热测试等价](equilibrium.md#磁窗倾斜下的固定物理读数)及上面二阶密度矩界，误差越过固定量有任意大的体积速率。

任何 $I=0$ 位置核若不同于 $\Gamma^\pm$，由[零源端点刚性](selection.md#可微点与热端点)知必有正测度的热斜率严格向内偏离。因 $\theta$ 处处正，总能用一枚上述 $\phi$ 分离。对该紧集在给定开邻域外的部分取有限覆盖，连同第一条体积上界，得到所需结论。与磁边缘相合得 (2)。在速度 $b_L$ 上再次加入磁倾斜，尾部用更大倍数的 Maxwell 界，给出所述倾斜速率。

## 右真空不改温时

直接在 $\mathbb P_+$ 乘真实磁源后归一，即使 $t$ 为热折点，对任意趋零剂量还有
$$
              \Gamma_L\ \longrightarrow\ \Gamma^+
                                \quad\text{依概率}.
$$
这里可换用任意实磁测试 $F_L$ 使 $\|F_L\|_2^2=o(L^3)$，以 $e^{J(F_L)}$ 改权。确实该概率的二阶密度矩至多 $e^{o(L^3)}$，所以体积率仍将任何聚点限在 $I=0$ 位置核上。用任意连续非负紧支位置权及积分一非负光滑热窗，所读热斜率的期望至少为 $r_+$ 乘位置权积分。理由同上，条件磁配分关于模长不增，故非负热测试关于实磁倾斜有序。该读数一致可积，由热指数界和 Cauchy 先控制任意固定倍体积的指数矩即可。在聚点上热斜率几乎处处至多 $r_+$，故按可数位置测试必取等，端点刚性给所述结论。可直接在紧核集外用体积上界，在其固定邻域内以有限个测试判定。此处未由依概率收敛推出热折点处不改温时有 (2) 的负无穷速率。

更一般地，只须倾斜的归一密度对某个 $p>1$ 有 $p$ 次矩 $e^{o(L^3)}$，同一证明将 Cauchy 换成 Hölder 即可。例如在有正平台的质量，取不随 $L$ 缩小的光滑紧支磁窗 $F$，$\|F\|_\infty<h_*(t)$，$F_L=F(\cdot/L)$。取 $p>1$ 保持 $p\|F\|_\infty<h_*(t)$，按[长波压力](../current/large.md#结论)两个剂量的对数矩除以体积均趋零。于是该右真空的局部经验律仍不变。
