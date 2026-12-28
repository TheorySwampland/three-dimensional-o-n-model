# 内外两端必须各付半个最高矩

**研究推导，待复核。** 三维零场临界自由 XY。取[反例列 (1)](velocity.md#先选反例列)，$L=\log(\mathrm e/d)$，$Q$ 为其基点，$P$ 为全格真实联合律，$q_j,p$ 表实际字母边缘和同一份正驻定参照。$\rho\ge2$ 来自该列。先记下所用的反向上盖。

## 反向高度

给定任意预定有限能带上端，对每一条非磁轨道 $O$ 的正底列 $W_O$，任意 $\epsilon,\delta>0$，有
$$
   |W_O(t)^*G|\le \delta m^*_{e^t}(G)
                  + C_{\epsilon,\delta} d^{\rho/2-\epsilon}
                                                \|G\|_\infty         \tag{1}
$$
在各固定倍 $L$ 的时间窗口及其所需的固定偏移上成立。$m^*=\|G/u_r\|_\infty$ 如[对偶空间](../extended/ray.md)，$u_r$ 是四倍自由壁边缘相对真实壁的密度。这里只对真角外读数的壁预测应用此式。底能不超过三已经有[共同移动后的反向估计 (2)](../extended/reverse.md#结论)。其余能量由[中心下降方程](../extended/descent.md#任意非磁轨道的反向读数)给出。

任给 $\omega>0$ 很小。对 $0\le G\le1$ 支在半宽 $H$ 的壁外部，传入到 $s=Hd^{\omega}$ 的壁有
$$
             m^*_{s}(G_s)\le C_{\epsilon,\omega}
                               \big(P(G)+d^{\rho/2-\epsilon}\big).
                                                                    \tag{2}
$$
$G_s$ 为真实的条件预测，壁和位置按严格余量取整。
直接用[两向真预测 (1)](../extended/egress.md#成对的两项估计)取任意足够大的空间幂 $A_0$ 使 $A_0\omega>\rho$，因初始 $m_H^*(G_H)$ 有界，余下速度项用[完整速度](velocity.md#真实速度)并预留一半 $\epsilon$ 即可。

## 选一对事件

任取充分小的固定 $x>0$，$H=b^k$ 取在 $d^{-x}$ 与 $b d^{-x}$ 之间。在前述反例列上存在两个事件 $V,G$，长度在第一个事件所读的细层上计。$V$ 是半宽 $r=d^{-o(1)}$ 的局部字母检验，$G$ 在同心半宽 $H$ 之外，允许独立私有资料。它们满足
$$
 \begin{aligned}
           q(V)&\le d^{\rho-o(1)},\qquad
                      p(V)\le d^A q(V),\\
           P(G)&\le d^{\rho-o(1)},\qquad
                      P(VG)\ge H^{-3}d^{\rho+o(1)} .
 \end{aligned}                                                       \tag{3}
$$
$A$ 任意预定，允许缓慢趋于无穷。(3) 本身无需 (1)。

由[最高矩恢复 (4)–(7)](../sixshell/excess.md#从对数盒回到原权)，在 $\mathscr L$ 倍数的时间和空间盒内有一枚实际端双重正尾质量至少为 $c d^\rho$。确实若某个子列上相应最大质量是 $o(d^\rho)$，则 $d=D_i\le C|x_i-z_i|+o(d)$，与所取列矛盾。令其中[细端的高比触发](../analytic/localpeak.md#最高混合矩的一种必要触发)为 $\Gamma$。对任意充分小的固定 $\delta$，那里的空间幂取得足够小时有
$$
                c d^\rho\le q_j(\Gamma)\le d^{\rho-\delta/10},
                \qquad p(\Gamma)\le d^{1/20}q_j(\Gamma).
$$
$c$ 可依赖参数。在[多层放大 (1)](../sixshell/amplify.md#结论)中把原来的 $x$ 取为本页 $2x/3$，$\delta$ 及放大后小盒宽度的幂 $w$ 都可再取小。故在细 $k$ 步的同一批样本上，除去 $o(d^\rho)+o(1)q_j(\Gamma)$ 外，$\Gamma$ 必与某只半宽 $\lceil d^{-w}\rceil$、对数比大于 $A L$ 的盒同时发生。其中心至多 $C H^3 d^{-3\delta}$ 选法。取联合质量最大者，记高比事件为 $V$。其实际概率至多 $C(1+d^{-w})^{4\rho} d^{\rho-o(1)}$，直接用本层混合距离即可。
将 $\Gamma$ 的末位中祖先碰到该中心半宽 $2H$ 的格胞投掉，取所有续字的最大值 $G$。只投掉固定数目，按[末层正底](../precision/double.md#与一枚镜像相碰) $P(G)\le C q_j(\Gamma)$，且 $P(VG)\ge P(V\Gamma)$。先对固定参数在反例列上取充分晚的时刻，再对角选 $\delta,w\downarrow0$ 和 $A\uparrow\infty$，保持这些估计的对数损失是 $o(L)$ 即得 (3)。所有时刻只离原峰心 $O(L)$，可以将为直接使用的距离上盖所留余量按每份固定参数预选。

## 真实内壁的全部中间尺度

固定 $0<\theta<x$，在 $s\asymp d^{-\theta}$ 记 $W_s=E_P[V\mid S_s]$。有
$$
       \boxed{\qquad
        P(V)=d^{\rho+o(1)},\qquad
        m_s(W_s)=s^{-3}d^{\rho/2+o(1)},\qquad
        m_s^*(G_s)\ge(s/H)^3 d^{\rho/2+o(1)} .
                        \ \text{的下界}.
       \qquad}                                                      \tag{4}
$$
$m_s(W_s)$ 的结论在 $\theta$ 的每个紧内区间上一致。$x$ 预取 $x<\rho/100$。
先选 $\eta,\omega>0$ 极小，$u=H d^\omega$，取 $\theta<x-\omega$。从 $s$ 到 $u$ 用[三以下的余项 (1)](../equator/remainder.md#内侧的分解)，取 $\alpha=3-\eta$。在该处先投到 $s$ 壁不改变 $P(V)$，又 $0\le W_s\le1$。用 (2) 配余项，
$$
 \begin{split}
       H^{-3}d^{\rho+o(1)}
            &\le P(V G)\\
            &\le C L P(V)P(G)+
               C(s/u)^{3-\eta} m_s(W_s)
                           \big(P(G)+d^{\rho/2-\epsilon}\big)+d^M .
 \end{split}                                                        \tag{5}
$$
此处 $\omega$ 固定后可取任意 $\epsilon>0$。第一项和任意足够大的固定 $M$ 所给项都可吸收。故
$$
                m_s(W_s)\ge s^{-3}
                    d^{\rho/2+\epsilon+3\omega+x\eta+o(1)} .
$$
令三个数分别趋零即得下界。不需对一般 $G$ 在 $s$ 壁已知三次空间幂。

另一方面在 $l=d^{-\gamma}$ 起步，$0<\gamma<\theta$，$m_l(W_l)\le C\sqrt{P(V)}+d^M$ 由[单镜传递 (4)](../equator/remainder.md#一枚外部乘子)。再在 (5) 所用的同一幂下从 $l$ 传至 $s$，得
$$
              m_s(W_s)\le C L P(V)+
                         C(l/s)^{3-\eta}\sqrt{P(V)}+d^M .
$$
首项是已证下界的严格小量。由 (3) 及 $\gamma,\eta$ 可任意小，得 $m_s$ 同阶上盖，同时反解出 $P(V)\ge d^{\rho+o(1)}$。最后 $P(VG)=P(W_sG_s)\le m_s(W_s)m_s^*(G_s)$ 给 (4) 最后一项。

这说明在反例窗口中，可以先要求驻定端的同一份小盒事件达到任意高幂的小量，再在实际端取得近 $\rho$ 次的概率。两端间的联合概率上盖[近临界余项 (1)](../extended/gasket.md#配对上界)在这一对事件上只差任意小的指数。
