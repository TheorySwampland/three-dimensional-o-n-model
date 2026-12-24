# 删去整盒的配分比必须按幂增长

研究推导，待复核。三维最近邻 XY，$0<\beta\le\beta_c$，取零磁化的平移不变参考态 $\pi$ 和任意 Gibbs 态 $\eta$。$G(x-y)=\pi(C_{xy})$ 为点积二点。取[严格幂](../xy/endpoint.md#结论)中的 $G(x)\le C(1+|x|_\infty)^{-p}$，$p>1$。按[开边判据](../interface/flow.md#结论)写
$$
        L_\eta(R)=
          \frac{\eta\exp(-\beta\sum_{e\cap R\ne\varnothing} C_e)}
               {\pi\exp(-\beta\sum_{e\cap R\ne\varnothing} C_e)}
$$
其中 $R$ 为任意非空有限点集。此比不小于一，随 $R$ 增大而不减。

## 结论

令 $x\sim y$，$d_{xy}=G(x-y)-\eta(C_{xy})\ge0$。一致于 $x,y$ 及 $r\ge2$，
$$
 \boxed{\quad
   d_{xy}\le 2\sqrt{L_\eta(x+Q_r)}
      \sum_{\substack{i\in x+Q_r,\ j\notin x+Q_r\\ i\sim j}}
                  \frac{\beta}{2}\, G(i-x) G(j-y)
       \le C r^{2-2p}\sqrt{L_\eta(x+Q_r)}.
 \quad}                                                              \tag{1}
$$
因此若 $\eta\ne\pi$，则存在 $c_\eta>0$ 使
$$
                L_\eta(Q_r)\ge c_\eta r^{4(p-1)} .                 \tag{2}
$$
若 $G$ 指数衰减则同一证明给指数下界。这里没有假定 $\eta$ 纯或能由某类边界逼近。

## 证明

以 $V=x+Q_r$ 应用[自由闭迹前缀 (5)](../../../ising-to-o-n/work/lee/phase/exterior.md#用自由闭迹作为参考)。首次出盒时已经削弱的点都在 $V$ 中，因此沿前缀的配分比至多为 $L_\eta(V)$。令 $E_V$ 表示由 $x$ 出发先离开 $V$ 再首次抵达 $y$，得到
$$
             d_{xy}\le 2\sqrt{L_\eta(V)}\,G(x-y)
                                         \mathbb P_{xy}(E_V).
$$
按[时间表示](potential.md#结论)分解第一次经过的出盒键 $i\to j$。在 $i$ 出发前的停留结束时切断，先前部分就是由 $x$ 走到 $i$ 且就地终止的一段。跳跃给 $\beta/2$，剩余部分从 $j$ 到 $y$，在已削弱的图上总权至多 $G(j-y)$，由自由图 Ginibre 及两端半径不超过一。先前一段放开首次出盒及不遇 $y$ 的限制，权至多 $G(i-x)$。中间配分比望远镜相消，具体核见[式 (4)–(5)](potential.md)。相加得 (1) 第一式，第二式直接数割边。这个推导也适用于任意含 $x,y$ 的有限 $V$。

若 $\eta\ne\pi$，由[最近邻读数的恢复](../../../ising-to-o-n/work/continuity/state.md)至少某条边的 $d_{xy}>0$。固定该边，用 $x+Q_{\lfloor r/2\rfloor}\subset Q_r$ 于充分大 $r$ 得 (2)。小半径减小常数即可。

## 由反射进一步提高指数

事实上把 $K(u)=\pi(z_0^2\bar z_u^2)$ 记为二次谐波。在 (1) 同一位置有
$$
 \boxed{\qquad
      d_{xy}\ \le\ C\sqrt{L_\eta(x+Q_r)}
                  \min\{G(2r e_1),\sqrt{K(2r e_1)}\} .
 \qquad}                                                           \tag{3}
$$
这里常数允许平移一格。确实从 $x$ 先离盒而未到 $y$ 的前缀必触及六个坐标面之一。[同一条前缀](../../../ising-to-o-n/work/lee/phase/exterior.md#用自由闭迹作为参考)可在普通开迹中读取，放宽至允许较早经过 $y$。对每个指定面在关于它反射对称的自由盒中应用[单份开迹的混合触面界 (1)](../../../ising-to-o-n/work/embedding/association/probe-mirror.md#混合界)，总质量上界为
$$
       \min\big\{G(x-\theta y),
           \pi(z_x z_y\bar z_{\theta x}\bar z_{\theta y})^{1/2}\big\},
$$
$\theta$ 为相应反射。对有限步的前缀先传极限，随后放开步数即可。将 $y$ 及其像各移动一格，由[带荷的三角乘积](../../../ising-to-o-n/work/infrared/charged.md)只付固定倍数。这证明 (3)。

因此 $\eta\ne\pi$ 时
$$
                         L_\eta(Q_r)\ \ge\ c_\eta r^{2p}.
$$
在 $[\beta_\chi,\beta_c]$ 上由[零融合](../../../ising-to-o-n/work/xy-threshold/zero.md)，还可将右侧常数改成趋于无穷的量。若 $\beta<\beta_\chi$，普通二点已给更强的指数界。因而[可调补开率 (3)](tilt.md#任意确定表)和[少量出容量 (2)](port.md#结论)中的 $4(p-1)$ 都可替换成 $2p$，并用小 $o$。
