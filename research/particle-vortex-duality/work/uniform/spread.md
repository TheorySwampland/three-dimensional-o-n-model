# 逐面净流使旋度平方保留更大的响应

**研究推导，待复核。** 改进[整层 Gram 配对](bridge.md)中用平均逼出横向差分的一步。使用逐面的绝对流量，一个半径仅 $O(m^{-1/2})$ 的平均已经足够。再利用各中间尺度的磁相关衰减，最终差分代价由 $m^5$ 改为 $m^{5/2}$，且对任意长传播中间的局域改动成立。

## 向量和命题

沿用[时间带上的长程比较](strip.md)，$m=\min(1,M(c))$。时间带为 $[-h,h]$，$C'$ 与 $c I$ 的差支在带内的有限边集，算子范数至多 $\delta$。记 $Q_W^\perp=[-W,W]^2$。令
$$
     h\delta\le a_0 m^3,\qquad n\ge 4h,\quad
                n\ge A_0 m^{-2},\qquad W\ge 20 n ,
$$
$a_0$ 足够小，$A_0$ 足够大。端点 $x,y$ 的时间分别为 $-n,n$，两个横坐标都在 $Q_W^\perp$。记 $V_W=|Q_W^\perp|$。以下对 $x,y$ 的求和一律只除以**一份** $V_W$。固定时间 $|t|\le h/2$，设
$$
             \mathcal H=H_{n+t}H_{n-t}.
$$

对每对端点，以两份 $C'$ 的[和差正核](bracket.md#冻结矩阵的序)构造向量。$b_u$ 是过 $u$ 的前后两根向上时间键之和。令
$$
      J_u^{xy}=(x-y,(b_u,\cdot)),\qquad
           P_u^{xy}=(2u-x-y,1),\qquad u\in\Pi_t.
$$
将 $P$ 在 $u_\perp\notin Q_{2W}^\perp$ 时置零。以 $\|\cdot\|$ 表对 $u$ 求和、对 $x,y$ 求和再除 $V_W$ 的直和范数。对 $J$ 只使用横向半径 $3W$ 内的值。令
$$
     E_t=V_W^{-1}
       \sum_{x,y}\sum_{\substack{u\in\Pi_t\\u_\perp\in Q_{3W-1}^\perp}}
                  \sum_{i=0,1}\|J_{u+e_i}^{xy}-J_u^{xy}\|^2 .
$$
则有
$$
              \boxed{\qquad E_t\ge a_1 m^{5/2}\mathcal H .\qquad} \tag{1}
$$
常数与带的横向面积和 $n$ 无关。$C'$ 下未要求逐面端口、Wick 或铁磁一访，只有对角参考模型用到这些输入。

## 把同点和移点配对分开

令 $\tau_z$ 是横向平移，取 $(\tau_zP)_u=P_{u+z}$。则
$$
     (J,P)\ge a_2 m\mathcal H,\qquad
     \left|\left(J,L^{-2}\sum_{z\in[0,L)^2}\tau_z P\right)\right|
                \le (C L^{-2}+C\sqrt{h\delta/m})\mathcal H ,
                    \qquad L\le W/2 .                            \tag{2}
$$
横向平均取整点，$L$ 为正整数。

先用未改动的冻结律。在 $w=u+z$ 属于 $P$ 的支撑处，内积的每个分量为
$$
        [w-y;(b_u,N)]_c G_c(x-w)
             +[x-w;(b_u,N)]_c G_c(w-y).                          \tag{3}
$$
$z=0$ 时各项非负，由[过点流下界 (2)](bridge.md#正向过点流的一次插入)及其反射式。该处磁二点差的非负性也可直接由过点反射的同侧比较得到。取 $x$ 在 $Q_{\lfloor W/2\rfloor}^\perp$，先对整层 $u,y$ 求和，下界为
$$
  a\big[
      H_{n+t}(H_{n-t-1}-H_{n-t+1})
          +H_{n-t}(H_{n+t-1}-H_{n+t+1})\big]
                      \ge a' m\mathcal H .
$$
把 $u$ 与 $x$、$y$ 与 $u$ 的横向距离都限制在 $W/4$，仍在允许范围内。所失部分由[逐点一次流界](strip.md#长程一次流的稳定性)和 $G_c(z)\le e^{-M|z|_\infty}$ 支付。任一层时差 $j\le 2n$ 时，横向距离 $\ge W/4$ 的尾除以 $H_j\ge e^{-Mj}$ 至多 $C(W+m^{-1})^2 e^{-M(W/4-2n)}$，可使之远小于 $m$。由此得到第一式的冻结版本。

平均时固定 $w,x,y$，对 $u$ 逐点求绝对值后求和。$b_u$ 位于两张相邻半整面上。由[冻结的逐面绝对净流 (1)](ward.md#冻结整数流的端口与两个流)，(3) 的这份总和至多 $4 G_c(x-w)G_c(w-y)$。再对 $w,x,y$ 求和，除 $V_W$ 后至多 $4\mathcal H$。这就给第二式的 $L^{-2}$，无需先估计 $\|J\|$。

换回 $C'$，对固定横移 $z$，(3) 的变动在直和求和后至多 $C\sqrt{h\delta/m}\,\mathcal H$。确实对每个 $w$ 固定 $u=w-z$，先对 $x$ 及 $y$ 分别用[带内层和与一次流 (2)、(4)](strip.md#长程一次流的稳定性)，再用 $w$ 至多 $C V_W$ 个。取 $a_0$ 足够小，得到 (2)。

## 二进平均的范数

记 $\mathcal B_l=l^{-2}\sum_{z\in[0,l)^2}\tau_z$。有
$$
                    \|\mathcal B_l P\|^2\le C l^{-1}\mathcal H
                          \qquad(1\le l\le W/2).                   \tag{4}
$$
设 $G_+$ 表带内全升 $\delta$ 的磁二点。对支撑内两点 $u,w$，按[矩阵序](bracket.md#冻结矩阵的序)和指定端 Wick，
$$
   (P_u^{xy},P_w^{xy})=z(u+w-x-y)z(u-w)
       \le G_+(u,w)\big(G_+(u,x)G_+(w,y)+G_+(u,y)G_+(w,x)\big).
$$
先求 $x,y$ 得至多 $C\mathcal H G_+(u,w)$。固定 $u$ 时，
$$
          \sum_{w\in\Pi_t,\ |w-u|_\infty\le l}G_+(u,w)
                \le C l+C(h\delta/m)H_0\le C'l .
$$
确实按[时间带层和](strip.md#层和的积分不等式)先换为全格冻结 $c$。由[磁盒和轴值](ward.md#同一批尺度)中的比较 $G_c(x)\ge g(|x|_1)$ 及 $X_L\le C L^2$，有 $g(L)\le C/(1+L)$。结合 $G_c(x)\le g(|x|_\infty)$ 即得层内线性增长界。平均核的自卷积各系数至多 $l^{-2}$，再对 $u$ 求和并除 $V_W$，得 (4)。

## 收回一半平均损失

取二的幂 $L\asymp m^{-1/2}$，比例常数足够大。由 (2) 及 $a_0$ 足够小，
$$
             |(J,P-\mathcal B_L P)|\ge a_3 m\mathcal H.
$$
另一方面，$\mathcal B_{2l}$ 为 $\mathcal B_l$ 与其沿两个方向各移动零或 $l$ 步的四个平均的算术均值。每次平移移到 $J$ 上，沿路逐步作差，涉及的坐标都在 $Q_{3W-1}^\perp$ 内。按 (4)，
$$
     |(J,(\mathcal B_l-\mathcal B_{2l})P)|
              \le C l\sqrt{E_t}\,\|\mathcal B_l P\|
              \le C\sqrt{l E_t\mathcal H}.
$$
对 $l=1,2,\ldots,L/2$ 中的二次幂求和，右侧至多 $C\sqrt{L E_t\mathcal H}$。这就给 (1)。核心是 (3) 的面流求和与 (4) 的中间尺度范数同时保留。
