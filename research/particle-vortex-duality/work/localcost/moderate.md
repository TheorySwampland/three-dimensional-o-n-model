# 真实磁流的二重小偏置和中偏差

**条件定理，研究推导待复核。** 采用[一般磁荷的临界长波结论](critical.md#共同结论)，允许 XY 和 GG 的各自实际实验，$\rho$ 为最后散度，$\mathbb P$ 为带荷自归一概率，$Y$ 为相应的真流，$s$ 是原速度。也可用[同时增长的 XY 点阵](packet.md#结论)。先按各实验原取序，再送小参数 $\delta\downarrow0$。以下用 $\lim_{\rm exp}$ 表这些先行极限，上下极限分开时同理。

## 中偏差

对固定实 Schwartz 窗 $F_0$，用 $e^{sY(F_0)}$ 倾斜归一后的概率记为 $\mathbb P_{F_0}$。记 $v_0=v_{\rho,F_0}$，用[二次响应 (1)–(2)](response.md#结论)的 $\mathcal C,Q$。令 $Y_\delta=(Y-v_0)/\delta$。则对实 Schwartz 窗 $H$、强缓增分布中的闭集 $C$、开集 $O$ 有
$$
 \boxed{\begin{aligned}
   \lim_{\delta\downarrow0}\lim_{\rm exp}(s\delta^2)^{-1}
           \log E_{F_0} e^{s\delta^2 Y_\delta(H)}
                                    &=\tfrac12\mathcal C(H,H),\\
   \limsup_{\delta\downarrow0}\limsup_{\rm exp}(s\delta^2)^{-1}
             \log \mathbb P_{F_0}(Y_\delta\in C)&\le-\inf_C Q,\\
   \liminf_{\delta\downarrow0}\liminf_{\rm exp}(s\delta^2)^{-1}
             \log \mathbb P_{F_0}(Y_\delta\in O)&\ge-\inf_O Q .
 \end{aligned}}                                                     \tag{1}
$$
即使实验在内层有奇异源点或多个相消的团，仍可先在每份固定的 $\delta$ 上读取这些式子。第一式由[实压强 (2)](critical.md#共同结论)在 $F_0+\delta H,F_0$ 两处相减，再按二阶展开得到。后两式在固定 $\delta$ 的费用为 $Q_\delta$，按[等紧变分极限](response.md#二次变分极限)送 $\delta$ 即得。给 $Y_\delta$ 再加 $H$ 的实倾斜，率变为 $Q(w)-w(H)+\mathcal C(H,H)/2$，唯一极小场为 $W P H$，投影 $P$ 取[响应空间的定义](response.md#结论)。

## 直接读两份原流协方差

任意实 Schwartz 一形式 $H,K$ 有
$$
 \boxed{\quad
   \lim_{\delta\downarrow0}\lim_{\rm exp}
          \frac1{2\delta}\int_{-\delta}^{\delta}
             s\,\operatorname{Cov}_{F_0+uH}\big(Y(H),Y(K)\big)\,du
                                       =\mathcal C(H,K).
       \quad}                                                      \tag{2}
$$
这是在实倾斜下用**原带荷律的协方差**。确实内层有限参数时积分等于
$$
      \frac{E_{F_0+\delta H}Y(K)-E_{F_0-\delta H}Y(K)}{2\delta}.
$$
这由正律的实指数矩直接微分得到。两端先取已知的唯一极大场读数，再用[响应场的一阶变化](response.md#响应场的范数收敛)，即证 (2)。同样可把均匀平均换为 $\delta^{-1}\varphi(u/\delta)$ 的平均，$\varphi$ 为光滑紧支、积分一。先分部积分，后用响应展开在固定紧段的一致性。由于 $H,K$ 可重叠，公式保留原接触约定。任意两条不同窗也可分别放在镜面的两侧使用，无须先有点态二流结论。


## 固定有限窗的同时取限判据

给一份具体的实验序列，记
$$
                    p_s(G)=s^{-1}\log E_{\mathbb P} e^{s Y(G)}.
$$
令 $\mathscr V$ 为固定有限维实 Schwartz 窗空间，$\delta_s\downarrow0$，$s\delta_s^2\to\infty$。若对每个有界球有
$$
    \sup_{H\in\mathscr V,\ \|H\|\le M}
            |p_s(F_0+\delta_s H)-\Lambda_\rho(F_0+\delta_s H)|
                                                  =o(\delta_s^2),
                                                                    \tag{3}
$$
则 (1) 在 $\mathscr V^*$ 上沿这份同时序列成立，率取 $Q$ 在投影纤维上的最小值。确实对数矩收敛到二次型，在其支撑子空间上每个有限率点都被一份实倾斜达到。倾斜后对每个有限坐标用正负小增量的 Markov 界，撤去倾斜给开集下界。闭集上界由原点邻域的有限指数界和有限覆盖得到。退化方向按同一二次型共轭取正无穷。

若 (3) 还包括 $K$ 方向，即 $H,K\in\mathscr V$，则 (2) 对均匀平均、$\delta=\delta_s$ 同样成立。将 (1) 第一式左侧的有限参数表达看作 $H$ 的凸函数，其梯度由 (3) 和极限二次型可微性在每个固定点收敛。在 $H,-H$ 处的 $K$ 方向之差除以二，正好是所需平均量。

条件 (3) 在收敛的有限维压强序列上总可取充分慢的 $\delta_s$。若原次序有额外外参数，可先按逐次结论选出一份使有限维压强局部一致收敛的对角列，再取 $\delta_s$。确实凸函数在有限维上向处处有限函数逐点收敛即紧集一致，或先在有理稠密集上取对角，再用稍大立方的凸上界和内点下界。上述选择不提供与格距或 $s$ 的固定幂次关系。特别 (2) 没有撤去实剂量的平均，(1) 也没有宣称 $\delta_s=s^{-1/2}$ 时的原流高斯极限。
