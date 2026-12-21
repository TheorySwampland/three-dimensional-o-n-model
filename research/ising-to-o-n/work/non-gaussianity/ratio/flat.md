# 合格尺度的普通单臂在所有固定倍率有同一个比例

**研究稿，待复核。** 三维最近邻临界自由 XY，取[宽磁链](../branch/range.md)成立的磁高斯二荷合格列 $R$，取共同分离极限。这里包括 W 下[普通上纪录](record.md)及宽合格性时的所有单质量磁极限。记 $G_{\rm lat}$ 为原格点的普通二点，$G$ 为按 $g_R$ 定标的连续核，$P$ 为[普通无限单臂一访](../../xy-threshold/arm.md)。用 $q_R=b_R/g_R$ 及[磁链系数](../branch/identity.md) $\alpha>0$。

## 结论

令 $Y$ 为任一远端格点，写
$$
       h_Y(u)=
       \frac{\langle z_0^2\bar z_u\bar z_Y\rangle}
             {G_{\rm lat}(u)G_{\rm lat}(Y)},\qquad
       t(u)=P(u)/G_{\rm lat}(u),\quad t_R=t(Re_1).
$$
任给 $0<c<C<\infty$，$S_R=\{u:cR\le|u|\le CR\}$。令 $\mu,\nu$ 在 $S_R$ 上取概率权，最大单点权至多 $C' R^{-3}$，$h_Y(\mu)=\sum\mu(u)h_Y(u)$。则
$$
 \boxed{\qquad
        \sup_{Y\in\mathbb Z^3}\,
          \sup_{\mu,\nu}
                 |\sqrt{h_Y(\mu)}-\sqrt{h_Y(\nu)}|=o(\sqrt{q_R}),
        \qquad
        \sup_{u\in S_R}|t(u)/t_R-1|=o(1).
 \qquad}                                                           \tag{1}
$$
尤其没有对 $Y$ 的距离给上界，也允许 $Y$ 在近处。第一式对 $u,v$ 作平均是必需的，例如取 $Y=u$ 有一个同点项。抽取 $t_R/q_R\to\beta$ 后有
$$
        0<\alpha\le\beta<\infty,\qquad
        P(u)/b_R=\beta G(u/R)+o(1)\quad(u\in S_R).                  \tag{2}
$$
这里 $\beta$ 仅记单臂的比例常数。它与把两枚磁端都取在分离尺度内得到的 $2\alpha$ 尚未等同。若沿此列还有 $t(Y)/q_R\to0$，则 $h_Y(u)/q_R\to\beta$ 在 $S_R$ 上一致。

## 避开同点标签

把 $h_Y(u)$ 视作对称二次型 $h(u,Y)$。由[同号背景的半正定性 (2)](../../switch/background.md#同时对所有端点的矩阵不等式)，在有限带号测度中总质量为零的子空间上 $-h$ 半正定。对所有 $u,v$ 同时有 $h(u,v)\ge0$。若 $\mu,\nu$ 为任意两个有限支撑概率，对 $\delta_Y-\mu,\nu-\mu$ 作 Cauchy，得到
$$
   |h(Y,\nu)-h(Y,\mu)-h(\mu,\nu-\mu)|
       \le \sqrt{2h(Y,\mu)}\sqrt{-h(\nu-\mu,\nu-\mu)}.              \tag{3}
$$
这里用 $h(Y,Y),h(\mu,\mu)\ge0$。不能把 $\mu,\nu$ 都取成点质量直接得到 (1)，因为同号同点的格点三点实际是 $K$。

在 $S_R$ 内，由[磁链三点](../branch/identity.md)，只要 $|u-v|\ge\epsilon R$，就有一致收敛
$$
                          h(u,v)/q_R\longrightarrow2\alpha .
$$
另一方面，由[单臂三角式 (3)](../../embedding/association/three-shell.md#不同根的一次损失)及[合格壳比较 (3)](../../embedding/association/residence-power.md#结论)，有 $h(u,v)\le t(u)+t(v)\lesssim q_R$ 在全部 $S_R^2$ 成立，包括对角。故上述 $\mu,\nu$ 有 $h(\mu,\nu-\mu)=o(q_R)$、$-h(\nu-\mu,\nu-\mu)=o(q_R)$，因为距离小于 $\epsilon R$ 的部分两权乘积之和为 $O(\epsilon^3)$。

(3) 因而给 $|h(Y,\nu)-h(Y,\mu)|\le o(q_R)+o(\sqrt{q_R h(Y,\mu)})$，各小量与 $Y$ 无关。若两个值都小于 $q_R$，直接取根号；否则除以两根号之和。得到 (1) 第一式。

## 单臂的逐点极限

先在固定 $R$ 送 $Y$ 至无穷，则 $h_Y(u)\to t(u)$。由同一合格壳比较，$t(u)\asymp q_R$。故 (1) 第一式给 $t$ 在任意上述概率窗中的均值之差为 $o(q_R)$。

现任取 $u_R/R\to x\ne0$，用立方对称先取 $u_R$ 各坐标非负。[单臂位置比较](../../xy-threshold/dormant/cone.md#一个位移极限的向内锥)使 $P$ 在逐坐标增加绝对值时不增。若 $x$ 有零坐标，先以面对角反射从其最大坐标分出一小段到每个零坐标，再减小各非零坐标，可构成在 $x$ 的 $O(\epsilon)$ 邻域内、点数至少 $c_\epsilon R^3$ 的盒，其上均有 $P(v)\ge P(u_R)$。这一操作直接由同一位置比较给出。反向的盒只需各坐标增加 $[\epsilon R,2\epsilon R]$。在这些盒内及 $u_R$ 上 $G_{\rm lat}/g_R$ 一致为 $G(x)+o_{\epsilon\downarrow0}(1)$，先取格距极限。两盒的 $t$ 平均因此上下夹住 $t(u_R)$ 至误差 $o_{\epsilon\downarrow0}(q_R)$。对 $Re_1$ 同作，得 (1) 第二式与 (2) 的形状。

最后对分离的 $u,v$ 代入 $h(u,v)\le t(u)+t(v)$，给 $\beta\ge\alpha$。由 $|h_Y(u)-t(u)|\le t(Y)$ 得最后一句。
