# 易面一侧的停止时间、终点、占用与低频核

研究推导，待复核。取[时间倾斜](tilt.md)的参数及两种路，$\kappa\to\beta$ 有序、$q/h\to v$、$u/h\to l$，$B=6 b_1v+2a_2 l$，写 $\rho=\rho_*(\beta)$，$d=3\beta b_1$。起点移到零，沿每步从环面提升到 $\mathbb Z^3$，得到 $x_0=0,\ldots,x_D$。记
$$
       T_h=hD,\qquad Z_h=\sqrt h\,x_D,\qquad
          \Lambda_h=h\sum_{r=1}^D
             \delta_{\sqrt h(x_{r-1}+x_r)/2}.
$$
$Z_h$ 在本页表示位移，不表示被动自旋。周期体积先趋于无穷，内极限允许取聚点。

## 结论

令 $W$ 为生成元 $\rho\Delta/(2d)$ 的三维布朗运动，$T$ 与它独立。下列两种情形均有
$$
   \boxed{\quad
       (T_h,hU,Z_h,\Lambda_h)
          \Longrightarrow
        \left(T,(a_2/d)T,W_T,\int_0^T\delta_{W_s}\,ds\right).
         \quad}                                                    \tag{1}
$$

* 若 $B\le m$，场路的 $T$ 服从率 $m/(2d)$ 的指数律。
* 若 $B<m$，活动路的 $T$ 服从率 $(m-B)/(2d)$ 的指数律。

占用测度在有限正测度的弱拓扑中取极限。这里给出整条路的总占用，不声称已得到按时间排序的整条连续轨迹。特别在 $B<m$，取格频率 $k/\sqrt h\to p\in\mathbb R^3$，
$$
        \boxed{\qquad
            h\sum_x e^{\mathrm i k\cdot x}E X_0 X_x
                           \longrightarrow
                   \frac{m^2}{m-B+\rho |p|^2}.
                  \qquad}                                         \tag{2}
$$
这给出弱轴实场、易面键及单点势同时趋零时的横向频率剖面。常数 $\rho$ 取各向同性极限点的值。

## 各向同性输入

同温各向同性场路的 $(T_h,Z_h,\Lambda_h)$ 使用[开链终点与占用 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/occupation.md#定理)。说明它在 $\kappa\to\beta$ 时所需的一致性。该文[横向削键的局部压强 (3)](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/occupation.md#横向削键的局部压强)的齐次横向输入用[变温低频极限](../../../ising-to-o-n/work/continuity/thermal-limit.md#结论)。[非齐次场的 (2)–(5)](../../../ising-to-o-n/work/continuity/weak-profile.md#一有限区域中的估计)中行和用场的正投影下界，解析性用同一锥管，梯度指数界只需 $\kappa$ 离零，固定盒极限的遍历分量长度仍是 $m$。从而一次弱场响应在局部强 $L^2$ 下仍趋于同一预解式，确实相对紧性用该文 (6) 之前的差商和 (4)，弱极限由变温齐次输入确定。在变分上界中选取位置后的局部聚点仍是 $\beta$ 的零场平移不变 Gibbs 态。最后[未改权开链的步数尾 (8)](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/occupation.md#未改权的开链)对正紧段统一。其余识别用同一 Laplace 测试及总质量极限，故可以同时取 $\kappa\to\beta$。

## 从无色端点测试传到占用

只须先处理场路。由[步数与时间 (1)](tilt.md#两种路)，$T_h$ 紧且 $hU-(a_2/d)T_h\to0$ 依概率。固定 $h$ 时每体积真实边数均值有界，场腿每点均值 $h m_{\mathbb Q_1}>0$ 有体积一致下界，故场腿抽样的步数均值有界，可先取体积极限。最后只读 $T_h$ 有界的部分时，环面的提升不影响计算。

给定整数 $j\ge0$ 及频率 $p_0,\ldots,p_j\in\mathbb R^3$，令格频率 $k_i/\sqrt h\to p_i$。在[两图传递 (2)](probe.md#一个可以变化的测试)取
$$
 \begin{aligned}
        f(x)&=\exp\big(-\mathrm i(k_0+\cdots+k_j)\cdot x\big),
        &g(x)&=\exp(\mathrm i k_0\cdot x),\\
      \sigma_e &=h\left(1+\sum_{i=1}^j t_i V_i(e)\right).
 \end{aligned}
$$
$V_i(e)$ 先取 $\exp(\mathrm i k_i\cdot e^*)$ 的实部或虚部，$e^*$ 是边中点，跨周期时取邻接提升后的中点。实 $t_i$ 足够小，满足该文要求。对 $t_i$ 全部各取一次导数，比较仍趋零，因为每个前后差分的余项一致受控，在小邻域中 $T_h^{j+1}e^{-T_h/2}$ 有界。再按多线性合成复指数，包括 $f,g$。$W_\sigma$ 的两项恰好对起点的两种选法平均，平移后原点频率相消。两图的场腿均值趋于同一 $m$，故得到
$$
       E^{\rm 场路}
           \left[e^{-T_h}e^{\mathrm i p_0\cdot Z_h}
                  \prod_{i=1}^j\widehat\Lambda_h(p_i)\right]       \tag{3}
$$
在实际图及各向同性图上有同一极限。格频率可先在固定 $h$ 逼近 $\sqrt h p_i$，再送 $h$ 至零。Fourier 变换取正号。$j=0$ 直接取 $\sigma_e=h$。

在按 $e^{-T_h}$ 重加权的有限测度中，$j=0$ 给出终点紧性，$j=1,p_0=0$ 给出平均占用测度的紧性，均用有限测度版 Lévy 连续定理。后一项及总量紧性用 Markov 不等式给出随机测度的紧性。任一聚点下 (3) 确定联合律，因 Fourier 值皆被总质量控制，重加权后总质量有任意小于一次的指数矩。可取可数稠密频率并先读出各有限维分布。去掉权时先限制 $T_h$ 在紧段内再用原先的紧性。因此场路有 (1)。活动路用[实际指数倾斜 (3)](tilt.md#换回未削弱的活动路)及该处已证的可积性，改变的只有 $T$ 的指数率。

最后，(2) 左边是 $h\chi_L$ 乘活动路终点的特征函数。对指数时间条件化后布朗特征函数为 $\exp(-\rho |p|^2 T/(2d))$，结合[磁化率](site.md)即得 (2)。沿 $B\uparrow m$ 读出的质量消失是这份两次极限的结论，并不提供 $B=m$ 时零频以外的统一界。
