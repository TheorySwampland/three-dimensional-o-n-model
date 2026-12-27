# 用普通开闭的重复穿越检验任意临界 Gibbs 态

**研究推导，待复核。** 三维最近邻 XY 在 $\beta_\chi$。下述试验只用一张有限自由盒，反复抽样时不施加边界号或等号。它给出[冻结接线紧性](../centerstep/quantile.md#单尺度结论)的等价条件。还可要求所有重复试验中，同一对实际穿带簇总是连通。这里使用[全尺度曲率](../../../ising-to-o-n/work/xy-cft/operator/uniform.md)，不用额外的场伸缩假设。

## 一批重复试验

对每个充分大的整数 $l$，在 $Q_{8l}$ 的普通零场自由图取样，记 $d=X^2$。保留同一份 $d$，将**整盒**的第一色符号独立重抽 $m$ 次，每次都按给定 $d$ 的本色零场铁磁 Ising 律，再分别独立生成普通 FK 开闭。不同次只共用 $d$。把全部 $m$ 次都在 $Q_{3l}\setminus Q_{2l-1}$ 内出现两沿间开路的概率记作 $p_l(m)$。

另取以下有公共端记录的试验。令
$$
 \begin{aligned}
    L&=Q_{2l}\setminus Q_{\lfloor3l/2\rfloor-1},\\
    H&=Q_{\lfloor7l/2\rfloor}\setminus Q_{3l-1}.
 \end{aligned}
$$
先在同一自由样本上生成 $L,H$ 两带内的本色实际开闭。只保留全盒 $d$ 和两带内的无号开闭，记为 $W$。在 $L,H$ 中各列出两沿间的穿带簇，以 $\mathcal L,\mathcal H$ 表这两份根表。接着按给定 $W$ 的共同条件律，独立重抽 $m$ 次全图其余开闭。不固定任何真号。记
$$
       \widehat p_l(m)=
           \Pr\{\exists(a,b)\in\mathcal L\times\mathcal H:
                       \ \text{在每一份重抽中 }a\leftrightarrow b\}.
$$
同一对 $a,b$ 用在全部试验上，可以在试验后挑选。连通用各自的整盒图，含已给开边，只问开路。两项都在固定 $l$ 时随 $m\to\infty$ 趋零。

写 $j_l$ 为[原始单色接线](../centerstep/quantile.md)中从 $Q_l$ 到 $\partial Q_{4l}$ 的 Ising 有效耦合，按全格自由态 $\pi$ 的 $d$ 计算。则以下三项等价，
$$
 \boxed{\quad
       \{j_l:l\ge l_0\}\ \text{在 }\pi\text{ 下紧}
       \iff \lim_{m\to\infty}\sup_{l\ge l_0} p_l(m)=0
       \iff \lim_{m\to\infty}\sup_{l\ge l_0}\widehat p_l(m)=0 .
       \quad}                                                    \tag{1}
$$
任一项成立都足以推出 $\beta_\chi$ 的**任意** Gibbs 态唯一。未证明任一项成立。

## 端内强制同号的权

在有限自由盒中，给定 $d$ 后，本色符号律记作 $P_d$。令 $U=Q_l,\ V=\partial Q_{4l}$。先给 $U,V$ 各自同号后两根的关联恰为 $\tanh j_l$，因接好 $V$ 后外侧只经一根接入。记两端各自同号为 $D$，不要求两端共用一个号。置
$$
      C(d)=P_d(D),\qquad
      C_0(d)=P_d^{\rm cut}(D),
$$
其中只在半径 $\lfloor5l/4\rfloor$、$\lfloor15l/4\rfloor$ 的两组出盒边上撤掉本色作用。由[只删一色 (3)](../../../ising-to-o-n/work/xy-cft/clock/double.md#只删横色的一组键)有
$$
                 E[C(d)/C_0(d)]\le C_* .                          \tag{2}
$$
具体是先给 $D$ 的振幅律相对原律密度为 $C/EC$，$1/C_0$ 递减，给了 $D$ 后补回本色作用使 $d$ 随机增大。切断图中将两道切口全部端点钉在 $Y+$ 使 $d$ 随机减小，同时被切作用原来就自动为零。比较此时与原图的 $D$ 概率，给定 $D$ 前后都是允许的无号合并，按[带号横向真表](../../../ising-to-o-n/work/xy-cft/risk/background.md)付两次固定费用。此处两端分隔仅固定比例，切口各自分成固定数目小片即可。

设 $\omega$ 是在两道切口之间只问一部分本色开闭的结果。所问边不碰两道切口外的端区，可取两带 $L,H$ 的开闭。给 $d,\omega$ 的图由去闭边、缩开边获得。仍有
$$
                       P_d(D\mid\omega)\ge C_0(d),               \tag{3}
$$
因为靠近 $U,V$ 的两段都未问，撤掉两道出盒作用后再用 Griffiths。因而对任何只读这些开闭的非负 $Y$，
$$
             E_d Y\le (C/C_0) E_d[Y\mid D].
$$
右侧在条件 $D$ 下仍按原边生成开闭。若取中间环没有穿越的指标，给定 $D$ 时其概率至多 $1-\tanh j_l$，因两根连通时中间必有原边穿越。写 $q_l(d)$ 为未给 $D$ 的中环穿越概率，遂有
$$
             1-q_l(d)\le (C/C_0)(1-\tanh j_l).                 \tag{4}
$$
另一用法是先给 $W=(d,\omega)$，在缩根图中另让两端 $U,V$ 各自同号，所得两根关联记作 $r_W$。则
$$
            E[1-r_W\mid d]\le (C/C_0)(1-\tanh j_l).              \tag{5}
$$
确实，$E_d[r_W\mid D]=\tanh j_l$，只须将 (3) 的条件律比较用于 $1-r_W$。

## 撤去两道大接线

在给 $W$ 的缩根图中，$\mathcal L$ 与 $\mathcal H$ 各为一个分隔集。两根 $U,V$ 间每条路必须先经 $\mathcal L$ 后经 $\mathcal H$，因为这两带的所有内部边要么删去要么合并。在**不额外接线**的这张图上记 $r_{ab}$ 为两枚单根的关联。由分隔和[组间逐对比较](../../../ising-to-o-n/work/xy-cft/twoleg/link.md#两批异号逐对计费)，
$$
               \operatorname{arctanh} r_W
           \le J(\mathcal L,\mathcal H)
           \le \sum_{a\in\mathcal L,\ b\in\mathcal H}
                                  \operatorname{arctanh} r_{ab}.
                                                               \tag{6}
$$
第一步先把 $\mathcal L$ 加入 $U$，$\mathcal H$ 加入 $V$，关联只升。两端外部区域在这两个分隔集接好后各自只经一根接入，故把 $U,V$ 的额外约束全撤掉也不变。若一边没有活跃簇则 $r_W=0$。

由[截断穿越](../../../ising-to-o-n/work/xy-cft/risk/truncated.md)，$|\mathcal L||\mathcal H|$ 在所有 $l$ 下一致紧。给定 $W$ 而未给 $D$，$r_{ab}$ 正是两根在未加接线的全图上连通的条件概率。故
$$
    E\left[\max_{a,b} r_{ab}^{\,m}\right]\le\widehat p_l(m)
                \le E\min\left(1,\sum_{a,b}r_{ab}^{\,m}\right).     \tag{7}
$$
空表取零。

用 $C_*$ 与任一 $\epsilon>0$，取 $M_\epsilon$ 使 $|\mathcal L||\mathcal H|>M_\epsilon$ 的概率不超过 $\epsilon$。由 (2)、(4)、(5)，对 $t\ge2$ 有
$$
 \begin{aligned}
   \Pr(j_l\ge t,\ 1-q_l>e^{-t})&\le 2C_*e^{-t},\\
   \Pr(j_l\ge t,\ 1-r_W>e^{-t})&\le 2C_*e^{-t}.
 \end{aligned}                                                     \tag{8}
$$
因此以 $P^{(l)}$ 表有限盒律，有
$$
 \begin{aligned}
 p_l(m)&\ge (1-e^{-t})^m
                  [P^{(l)}(j_l\ge t)-2 C_* e^{-t}],\\
 \widehat p_l(m)&\ge (1-2e^{-t/M_\epsilon})_+^m
                   [P^{(l)}(j_l\ge t)-\epsilon-2 C_* e^{-t}].
 \end{aligned}                                                     \tag{9}
$$
第二行由 (6) 取最大项，$2\operatorname{arctanh} r_W\ge t$。两上界用于不同试验，不要求两种抽样在同一张表上。

反过来，在固定 $d$ 的 $Q_{8l}$ 图上把 $Q_{2l}$ 和 $Q_{3l-1}^c$ 各自接线，记所得关联的反双曲正切为 $j'_l$。则
$$
              q_l\le\tanh j'_l,\qquad
              \max_{a,b}r_{ab}\le\tanh j'_l .
$$
第一式按 FK 等号的单调性。第二式把预读开闭全部吞到两根里，已问的每条边两端都在同一根内。由[方环分片 (3)](../centerstep/quantile.md#两种分片)，$j'_l$ 至多为固定数目平移小盒 $j_{\lfloor l/100\rfloor}$ 之和的两倍。对 (9) 的 $j_l$ 和本段所有小盒读数，$P^{(l)}$ 与 $\pi$ 两向可比，按[单轴真记录](../../../ising-to-o-n/work/xy-cft/risk/wiring.md)在 $Q_{8l}$ 出边比较，距读数余量为 $l$ 阶。故 $j_l$ 紧时 $j'_l$ 紧，(7) 与 $p_l(m)=E q_l^m$ 使两种重复概率都一致趋零。若 $j_l$ 不紧，则 (9) 对每个 $m$ 都可先取 $t$ 足够大再选择有正尾质量的 $l$。这证明 (1)，最后的唯一性用[紧性提高 (2)](../centerstep/quantile.md#单尺度结论)。

## 真实反例所需的重复次数

若 $\eta\ne\pi$ 是任意 Gibbs 态，固定 $0<\theta<1/3$。则存在 $a,\delta>0$，对每个充分大的 $L$ 可取**同一个** $L^\theta\le l\le L$，使
$$
 \boxed{\qquad
           \min\{p_l(m),\widehat p_l(m)\}\ge\delta,\qquad
         m=\left\lceil \exp\{a(\log L)^{5/6}\}\right\rceil.
        \qquad}                                                    \tag{10}
$$
由[几何分层 (4)](../centerstep/geometric.md#对任意-gibbs-态的要求)，有固定 $\delta_0,c>0$ 使该范围中的某个 $l$ 满足 $\pi(j_l\ge c(\log L)^{5/6})\ge\delta_0$。在 (9) 中用单轴比较后的这份下界，取 $\epsilon$ 小于其四分之一，再选 $a<c/(2M_\epsilon)$ 即可。故仅须对某一试验、某一无界 $L$ 列，在整个窗口内使这些概率一致趋零，重复数可以取 $\exp(o((\log L)^{5/6}))$。这一结论涉及有限盒的普通振幅边缘，未对待排除的 $\eta$ 作退火。
