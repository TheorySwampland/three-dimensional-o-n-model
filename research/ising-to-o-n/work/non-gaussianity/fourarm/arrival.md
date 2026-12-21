# 把两个荷二根的四个门槛同时换到一条普通桥

**研究推导，待复核。** 采用[迟返](return.md)的三维临界自由 XY、W、无纯接触、普通上纪录及共同极限。$x$ 正根、$y$ 负根都带两枚外腿。令 $P_R(t)$ 是 $x=0,y=8Re_1$ 时四个初段的实际时间均不超过 $t m_R$ 的有源概率，出界半径均为 $R$。以下先送自由盒，再送 $R\to\infty$。$N=R^3$、$g=g_R$、$b=b_R$、$m=m_R$。

## 一条桥上的四段

在定标坐标取 $U,V$ 分别为以 $0,8e_1$ 为中心、最大范数半径 $1/40$ 的小开盒。$V'$ 为同心半径 $1/20$ 的扩大盒。$D_X,D_Y$ 仍以这两点为中心，半径分别取 $1/3,1/3$。给普通桥 $\mu_{ac}$ 开两端 $a,c\in RV'$，以 $m$ 定标实际时间，$T$ 为全程，$X_s^R$ 为格点位置。在 $0<s<T$ 处保留 $X_s^R\in RU$ 的一枚时间标记。四个读数是

* 从标记向前后两端各走到首次离开 $RD_X$ 的时间；
* 从两端各走向标记到首次离开 $RD_Y$ 的时间。

取它们都至多 $t$ 的事件 $J_s(t)$，定义
$$
  W_{R,\delta}(t)=
   \frac{1}{\delta^3 N^2 g}
    \sum_{\substack{a,c\in RV'\\ |a-c|_\infty\le 2\delta R}}
         \int\!\int_0^T
               \mathbf1_{\{X_s^R\in RU\}}\mathbf1_{J_s(t)}
                                            \,ds\,d\mu_{ac}.         \tag{1}
$$
取 $W_\delta(t)=\limsup_R W_{R,\delta}(t)$。这是单条普通桥，桥的两端靠得很近，标记离两端有距离。全程没有生成两份独立的实际路径。去掉四个门槛后右侧一致有界，用切口三点上界即知。

## 结论

存在常数 $\zeta_0,\xi_0>0$。对任意 $0<\gamma<1$、$0<\theta<1$ 和充分小的固定 $\delta>0$，有
$$
 \boxed{\quad
       \limsup_R P_R(t)
         \lesssim_{\gamma,\theta,\delta}
          \left[\delta^{\zeta_0}
             +\big(W_\delta(2t)+\delta^{\xi_0}/t
                                      \big)^\theta\right]^\gamma.
   \quad}                                                          \tag{2}
$$
具体的 $\delta$ 依赖如下。设对固定 $\delta$，全部边长约 $\delta R$ 的格胞在[顶层比较](level.md#有限图结论)中可用同一个 $3/2<\rho<3$ 及同一个常数 $C_0$。则对 $0<\theta<(3-\rho)/\rho$，有
$$
       \limsup_R P_R(t)
          \lesssim_{\gamma,\theta,\rho,C_0}
           \left[\delta^{\zeta_0}+
             \delta^{-(1-\theta)}
                  \big(W_\delta(2t)+\delta^{\xi_0}/t
                                                \big)^\theta\right]^\gamma .
                                                                    \tag{3}
$$
这里 $t\in(0,1)$，固定 $\delta$ 即可先取 $R$ 上极限，$R$ 的起始门槛允许依赖 $\delta$。在[径向时间尺度](../passage/whole.md)另满足 $\Phi(d)\gtrsim d^{3/2}$ 于 $0<d\le1$ 时，(3) 的常数对固定的任意 $\theta<1$ 一致于所有小 $\delta$。事实上这时 $G(d)\asymp d^{-3/2}$，用该文的 $\Phi(d)\asymp d^3 G(d)$ 及上纪录上界；故
$$
      b_{\lfloor\delta R\rfloor}/b_R\longrightarrow
                        \sqrt{K(\delta)}\asymp\delta^{-3/2}.
$$
这里 $K$ 是连续二荷核，[磁链比较](../branch/identity.md#磁读数的全部后果)给 $\sqrt{K(\delta)}\asymp G(\delta)$。将普通上纪录处的 $b_l\lesssim(R/l)^{3/2+\xi} b_R$ 用在 $l\le\delta R$ 只会给 $\delta^{-\xi}$ 的损失，故还需说明顶层常数为何能一致。具体取 $3/2<\rho'<\rho$。由 $\delta$ 固定时的分离收敛，所有固定比率 $l/R\in[d_0,\delta]$ 的比较常数均可用同一个模型常数，其中 $d_0>0$ 任意固定。对 $l/R<d_0$ 用 $\rho'$ 的上纪录估计，再取 $d_0$ 小到 $d_0^{\rho-\rho'}\le\delta^{\rho-3/2}$ 即可。一般的固定 $\delta$ 则顶层比较常数允许依赖 $\delta$。

特别地，在这个短距条件下，若对某个 $a>0$ 有 $W_\delta(t)\lesssim t^a$ 于任意充分小的 $\delta,t$，则
$$
                \limsup_R P_R(t)\lesssim_{a'}t^{a'}
                              \qquad(0<a'<a).                      \tag{4}
$$
先取 $\delta=t^M$，$M$ 足够大使 (3) 中各误差幂超过 $a$，再取 $\theta,\gamma$ 足够接近一。(4) 是格距极限后的推论。即使 $a>2$，还需要格点一致性才达到[角流判据](../angular/threshold.md)。

## 停在负根小盒以前

先将 $x,y$ 都按 $RU,RV$ 平均，质量除以 $b^2$。[由窗到点 (2)](tail.md#一枚固定远端和远端窗口)的同一证明将该平均的 $\gamma$ 次幂用作原 $P_R(t)$ 的上界。这里两侧都用相同半径的初段向量，支撑、范数及剩余正间隙的界不变。两个盒的差向量在 $8Re_1$ 的一个较小固定邻域内各有至少 $cN$ 种分解，故可直接沿用该页的多项式插值。

把 $RV$ 分成边长 $r\asymp\delta R$ 的小盒 $D$，边长可取不超过 $2\delta R$。每个小盒外取一座同心大固定倍数盒 $\widehat D$，使[同点项控制](insert.md)只需其严格内部保持不动。$\delta$ 足够小时 $\widehat D$ 在 $RD_Y$ 内。两条链都从 $x$ 读至它们各自首次到达 $\widehat D$。前缀即使很长也不曾进入更内的小盒。要求两段各自

* 从 $x$ 出发离开 $RD_X$ 以前的时间至多 $t$；
* 从停止处反读到首次离开 $RD_Y$ 所费的时间至多 $t$。

到达步不读新停留，反读也不计该处尚未读的时间。记这批资料为 $F_D$。若原四个门槛成立，第二项却失败，则从 $y$ 反读时必已到过 $RD_Y$ 外再回到 $\widehat D$。这是[迟返 (1)](return.md#两根同号开链离开负根后的迟返)中的事件，取小的固定 $c_0$，小半径换为 $C\delta$。对 $x$ 固定可平移全部位置后把负根窗稍放大。故总损失至多 $C\delta^{\zeta_0}$。

按[两种终端 (3)](stop.md#首段的公共测度)用这两个停止。普通根闭迹凡是到过 $D$ 都能从两侧读到 $\widehat D$，所以三种拼接仍成立。关于改图磁窗亏损，[原证明 (4)](stop.md#改图的磁窗精度)仍只要两段未动 $D$ 且没有读取后续资料，固定 $\delta$ 时的误差为 $o_\delta(1)$。对 $x,D$ 固定，写 $n=|D|$ 以及
$$
      H_D=\frac1{n b^2}\sum_{y\in D}\mathcal M_{xy}(F_D),\qquad
      A_D=\frac1{n^2 b g}\sum_{a,c\in D}\mathcal N_{x;ac}(F_D).
$$
将[分层 (1)](level.md#有限图结论)按共同历史积分，取 $p'=p/(p-1)$。对任意 $L\ge1$ 得
$$
      H_D\lesssim
          L^{(1-\theta)p'}\,\frac{q_r}{q_R} A_D
           +L^{-\theta p'}\,\frac{b_r}{b_R}\sqrt\delta
           +o_\delta(1).                                           \tag{5}
$$
第二项用了[根闭迹碰小盒 (3)](volume.md#根闭迹碰到远处小盒)。固定 $\delta$ 后送 $R\to\infty$，两个比值分别至多 $C$ 和 $C\delta^{-3/2}$，由连续二荷比较和上纪录即可。$A_D$ 一致有界，两条同号普通终端即使贴近也由近腿上界控制。对 $D$ 以 $n$ 加权并对 $x$ 平均后，取 $L$ 平衡，得 $C\delta^{-(1-\theta)}$ 乘 $A_D$ 加权平均上极限的 $\theta$ 次方。

## 进入小盒以后的两段

切回普通桥、按 $x$ 取时间标记，$A_D$ 的加权平均至多是 (1) 改用 $F_D$ 的固定倍数。由[两枚相近内端的剩余时间 (1)](after.md#两个相近磁端在抵达小盒后的剩余时间)，从标记至首次到达 $\widehat D$ 时，仍未读的两段中有一段超过 $t$ 的费用至多 $C\delta^{\xi_0}/t$，其中 $\xi_0>0$。该估计对每个固定的 $\delta$ 都只须取充分大的 $R$。保留下来的路径从每个真正磁端至离开 $RD_Y$ 都只需 $2t$，标记处至离开 $RD_X$ 则不超过 $t$。所以
$$
          \limsup_R\operatorname{Avg}_{x,D} A_D
                   \lesssim W_\delta(2t)+\delta^{\xi_0}/t .
$$
合并 (5)、迟返及定点插值即得 (2)、(3)。
