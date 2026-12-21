# 只知内盒未动时，终点所在盒有一致的占时概率

**研究推导，待复核。** 取[相对三次矩](moment.md)中的三维临界自由 XY 和 $3/2<\rho<2$。设 $s$ 为二进半径且
$$
                       B(s)\le C_0 b_s,\qquad m_s=s^3 b_s .
$$
无需预设磁场高斯。在任意有限自由图 $0\le J\le\beta_\chi$ 上，要求 $Q_{Ls}$ 内的所有边保持原临界耦合，$L$ 为充分大固定常数，$w$ 在该盒之外。令 $E=Q_s$。$F=G^J$，$h_x=F_{wx}$，$h(E)=\sum_{x\in E}h_x$。

有常数 $\epsilon>0$，对所有这样的图与外端，
$$
 \boxed{\qquad
   \sum_{t\in E}\mu^J_{wt}\{T_E\ge\epsilon m_s\}
                             \ge\epsilon\,h(E).
       \qquad}                                                      \tag{1}
$$
若外端在一条已经开始的桥上，$Q_{Ls}$ 内还没有使用任何时间，同样可在已知全部前缀后应用。所需的是在 $E$ 中取等权的**终点先验**，故给定记录以后终点已按 $h_t$ 偏置。这里不把 $h_t$ 与全格到远端的二点作比较。

## 一条相反方向的平均值不等式

先有
$$
                  \min_{x\in E} h_x\gtrsim h(E)/s^3 .             \tag{2}
$$
由[合格壳比较 (3)](../../embedding/association/residence-power.md#结论)，$g_s\asymp X_s/s^3$ 且 $g_{6s}\gtrsim g_s$，$g$ 为点积轴值。由[自由小盒比较 (2)](../speed/arm.md#在入盒后作三角)，只保留 $Q_{Ls}$ 已有 $F_{xy}\ge G(x-y)/2\gtrsim g_s$ 于 $E$，取 $L$ 充分大即可。

令 $x\in E$，对外端 $w$ 与 $x$ 作[双副本开迹 (1)](../../switch/background.md#定理)，背景为零。用总质量 $h_x$ 的未归一测度。取 $Y=\sum_{y\in E}\mathbf1_{\{y\text{ 被访问}\}}/F_{xy}$，则
$$
               \int Y=h(E),\qquad
               \int Y^2\le4\sum_{y,z\in E}\frac{F_{yz}h_z}{F_{xz}}
                                  \lesssim s^3 h(E).
$$
第二式也覆盖对角项。Cauchy 给 (2)。这是[温度移位计算的 (3)](../../xy-threshold/dormant/harnack.md#开迹访问给出的上界)在当前壳尺度的用法，未移动温度。(2) 给出的是各点的下界，不含上界。

## 在原图的自由内盒中保住一次标记

选 $E$ 内三个边长固定正比例于 $s$、两两相隔至少 $cs$ 的小盒 $A,U,V$。有
$$
        \sum_{u\in V}\sum_{x\in A} H^J_{tu}(x)\gtrsim s^3 m_s g_s
                              \qquad(t\in U),               \tag{3}
$$
其中 $H^J_{tu}(x)=\langle z_x^2\bar z_t\bar z_u\rangle_J$。事实上全格由[有限桥三点 (1)](../../embedding/association/harmonic-bridge.md#结论)逐点得到。为换成自由 $Q_{Ls}$，在全格有限盒逼近中按普通桥实际时间读左侧。由[六面估计](../mirror/window.md#穿过窗口与绕开窗口)，离开 $Q_{Ls}$ 的路径质量在盒上极限至多为 $C g_{\lfloor Ls/2\rfloor}\lesssim g_s/L$，末步用[轴值最大相关比较 (6)](../../continuity/prediction.md#逐点的尺度比较)。在全格有限盒逼近中对 $t\in U$ 固定，$\sum_{u\in V}\int T_A^2\,d\mu_{tu}\lesssim s^3 g_s m_s^2$。确实，用[相对三次矩 (2)](moment.md)于外端 $t$ 与内集 $A\cup V$，各点与 $t$ 分离且内集满足 (1)，再用 Hölder 即得。故去掉出盒项损失至多 $C s^3 m_s g_s/\sqrt L$。

对其余项，删去 $Q_{Ls}$ 外全部边后，每条固定步列及实际时间的权只会增加。由[实际时间密度 (3)](../../os/vector/suffix.md#时间密度)，所用边强不变，配分比随外部边强不增，由 Ginibre 逐边微分即可。这样在自由 $Q_{Ls}$ 中得到 (3)，再用 Ginibre 加回 $J$ 的其余部分。这里直接比较实际时间的加权积分，避免把没有时间标记的误差除以 $b_s$。

## 把一枚端点换成任意外端

在 $x$ 处用[同号三角式 (3)](../../large-charge/collisionlimit.md#两条格点比较)，有
$$
    H^J_{tu}(x)h_x\le H^J_{tw}(x) F_{xu}+H^J_{uw}(x) F_{xt}.
$$
在 $A\times U\times V$ 上求和。左边由 (2)、(3) 至少为 $c\,s^3 h(E)m_s g_s$。右边用 $F_{xu},F_{xt}\lesssim g_s$，至多为
$C s^3 g_s\sum_{t\in E}\int T_E\,d\mu^J_{wt}$。于是
$$
  \sum_{t\in E}\int T_E\,d\mu^J_{wt}\gtrsim h(E)m_s,\qquad
  \sum_{t\in E}\int T_E^3\,d\mu^J_{wt}\lesssim h(E)m_s^3 ,
$$
第二式用[相对三次矩 (2)](moment.md)及 $B(2s)\le B(s)$。Hölder 给出 (1)。以上先取足够大的 $s$，有界小半径若不能选三盒，则由终点必到及最后一次参数的一致下界也得 (1)。

对已经开始的桥，在首次进入大盒的边上可在到达步停止，略缩有保证的未动盒使停止点在外。改图的附加外端半径同时乘于两侧，$E$ 内没有残余半径的归一问题。由此即使停止事件本身很稀少，只要终点窗位于未动区域，仍有相同的正比例下界。(1) 不保证占时发生于再次离开大盒之前，也不直接控制固定单点终端。
