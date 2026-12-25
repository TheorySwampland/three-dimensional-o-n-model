# 强场下读完全部普通桥后的四阶亏损

**研究推导，待复核。** 任意有限零场铁磁球面图，$N\ge2$，$X_i=\sqrt2s_i^1$，$Y_i=\sqrt2s_i^2$。取 $f\ge0$，$\langle X_f^2\rangle=1$。允许把确定的点系数吸入 $f$。用[单层普通桥](../space/bridge.md#单层试验)，单桥质量取 $\langle X_f^2\rangle$。令 $\Pi_l$ 为 $l$ 条有编号的 $f\to f$ 共表桥测度，实际余下的平方半径为 $a$，$X,Y$ 在余图上都含实际半径。写
$$
 \begin{aligned}
  P_a(x)&=\langle\exp(\sqrt{2x}X_f)\rangle_a,\qquad
        C_a(x)=(\log P_a)'(x),\qquad B_a(x)=-C_a'(x),\\
  V_a&=C_a(0)=\langle X_f^2\rangle_a,\quad
        d_a=B_a(0)=V_a^2-\langle X_f^4\rangle_a/3 .
 \end{aligned}
$$
下标 $0$ 用于**初图**，$V_0=1,\ d=d_0$。$\mathcal B(L)$ 在全部编号桥表上的权为
$L^l\,d\Pi_l/(l!\,P_0(L))$。这里 $L$ 表示半个场强平方，与周期边长无关。由[实源乘积](../../plateau/affinity.md#两个实场)有
$$
 P_a(x)=e^{c_a x}\prod_j(1+\lambda_{aj}x),\qquad
 B_a(x)=\sum_j\frac{\lambda_{aj}^2}{(1+x\lambda_{aj})^2},
 \qquad c_a,\lambda_{aj}\ge0 .
$$

## 结论

所有 $L\ge0$ 有
$$
 \boxed{\quad
 \mathbb E_{\mathcal B(L)}[(V_a-1)^2+d_a]
              \le 24e(1+L)d+L^2d^2 .
 \quad}                                                           \tag{1}
$$
特别 $Ld\to0,\ d\to0$ 即得均方集中和余图平均亏损趋零。在极点尺度 $L\asymp d^{-1/2}$ 时右侧为 $O(\sqrt d)$。这里保留全部桥的路径和实际时间。相比[任意固定条数](../../arrival/linear.md#结论)，结论允许随图发散的条数，且常数不依赖分量数。$d_a$ 始终用原窗单位。用余图自身方差时 $d_a/V_a^2\le1$，在 $V_a\ge1/2$ 上损失因子至多四，在补集用 (1) 控制概率。

还有一个矩阵版。记
$$
 K^a_{gh}(x)=\langle Y_g Y_h\rangle_{a,\sqrt{2x}f},\qquad
 r^a_g(x)=K^a_{fg}(x),\qquad
 D^a_{gh}(x)=\frac{K^a_{gh}(x)-\operatorname{Cov}_{a,\sqrt{2x}f}(X_g,X_h)}{2x}.
$$
$g,h$ 可为任意实窗。初图从 $\mathcal B(A)$ 取样，给每条桥独立标上 $[0,A]$ 的均匀时刻，按时刻从小到大读。剩余时间 $x$ 时记当前余表为 $a_x$，初始 $a_A$ 是初图。则
$$
 \boxed{\quad
   x\,\mathbb E D^{a_x}(x)\ \preceq\ A D^0(A),\qquad
   \operatorname{Cov}(r^{a_x}(x))
                     \preceq (A/x-1)D^0(A),\qquad 0<x\le A .
 \quad}                                                            \tag{2}
$$
协方差按 $g$ 方向作二次型。特别 $D^a_{ff}(x)=B_a(x)$，因为
$\langle X_f\rangle_{a,\sqrt{2x}f}=\sqrt{2x} C_a(x)$，$C_a(x)=K^a_{ff}(x)$。

## 加入独立时刻

余时 $x$ 的已读记录，略去时刻并按到达顺序编号，有密度
$$
   \frac{(A-x)^l}{l!}\frac{P_a(x)}{P_0(A)}\,d\Pi_l .
                                                                    \tag{3}
$$
给定记录，未来是在 $a$ 上重做 $\mathcal B(x)$。这是因为先后抽取时[绝对时间](../../traceaxis/active.md#普通链的绝对时间)密度中的中间配分抵消，未读桥数求和即 $P_a(x)$。特别在已读时间增加 $du$ 时，下一跳从当前 $a$ 到 $a'$ 的强度测度为
$$
                 \frac{P_{a'}(x)}{P_a(x)}\,d\Pi_1^a .
$$
这里 $\Pi_1^a$ 是按余图本身归一的单桥测度，总质量 $V_a$，乘上比值后总质量 $C_a(x)$。在每个固定有限图，$V_a$ 有确定上界，$C_a(x)\le V_a$，可用有界速率的跳过程计算。

对每个 $g,h$，$K^{a_x}_{gh}(x)$ 是鞅。它就是给定已读资料时最终无场 $K^{a_0}_{gh}(0)$ 的条件均值。确实在余图上展开实场，两枚横色腿只能互接，先读其它的场桥再连这两枚即可。特别 $r$ 是向量鞅。

还需要第二个鞅。令
$$
     J^a_{gh}(x)=
       \frac{\langle X_g X_h-Y_g Y_h\rangle_{a,\sqrt{2x}f}}{2x}
                  =r^a_g(x)r^a_h(x)-D^a_{gh}(x).
$$
等式用整体转动 Ward 关系。左侧抵消 $g,h$ 互连的项，只留下这两枚端各接一枚不同场端的项。阶数 $2m+2$ 时有 $(2m+2)(2m+1)$ 种选法，消去阶乘后再除 $2x$，剩下 $m$ 条场桥的权 $x^m/m!$。所以 $J^{a_x}_{gh}(x)$ 正是终表上另开 $g\to f$、$h\to f$ 两根指定桥的共同质量的条件均值。带号窗按线性展开。由此
$$
       \mathbb E D^{a_x}(x)=D^0(A)+\operatorname{Cov}(r^{a_x}(x)).
                                                                    \tag{4}
$$

## 累计一次增量

在任一当前余图使用[反向实场的一步估计 (1)](../../plateau/current.md#带场的二次型界)，取 $t=\sqrt{2x}$，得
$$
  \int \frac{P_{a'}(x)}{P_a(x)}
       (r^{a'}_g(x)-r^a_g(x))^2\,d\Pi^a_1
                             \le D^a_{gg}(x)/x .
$$
确定半径吸入耦合和各外腿即可。左端非负，同时证得 $D^a(x)\succeq0$。沿已读时间 $u=A-x$，对该鞅增量平方取期望，给出
$$
   \frac d{du}\mathbb E D^{a_x}_{gg}(x)
       =\frac d{du}\operatorname{Var}(r^{a_x}_g(x))
                           \le x^{-1}\mathbb E D^{a_x}_{gg}(x).
$$
确实在 $x$ 离零的固定区间内，无跳时的平滑移动对增量平方只给 $O(du^2)$，跳两次及以上也一样。故 $x\mathbb E D^{a_x}_{gg}(x)$ 随已读时间不增，结合 (4) 得 (2)。这一乘 $x$ 的补偿也可在任意已读时刻重新开始，故 $xD^{a_x}(x)$ 按二次型序是非负上鞅。

## 在最后一单位时间撤掉余场

若直接将 (2) 用到 $x=0$，上界会发散。改从 $A=L+1$ 开始，只读到 $x=1$。由乘积式及 $\lambda_{aj}\le V_a$，
$$
 B_a(1)\ge \frac{d_a}{(1+V_a)^2},\qquad
 P_a(1)\ge1+V_a+\frac{\langle X_f^4\rangle_a}{6}
                      \ge (1+V_a)^2/12 .
$$
所以 (3) 把 $P_a(1)B_a(1)$ 的积分转回终表，给
$$
 \mathbb E_{\mathcal B(L)} d_a
      \le 12\frac{P_0(L+1)}{P_0(L)}(L+1)B_0(L+1)
      \le 12e(1+L)d .
$$
最后 $C_0\le1$。将 (4) 取 $A=L,\ x\downarrow0,\ g=h=f$，在每个固定图连续到零，得
$$
   \mathbb E_{\mathcal B(L)}d_a
          =B_0(L)+\operatorname{Var}_{\mathcal B(L)}V_a,\qquad
   \mathbb E_{\mathcal B(L)}V_a=C_0(L),\quad 1-C_0(L)\le Ld .
$$
于是 (1) 成立。单靠这里的方差恒等式允许两个大项抵消，还需要前一段的增量界。

## 确定条数

设 $m\ge1$，$\mathbb P_m=\Pi_m/\|\Pi_m\|$。只要 $m\sqrt d\le C$ 且 $d$ 充分小，就有
$$
              \mathbb E_m[(V_a-1)^2+d_a]\lesssim_C (1+m)^{3/2}d .
$$
事实上记 $p_j=\|\Pi_j\|=\langle X_f^{2j}\rangle/(2j-1)!!$。按[不重复抽取](../trace/occupation.md#两个尺度的证明)，$p_j\le1$ 随 $j$ 不增。在均值 $2m$ 的 Poisson 计数下，$\mathbb E p_j=P_0(2m)e^{-2m}\ge e^{-2m^2d}$。因 $\Pr(j<m)$ 关于 $m$ 指数衰减，充分大 $m$ 时 $p_m\gtrsim_C1$，有界 $m$ 用 $1-p_m\le\binom m2d$。故在 $\mathcal B(m)$ 下计数恰为 $m$ 的概率至少为 $c_C/\sqrt m$，以 (1) 即得。
