# 给出真实停止记录以后的完整时间律

沿用[全部次序 (1)](order.md#从两个标记读出全部次序)和[活动端有序二访](pair.md)。设起终点窗紧支在球 $D$ 内。$S$ 为停时已耗的球内自然时间，$B$ 为终点位置，$E$ 为停下并按前缀保留的事件。可将停时记录与时空测度一起取子列，包括任意有限组有界随机读数和保留指示。各极限都用这样的共同选择。用 $\mathbb M_{fg}$ 记未归一桥极限。

对任意固定规则及事件，取[停后二访 (1)](pair.md#每个已筛选前缀后的有序二访)给出的 $h$，在 $D$ 上写 $H=h/\alpha$。由原桥的一访上界，
$$
                  0\le H\le (Gf)|_D,\qquad H\in L^2(D).
$$
$H$ 依赖规则及筛选，不依赖终点窗。设 $C=G_D$ 和 $P_v=\exp[-v(\alpha C)^{-1}]$。则
$$
 \boxed{\quad
   \mathbb M_{fg}(E,\ S<T,\ B\in db)=H(b)g(b)\,db,\qquad
   \mathbb M_{fg}(E,\ T-S>v)=\langle H,P_v g\rangle\quad(v\ge0).
     \quad}                                                         \tag{1}
$$
即给出同一批真实格点历史后，把停后依然有正时间的终点密度除以窗 $g$，半群就给出此后的时间尾。若支持在相应位置的窗有零值，可另用在该处为正的窗定义 $H$。对停下以后剩余时间为零的一支，(1) 不给出其终点。

## 从已知的终点密度再生后段

先取 $\lambda>0$。由[全部次序 (1)](order.md)在 $D$ 计时并将 $n$ 个测试都取一，得到
$$
 \begin{aligned}
   \mathbb M_{fg}\!\left[\mathbf1_E (T-S)^n/n!\right]
                      &=\langle H,(\alpha C)^n g\rangle\qquad(n\ge1),\\
   \mathbb M_{fg}\!\left[\mathbf1_E(1-e^{-\lambda(T-S)})\right]
                      &=\langle H,\alpha\lambda C
                                   (I+\alpha\lambda C)^{-1}g\rangle .
 \end{aligned}                                                       \tag{2}
$$
先用指数矩在零附近，再以右半平面全纯性延拓。$C$ 严格正，所以 $\lambda\to\infty$ 给 (1) 第一式的总质量。再对 $g$ 乘任意非负连续测试，即给终点分布。将 (2) 除以 $\lambda$，右侧为 $\langle H,P_v g\rangle$ 的 Laplace 变换，故得 (1) 第二式。两边关于 $v$ 右连续。

更一般地，从 $S$ 到 $T$ 取 $n\ge1$ 枚有序时间标记，$v_0=t_1-S$，$v_i=t_{i+1}-t_i$ 及 $v_n=T-t_n$。在事件 $E$ 上对相应位置读 $\phi_1,\ldots,\phi_n$，则[完整桥时隙律 (3)](order.md#完整桥上的任意多时刻)的右侧变为
$$
       \langle H,\mathcal L P_{v_0} M_{\phi_1}P_{v_1}\cdots
                                  M_{\phi_n}P_{v_n}g\rangle
                            \prod_{j=0}^n dv_j,\qquad
                        \mathcal L=(\alpha C)^{-1}.                 \tag{3}
$$
式子在 $v_0>0$ 上使用，未假定 $H$ 在 $\mathcal L$ 的定义域。先取非负窗。对每个 $v>0$，$\mathcal L P_v H\ge0$ 作为 $L^2$ 函数。确实 (1) 右侧对任意非负终点窗不增，正时间可作强导数。于是 $\int_{\epsilon}^{\infty}\mathcal L P_v H\,dv=P_\epsilon H\to H$ 在 $L^2$ 中成立。其余间隙以正半群计算。故 (3) 有限、非负，且有原点附近的指数矩。对每个时间隙乘 $v_j^{m_j}/m_j!$ 再积分，首段给 $(\alpha C)^{m_0}H$，其余段各给 $(\alpha C)^{m_j+1}$。结果与[停时有序公式 (1)](order.md)相同。用矩唯一性得到 (3)，再作线性组合。

## 后验混合的解释

若 $S<T$，用[格点历史的下一位置](../transport/process.md#真实停止记录与下一处被时钟看见的位置)记 $Y=X_S$。平滑终点先验 $g$ 可取为在 $D$ 内处处为正、在边界无限阶消失并在球外为零的函数；上文仍然适用，取内部紧支逼近即可。如果所保留的样本上 $S<T$ 几乎处处，则
$$
          H(b)=\int_{\overline D}\frac{G(y-b)}{(Gg)(y)}
                                  \,\mathbb M_{fg}(E,\ Y\in dy) .
                                                                    \tag{4}
$$
事实上同一个终点后验按该文是真实下一位置的 $\Gamma_y$ 混合，(1) 给出其密度。对首次到达固定面且停点在 $D$ 内部的记录，零剩余时间会迫使终点落在该面，由[末端反读](../clock/start.md)和终点有密度可排除。

即使不使用 (4)，(1)–(3) 已把每个可读事件后的全部时空占据矩写成同一个 $H$。用 (4) 时它们恰是以 $Y$ 为新起点的桥混合，须按 $1/(Gg)(Y)$ 归一。若 $Y$ 可能在 $\partial D$，可按 $G(Y-\cdot)$ 在球内的积分解释，先用正时间隙的有界测试或直接用有序矩。这里仍允许 $Y$ 与物理步列的停止点不同。即使二者不相同，只要此前没有可读到的后段定标时间，(1)–(4) 并未要求两点间的格点段实际消失。
