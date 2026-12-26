# 两枚联合纪录之间的普通桥分数阶占据

**研究推导，待复核。** 三维最近邻临界自由 XY，$\beta_\chi$。以下把[普通桥的分数阶占据](../pressure/mass.md)用在两端任意相隔的联合纪录上。不要求全格距极限或二荷盒和的增长界。用[单段延拓](chain.md)中的 $U_s,\Theta_s,A_s,B_s$，取
$$
             s=2^i,\ R=2^j,\qquad i,j\in\mathcal E,\qquad s\le cR
$$
其中 $c>0$ 固定充分小。普通桥端点 $a,b$ 距 $o$ 在 $[c_0 R,C_0 R]$，允许相同。$\mu_{ab}$ 未归一，$T_x$ 是实际时间，$D$ 是包含在 $o+Q_{s/4}$ 中的格点集合。令
$$
            n=|D|,\qquad T_D=\sum_{x\in D}T_x,
                         \qquad \Lambda=n b_s.
$$
则某个固定 $\kappa>0$ 使 $0<t\le1$ 时
$$
  \boxed{\qquad
       \int \min(T_D,t\Lambda)\,d\mu_{ab}
                            \lesssim n a_R b_R\,t^\kappa .
       \qquad}                                                     \tag{1}
$$
因此当 $1-\kappa<p\le1$，
$$
        \int T_D^p\,d\mu_{ab}\lesssim_p
                         (a_R b_R/b_s)(n b_s)^p .
$$
最后一式直接分档。近端时间和设阈值的体积无需下界。

## 一次截断保留两段的比

在取定的 $s$ 有
$$
                 U_l\lesssim \Theta_s(l/s)^\epsilon
                         \qquad(1\le l\le s).                      \tag{2}
$$
这是[全部过去的点裂](../axis/scale.md#跨过没有纪录的区间)的同一选择。具体地，取小的固定 $\nu>0$，$t_0=s(l/s)^\nu$。若 $[l,t_0]$ 有真二荷纪录 $k$，则 $U_l\le\Theta_k\lesssim\Theta_s(k/s)^\delta$，用[联合纪录历史 (1)](slope.md)。否则取 $l$ 以前的最后一个真二荷纪录 $k$。则 $B_{t_0}\asymp(k/t_0)^\rho B_k$。由
$A_k\lesssim(s/k)^{2-\alpha} a_s,\ A_{t_0}\gtrsim(s/t_0)a_s$，
$$
        \frac{\Theta_s}{\Theta_k}\gtrsim
        (t_0/k)^{\rho-2+\alpha}(t_0/s)^{1-\alpha}
           \gtrsim (l/k)(s/l)^{1-\nu(2-\alpha)} .
$$
代入 $U_l\le(l/k)\Theta_k$ 得 (2)。参数可缩小到同时满足两种情形。

置 $y=o+s e_1$。对 $x,w\in D$，$l=r(x,w)$，有
$$
 \begin{aligned}
     C(x+w-a-b)&\lesssim a_R^2
                  \frac{\Theta_s}{\Theta_R}(l/s)^\epsilon,\\
     C(x+w-b-y)&\lesssim a_R a_s (l/s)^\epsilon .
 \end{aligned}                                                       \tag{3}
$$
这里用[同号内腿增益 (3)](chain.md#用距离链保留真实分母)的距离链证明。在第一行取分母 $\Theta_R$，第二行取 $\Theta_s$。因为对应两端都在合格半径的固定倍率上，一访与普通二点之比依次至多 $C/\Theta_R,C/\Theta_s$，位移取该合格半径的固定小倍数即可，见[共用有效半径](../axis/radius.md#对任意远端的推论)。因此证明中不用把分母改小成 $\widetilde\Theta$。再代入 (2) 即得。将 $w,y$ 作为一对，用 $U_{r(w,y)}\lesssim\Theta_s$ 同理有
$$
                C(w+y-a-b)\lesssim a_R^2\Theta_s/\Theta_R .
$$

从 $2x+w-a-b-y$ 与 $x-b$ 的[差向开迹](../../large-charge/dipole.md#输入和交换)中剩余的一枚 $x$ 出发，
$$
  \begin{aligned}
      C(2x+w-a-b-y)G_{xb}
       &\le C(x+w-b-y) C(2x-a-b)\\
       &\hspace{6mm}+ C(x+w-a-b) C(2x-b-y) .
  \end{aligned}
$$
由[单远端 (2)](../drift/occupation.md#本地数据)，两项末因子分别至多 $C a_R b_R$、$C a_R b_s$。除以 $G_{xb}\asymp a_R$ 得
$$
           C(2x+w-a-b-y)\lesssim
                           a_R b_R a_s(l/s)^\epsilon .             \tag{4}
$$

## 删路以后只看一枚探针

在实际桥后以 $G^*$ 记余图普通二点，保留两端的真实振幅。由[删路的二点损失及标记 (2)–(3)](../pressure/mass.md#在原测度保留一条配对)，
$$
 \begin{aligned}
    \int(G_{wy}-G^*_{wy})\,d\mu_{ab}
                 &\lesssim a_R^2\Theta_s/\Theta_R,\\
    \int T_x G^*_{wy}\,d\mu_{ab}
                 &\lesssim a_R b_R a_s(l/s)^\epsilon .
 \end{aligned}
$$
该处第一步只用指定配对和 Ginibre。幂次输入已分别由 (3) 后的估计和 (4) 替换。$G_{wy}\ge c_1 a_s$。在 $D$ 中取直径 $h$ 的覆盖分区，每块一枚代表 $w$，总数至多 $C(s/h)^3$。至少一个代表有 $G^*_{wy}<c_1 a_s/2$ 的质量至多 $C(s/h)^3 a_R b_R/b_s$。其余记录上对每个 $x$ 用其代表及第二式。由此
$$
      \int\min(T_D,t\Lambda)\,d\mu_{ab}
         \lesssim n a_R b_R\left[t(s/h)^3+(h/s)^\epsilon\right].
$$
取 $\kappa=\epsilon/(3+\epsilon)$。若 $s\, t^{1/(3+\epsilon)}\ge1$，取 $h$ 为它向上取整，得到 (1)。否则由[单份一访](../../switch/visit/ordinary.md)，命中 $D$ 的质量至多 $C n a_R b_R$。而 $t\Lambda\le C t s^3\le C t^\kappa$，同样得到 (1)。

特别，按时间标记并要求从标记至终点留在 $D$ 的**累计**时间至多 $t\Lambda$，每条步列上的标记长度恰为 $\min(T_D,t\Lambda)$。反读同样成立。这给单侧累计时间的下尾，尚未限制在首次离开较大盒之前。
