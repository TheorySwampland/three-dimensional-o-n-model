# 同一份原格壁上的两向振幅都在半阶

**研究推导，待复核。** 接[临界可见的真壁列](active.md)。在 (1) 给出的任一轨道 $O$ 上固定 $\chi\in O$，$D=3$。记 $R=e^t$，$t-s$ 在 $[xL,yL]$，$0<x<y$ 固定，$\gamma=\rho/2$。按[两份正底的原格壁分布 (2)](../pairball/wall.md#两端)使用中心点和远点，尺度单位取 $R$，本壁半径一。写
$$
   F=E_P[Z_\chi(0)\mid S_R],\qquad
       G=J^6 E_P[Z_{\bar\chi}(J e_3)\mid S_R],\qquad
                              d\mu=FG\,dP .
$$
各 $Z$ 是正点制备，缩宽及 $J\to\infty$ 均在每次先送原格之后。各项可沿共同超滤对角取。特别 $F,G\ge0$，
$$
              m_R(F)\le C,\qquad m_R^*(G)\le C,\qquad
                         P(FG)\longrightarrow1 .
$$
所有振幅事件都是原格事件。没有把壁上的函数认作球面芽。

## 同一对壁可以取真一阶和上确界

存在同壁的非负函数 $F',G'$ 满足
$$
 \boxed{\begin{aligned}
       m_R(F-F')+m_R^*(G-G')&\longrightarrow0,\\
                        \|F'\|_\infty+\|G'\|_\infty
                                         &\le d^{-\gamma-o(1)},\\
                                  P(F'+G')&\le d^{\gamma-o(1)} .
 \end{aligned}}                                                       \tag{1}
$$
第一行只说可在两端相应的壁范数中任意逼近。因此第二、三行是对改过的代表给出的上盖。

内侧直接用[单个正底的实现 (4)](active.md#任一单荷及激发)。对外侧，先固定 $J$ 充分大，在 $J e_3$ 处一张固定小壁上以该式换入 $Y_{\bar\chi}$，令 $G'=J^6 E_P[Y_{\bar\chi}\mid S_R]$。其误差对任意 $m_R(X)\le1$ 的配对都是 $C J^6$ 乘远处小壁的 $m$ 误差，因两份四倍盒可同时切出。$J$ 固定时可把误差取得任意小。用[远点的内壁强对偶 (6)](../pairball/exterior.md#作为内壁上的强对偶界)及共同的[振幅比较 (4)](../pairball/median.md#逐时刻的正分布与共同的比较)，当 $J$ 足够大时这也给无穷远探针的任意精度。真实预测的上确界及一阶收缩，故 $J^6$ 只是固定常数。每一精度先定 $J$ 再定小壁误差及原格门槛，其后取对角列即得 (1)。

相应地，对任意 $m_R(X)\le1$ 的实读数，无穷远行可按任意 $\delta,\eta>0$ 以
$$
       \delta+C_{\delta,\eta}
                 \min\{ d^{-\gamma-\eta}P|X|,\quad
                          d^{-\eta}\sqrt{P|X|^2},\
                          d^{\gamma-\eta}\|X\|_\infty\}
$$
上盖。这里 $X$ 在壁上读，给任意精度使用 (1) 及真配对。它和[反方向的三种估计](active.md#真二阶的读数)可以在同一半径同时用。

## 两端律的集中

对每个 $\eta>0$ 有
$$
    \boxed{\qquad
                \mu\!\left\{F,G\in
                  [d^{-\gamma+\eta},d^{-\gamma-\eta}]\right\}
                                      \longrightarrow1 .
          \qquad}                                                   \tag{2}
$$
确实 $\mu'=F'G'\,dP$ 与 $\mu$ 的总变差趋零，用两份壁上界和 (1) 即可。对 $\mu'$，上尾由 (1) 为零，下尾如
$$
      \mu'\{F'<d^{-\gamma+\eta}\}
                  \le d^{-\gamma+\eta}P G'\le d^{\eta-o(1)} .
$$
反向相同。改回原函数，例如
$$
        \mu\{|F-F'|>F/2\}\le 2m_R(F-F')m_R^*(G)\longrightarrow0 .
$$
另一端同理，先把 $\eta$ 减半即得 (2)。有限多张固定比例的壁亦可在同一两端联合律下使用，因为[两张中间壁的真实边缘](../pairball/wall.md#移动一个端点)由真角分隔给出。需要平移端点时须另按该文预留位置误差。

可取同一事件 $A$ 使 $\mu(A)\to1$，逐样本在 $A$ 上有 $F,G=d^{-\gamma+o(1)}$，于是
$$
                            P(A)=d^{\rho+o(1)} .
$$
又对任意原格壁事件 $E$ 及 $b>0$，若 $P(E)\le d^{\rho+b}$，则 $\mu(E)\to0$。这是用 (1) 的模界对 $\mu'$ 先证再转回。特别 $u_R$ 与内切权 $v_R$ 的振幅在 $\mu$ 下也均为 $d^{-\gamma+o(1)}$。下界用双壁的 $F\le C v_R,\ G\le C u_R$。上界用 $P(u_R v_R)\le C$，例如
$$
       \mu\{u_R>M G\}\le C M^{-1}P(v_R u_R),
$$
另一项同理。该结论只描述这份出现的正底在其两端律下的振幅，不声称两删边密度在整个双切图上处处接近。
