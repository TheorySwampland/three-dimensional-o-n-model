# 对数盒的一侧稀有峰只能由细层中近处的小盒传来

**研究推导，待复核。** 实际端 $q_i$，正驻定端 $p$，沿用[弱矩窗口](../extended/pivot.md#距离和结论)及[共同次序](../joining/order.md)。固定 $1<\rho<\infty$、$a\ge4$。实际侧另留[三以下的空间幂](../trial/rate.md)所需的真实时间余量。允许有底能正好为三的非磁物理荷，故空间幂只取 $\alpha<3$。要处理的测试都是共同反号不变的。$\mathscr L=\log(e/d)$。

## 结论与尺度

固定 $2<\beta<3$ 如[反号偶的平方 Hellinger](wash.md#反号偶的严格面积余量)。取
$$
       y=1/(200a),\qquad v=(\beta-2)y/40,\qquad x=v/100.
$$
任给 $0<\delta<x/10$，取 $0<\tau<\delta/(1000\rho)$。另可任意先给中心时间 $|j|\le C_f\mathscr L$ 的固定倍数 $C_f$。取足够大的固定窗口、足够小的固定折扣及共同参数域。对每个所用时刻 $i$ 有一份反号偶局部事件 $D_i$，半宽 $m=C_1 L^4$，$L$ 为 $\mathscr L^2$ 上整到奇数，使
$$
                   (p+q_i)(D_i)\le d^{\rho-6\rho\tau}.
                                                                    \tag{1}
$$
令 $\Gamma$ 为第 $j$ 层半宽 $n\le d^{-\delta/10}$ 内的反号偶事件，可有共同私有处理。若
$$
                             q_j(\Gamma)\le d^{\rho-\delta/10},
$$
则对每个 $d^{-x}\le h=b^k\le d^{-2x}$，写 $q=q_{j-k}$ 并用同一后代样本读 $\Gamma$，有
$$
 \boxed{\qquad
       q_j(\Gamma)\le (1+d^{2\tau})p(\Gamma)
           +q\!\left(\Gamma\cap
               \bigcup_{|z|_\infty\le h d^{-\delta}}\tau_z D_{j-k}\right)
           +d^{\rho+\delta}.
       \qquad}                                                       \tag{2}
$$
因而 $p(\Gamma)\le d^\theta q_j(\Gamma)$ 时，除 $2d^\theta q_j(\Gamma)+d^{\rho+\delta}$ 外，$\Gamma$ 在任一指定较细层上都必须有这样的局部读数。全部 $O(\mathscr L)$ 个 $k$ 可同时使用同一份实际样本，例外按层数相加。以下逐项给出 (2)，尤其外圈要按面积计，不能只看其全包络盒的混合矩。

## 两种地方门槛

用[真实小势 (3)](../extended/entrance.md#一份同余代表)，在第 $i$ 层写
$$
       (F_{q_i})^\sharp-F^p
          =c_i+H_i+\sum_{\nu=1}^3(\tau_{e_\nu}-1)Z_{i,\nu}.
$$
$\|H_i\|_{\rho,p}\le d^{1-\tau/4}$，原函数的一阶层尾至多 $C d^{-C}e^{-cn}$。取所需的固定时刻范围后令输入折扣足够小。定义局部项
$$
         T_i=\Pi^{q_i}_{3L} F_{q_i}-\Pi^p_{3L} F^p-c_i-
                   \sum_\nu (\tau_{e_\nu}-1)\Pi^p_L Z_{i,\nu}
$$
并取有限群平均。按[正向差中的局部有号量](positivepeak.md#取得局部有号量)，在两张记录只改内部时，外圈留足 $4L$，$T_i$ 的平移和之差逐值给两份原势平移和之差。令 $N_i$ 为同心 $B_0,\ldots,B_{3L}, B_m$ 中任一盒上的 $q_i/p$ 比超出 $[1/2,2]$。设
$$
           D_i=N_i\cup\{|T_i|>d^{4\tau}\},\qquad
           C_i=N_i\cup\{|T_i|>d^{5y}\}.
$$
两表条件相同的部分上，$T_i$ 与 $H_i$ 的差在 $p$ 一阶至多 $C d^{-C}e^{-cL}$，由好集上各层不变及原函数的层尾。该有限表及 $N_i^c$ 在 $B_m$ 上可读，故 $p$ 的概率上盖可转到 $q_i$；$N_i$ 在各自律下直接用输入混合矩。得到 (1) 及
$$
                       (p+q_i)(C_i)\le d^{\rho(1-6y)}.
$$
在半宽 $2R$ 盒中，$R=\lfloor d^{-y}\rfloor$，除任意预定幂 $d^M$ 的质量外，命中 $\tau_z C_i$ 的位置总数至多 $d^{-\tau/2}$。确实先排除 $K$ 处互距至少 $d^{-\tau/10}$ 的命中。在 $q_i$ 用[同时切盒 (4)](remote.md#三只以上互离的盒子不需三以下的传播)，在 $p$ 用[固定个分离因子](../leaf/separate.md#有限个因子及任意一份外测)。取 $K$ 大于 $10(M+1)$，位置计数 $O(R^{3K})$ 仍保留严格余量。其余位置用极大互离子集覆盖即可。于是对任一位于此盒的平移和，若所有相应 $D_i$ 不发生，除上述例外外有
$$
              \left|\sum_z\tau_z T_i\right|
                 \le C R^3d^{5y}+d^{-\tau/2}d^{4\tau}
                 =o(d^{3\tau}).
                                                                    \tag{3}
$$

## 先只给一张薄外圈

本节用 $i=j-k$。令 $w=\lfloor d^{-v}\rfloor$，$C=B_R$，$\Lambda=B_{R+w}$，$W=\Lambda\setminus C$，$I=B_{R+4L}$。令 $O=\{|\log(q_W/p_W)|>d^{3\tau}\}$。有
$$
                    (p+q)(O)\le d^{\rho-2y-2v}.                   \tag{4}
$$
按[薄圈的局部增量 (1)](../leaf/mixwash.md#面积的局部增量)取 $\theta=3\tau$，该页 $\epsilon=\tau$。所用每个对数宽的局部 $g$ 在输入的 $\rho$ 阶至多 $C(1+L)^a d^{1-\tau/4}$，因而 $\{|g|>d^{5y}\}$ 概率至多 $d^{\rho(1-6y)}$。这正是上节互离计数使用的幂，原文的二阶幂可用此幂代替。所有层的本地函数分别用真实二阶起步或驻定的任意小事件积。末项 $B_{\iota+j}(4\tau)$ 按给定的 $\rho$ 阶至多 $d^{\rho-5\rho\tau}$。故两次投影、层数及 $R^2w$ 的合计费用不超过 (4)。此处先选 $C_f$ 后在两端另留足 $O(\log R)$ 的范围。

对任何 $0\le Z\le1$ 只读 $W$，均有
$$
       q(\Gamma Z)
           \le 2q_j(\Gamma)q Z+
                      C_{p_0}(h n/R)^\beta (q Z)^{1-1/p_0}.        \tag{5}
$$
取 $n\ge1$，由[真实 Hellinger (3)](wash.md#反号偶的严格面积余量)同一证明，换成 $C_b h n$ 的实际祖先支撑即可。固定 $p_0$ 充分大使 $(\rho+1)/p_0<v$。凡 $q Z\le d^{\rho-2y-3v}$，上式至多 $d^{\rho+10v}$，因
$$
          \beta(y-2x-\delta/10)-2y-4v>20v .
$$
特别 $\Gamma\cap O$ 可按此支付。

在 $O^c$ 上取一份 $q_\Lambda$ 样本，按已给 $W$ 另取一份 $p_\Lambda$ 条件独立样本。保留 $\Gamma$ 的本地私有处理。第一份在 $I$ 没有 $D_i$ 时按 (3) 收费。第二份的 $D_i$ 这样排除。

* 距 $W$ 不足 $2w$ 的中心数至多 $C R^2 w$。这些位置有一次命中的 $p$ 条件概率记为 $Z(W)$。按 (1) 及 $q_W\le 2p_W$ 于 $O^c$，$q(\mathbf1_{O^c} Z)\le d^{\rho-2y-3v}$。用 (5) 收费。
* 其余中心与 $W$ 距离有固定幂隙。按[驻定端对全外部的预测](highmix.md#字母整批和相对预测)，各自的命中概率在给定 $W$ 后除去 $p$ 质量 $d^M$ 外至多 $2p(D_i)+d^M$。将例外在 $O^c$ 上换给 $q$，其余乘 $q_j(\Gamma)$ 再求和，合计小于 $d^{\rho+10v}$。

(3) 的例外在第二份也只需二倍 $p$ 概率。余下两边的各 $J_z$ 通过换律。用[共同薄圈的地方试验](../joining/thin.md#共同薄外圈不必重作一次空间抽样)及[交换两槽](thin.md#两端独立抽样)，得到
$$
      q_j(\Gamma)\le (1+C d^{3\tau})p(\Gamma)
           +q\left(\Gamma\cap\bigcup_{z\in I}\tau_zD_i\right)
           +C d^{\rho+10v}.                                       \tag{6}
$$
具体地，未舍去的对子测度在两个方向上有整盒支配和对侧地方支配，两个地方下界相减，两个 $T_i$ 平移和按 (3) 支付，换槽时给定 $W$ 的对数密度差不超过 $C d^{3\tau}$。在已换槽的上盖中放开限制，再用 $q_W\le e^{d^{3\tau}}p_W$。各处 $M$ 可先取大于 $10(\rho+1)$。

## 去掉远处的小盒

令 $D=h d^{-\delta}$。对 $|z|_\infty>D$，在真实 $q$ 上 $\Gamma$ 与 $\tau_zD_i$ 可按[互离两盒 (2)](../equator/remainder.md#互离两盒)估计。取 $\alpha<3$ 充分接近三，使 $2x(3-\alpha)<\delta/10$。两份起壁半宽分别为 $h d^{-\delta/8}$ 和 $d^{-\delta/16}$，由[真实二阶起步 (4)](../equator/remainder.md#一枚外部乘子)有
$$
          m_{\rm 起}(\Gamma)m_{\rm 起}(\tau_zD_i)
                 \le C d^{\rho-\delta/20-3\rho\tau}+d^M .
$$
所需的起壁与支撑之比确有严格幂隙。于是这些位置的余项合计至多
$$
 C d^{\rho-\delta/20-3\rho\tau}
                (h d^{-3\delta/16})^\alpha D^{3-2\alpha}+C R^3d^M
                              =o(d^{\rho+\delta}).
$$
这里 $\alpha$ 另取大于 $29/10$ 即有余量。均值项 $\le C\mathscr L^2 R^3 d^{2\rho-\delta/10-6\rho\tau}$ 同样够用。代入 (6) 得 (2)。
