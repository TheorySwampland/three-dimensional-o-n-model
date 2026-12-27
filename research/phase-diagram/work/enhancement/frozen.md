# 无易轴抽取平面，再加条件易轴的小场响应

研究推导，待复核。三维最近邻 $N=4$，$m_*(\beta)=0$，$\beta\in\mathcal D_4$。取 $0<q<\beta$，在偶周期 $\Lambda$ 上用
$$
     \beta\sum_{ij}P_i\cdot P_j+(\beta-q)\sum_{ij}Q_i\cdot Q_j,
                 \qquad P_i=(X_i,Y_i),\quad Q_i=(Z_i,W_i).
$$
记 $a_i=|P_i|^2$，表律为 $\lambda_{0,q}^\Lambda$，令 $\lambda_q$ 为任意周期局部聚点。保持这张表不动，在活动圆周上用
$$
    \beta\sum_{ij}\sqrt{a_i a_j}\cos(\theta_i-\theta_j)
                    +\sum_i(u X_i^2+h X_i),
             \qquad X_i=\sqrt{a_i}\cos\theta_i,
                          \quad u,h>0 .
$$
以 $g_x(a;u,h)$ 记自由穷竭的 $X_x$ 均值。先前的[真实易轴](passive.md)在抽表时也有易轴。本页的抽表不含 $u,h$。

## 结论

对任意固定 $q,u>0$ 在上述范围内，存在 $d>0$ 使每一处 $x$ 都有
$$
   \boxed{\qquad
       \lim_{h\downarrow0}
           \frac{\log\lambda_q(g_x(\cdot;u,h)^{-d})}{\log(1/h)}
                 =0 .
        \qquad}                                                      \tag{1}
$$
同一式在充分大周期上也成立，依次先取周期上极限再撤场。因而 $\lambda_q$ 几乎每张表上 $g_x(a;u,h)\ge h^\epsilon$ 对所有充分小 $h>0$ 同时成立，$\epsilon$ 为任意正数。取二进场、Markov 与 Borel–Cantelli，再用单调性即可。特别几乎每张表上条件纵向零场自由磁化率在每个点都发散。确实 $g_x$ 不超过 $h$ 乘这个行和，可在固定表的活动圆周上用[第一次通到场的分段](../disorder/band.md#读一条带标记的路)，取下末端场腿并删去场对前段真空比的抑制。只需对可数稠密 $u$ 和所有点取交，再用 Ginibre。这里尚未证明撤场后极限为正。

## 先证平均下界

先在偶周期上，$g_x^\Lambda$ 是上述条件模型的全周期磁化。置
$$
     F_\Lambda(t,q,h)=\lambda_{0,q}^\Lambda g_x^\Lambda(a;t,h).
$$
证明任意 $0<q\le\beta/2,\ 0<t\le1,\ \rho>0$ 固定时，对所有充分小 $h$ 和随后充分大周期，
$$
                  F_\Lambda(t,q,h)> h^\rho .                        \tag{2}
$$
若有反例，取 $h$ 很小、周期足够大，令 $l=(h/2)^3$，$p=l^{1/3}$。则对所有 $t/4\le z\le t/2$，
$$
      F_\Lambda(z,q,2l+p)\le h^\rho\le l^{\rho/4}.
$$
只需取 $0<\rho<1$。对[单用被动块的上尾 (3)](passive.md#不动活动平面的上尾比较)取 $R=l^{-\rho/4}$，$B=16/\rho$，抽表的单点参数 $s=0$，减键从零到 $q$。因此对某个 $0<\epsilon<1/3$ 和任意点 $j$，
$$
      \lambda_{0,0}^\Lambda
       \{g_j^\Lambda(a;z,2l+p)/\sqrt{a_j}\ge l^\epsilon\}\le l^4 .
$$

套用[固定表上的标记揭示 (11)](../disorder/four.md#独立标记决定的事件)，将 $X_i^2$ 的系数从 $t/4$ 连续调到 $t/2$，这一步始终按 $\lambda_{0,0}^\Lambda$ 抽表。记 $U_\Lambda(z)=\int_l^{2l}F_\Lambda(z,0,v)\,dv$。所得式子仍是
$$
     c l^{3/2}\le U_\Lambda(z)
        \le C l^{5/3}+ C l^4
                           + C l^\epsilon(U_\Lambda+\partial_z U_\Lambda).
$$
具体地，所引文 (3) 在一张表上成立，(5) 只用单坐标条件密度及条件角协方差的幂级数，因而在不含 $z$ 的抽表律下仍成立。(6) 中的额外抽表律导数现为零。坏事件先对起点求和再在小场段积分，原样用 (3) 第二式。下界只用各向同性点的[盒和与压强割线 (8)](../disorder/four.md#同一读数的下界)。吸收后 $\partial_z\log U_\Lambda\ge c l^{-\epsilon}$，沿该固定区间积分与 $c l^{3/2}\le U_\Lambda\le l$ 矛盾。这就证得 (2)。更大 $q,t$ 用两个参数的单调性即可。

## 送到自由图

在周期上，先对 $q/2$ 用 (2)，再由[正矩转负矩 (1)](negative.md#结论)，对 $q$ 即得 (1) 的全周期版本。现在将周期换为自由极限。对定表的任一自由小盒 $D$，$g_{D,x}(u,h)$ 随图扩大而增加，且定点的偶周期图和全格自由图均在此内盒读数以上。要给逆矩取上界还须控制截断。

以 $D$ 为边长 $R$ 的立方体，场从 $h/2$ 加至 $h$。对周期完整角图及删掉 $D$ 与外部间全部边的图，只在 $D$ 内作这个加场，外部保留 $h/2$。两次增压之差至多为 $C R^2$，均值随同向场不减，故逐表有
$$
       \sum_{x\in D} [g_x^\Lambda(u,h/2)-g_{D,x}(u,h)]
                                       \le C R^2/h .
$$
更直接地，对 $h/2\le v\le h$，完整图内部均值减去断边图的内部均值非负，且至少为 $[g_x^\Lambda(u,h/2)-g_{D,x}(u,h)]_+$。积场并除以段长即可将上式左端各项都取正部。因而按周期律抽表并利用平移不变性，令 $B=x+Q_R$，有
$$
   \lambda_{0,q}^\Lambda
     [g_x^\Lambda(u,h/2)-g_{B,x}(u,h)]_+\le C/(R h).                 \tag{3}
$$
事实上内盒内每个点的半径 $R$ 中心盒都包含 $D$。

故对任意固定 $A$，有界截断 $g\mapsto\min(A,g^{-d})$ 是 Lipschitz 递减函数。按 (3) 先比较截断的期望，先送周期到所选聚点，再送 $R$ 到无穷，最后撤去 $A$。自由图负矩不超过周期 $h/2$ 处负矩的上极限，证明 (1)。同一方法也表明 (2) 在 $x+Q_R$ 的自由图上保持，取 $R\ge h^{-2}$ 和足够小的 $h$ 即可，可略缩 $\rho$。
