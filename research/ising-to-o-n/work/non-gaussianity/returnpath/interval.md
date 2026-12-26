# 一枚额外首根尚未回落时，完整辅助桥的路径和响应

**研究推导，待复核。** [完整辅助桥的同倍关系](../largefield/ratio.md)在每次预先选好的主桥停时比较首根和活动端。以下把比较沿入步累计。在主桥首根有正底且累计活动响应有界的一整段上，辅助桥以趋一概率完全避开该段，扣除辅助桥前后的两枚首根均有正底，且方差上冲之比在这段上只有有界的对数变差。

## 设置与结论

有限图列，固定整数 $N\ge2$，初始平方半径一，非负边强逐点和一致有界。无外场，实色用 $X=\sqrt2 s^1$。取非负窗 $w,f$，初始
$$
           V_0(w,f)>0,\quad V_0(f,f)=1,\qquad
            1-\langle X_f^4\rangle_0/3\longrightarrow0 .
$$
主桥 $w\to f$，另有固定 $k\ge1$ 条辅助桥 $f\to f$，按[共同扣量](../traceaxis/active.md#普通链的绝对时间)读。总测度除以 $V_0(w,f)$，记作 $\mathbb P_k$，质量趋一。主桥仍按真步列和实际时间正向读，时刻 $t$ 尚未读完时记
$$
 \begin{aligned}
    q_t&=\mathbf1-T^{\rm 前},& q'_t&=q_t-\sum_{\gamma}T^\gamma,\\
    P_t&=V_{q_t}(f,f),&P'_t&=V_{q'_t}(f,f),\\
    a_t&=(P_t-1)_+,&a'_t&=(P'_t-1)_+ .
 \end{aligned}
$$
这里 $\gamma$ 遍历全部辅助桥。记 $I_t$ 为活动点，
$$
   h_t=V_{q_t}(I_t,f),\quad h'_t=V_{q'_t}(I_t,f),\quad Z_t=h'_t/h_t .
$$
从任意只用主桥真实前缀的停时 $u$ 起，计 $a_u\ge\delta>0$ 且主桥尚未读完的成功部分。将 $u$ 当作一次入步，以后按主桥每次入步记 $e$，均未读该步的剩余停留时长。读至 $a_t$ 要小于 $\delta$、主桥读完、再纳下一枚入步会使
$$
                         \sum_e h_e>C
$$
三者中最早处，$C>0$ 固定。末次入步可只留一段，未纳入的下一入步不计。以 $U$ 表这一时段，$\mathcal E$ 为所纳入步表。若第一枚就超限则取空段。记 $U_e$ 为每次入步所属的停留部分，$v$ 为整段右端。令 $\operatorname{Var}$ 表总变差。

在 $\mathbb P_k$ 下，成功部分有
$$
 \boxed{\begin{gathered}
   \mathbb P_k\{\exists e\in\mathcal E,\ \gamma:
                              T^\gamma_{I_e}>0\}\longrightarrow0,\\
   \sum_{e\in\mathcal E} h_e\, |Z_e-a'_e/a_e|
                                  \xrightarrow{\Pr}0 .
 \end{gathered}}                                                     \tag{1}
$$
在非空成功部分，$\inf_{t\in U}a'_t$ 依概率有正底，即低于 $\epsilon$ 的质量在先取列上极限、再令 $\epsilon\downarrow0$ 后为零。而且
$$
 \boxed{\quad
     \sup_{S\subseteq\mathcal E}
       \left[\sum_{e\in S}
            \operatorname{Var}_{U_e}\log(a'/a)
                         -C_\delta\sum_{e\in S}h_e\right]_+
                                   \xrightarrow{\Pr}0 .
       \quad}                                                        \tag{2}
$$
对数只在全段有定义时使用。入步表、活动响应和本段的选取均用扣除辅助桥**以前**的读数，(2) 中选择 $S$ 则可读完全部桥。首根本身与 $a,a'$ 的值有全程一致的小误差，但 (2) 的总变差是对方差上冲之比而言。

## 一次入步的相遇概率

先看一条辅助桥。固定主桥报告，活动点 $i$，当前图 $q$，记 $h=V_q(i,f)>0$。给定报告后，按单独主桥的报告边缘计，剩余两条的条件权为
$$
      h^{-1}\,d\Pi^q_{if;ff} .
$$
主桥剩余段记为 $\eta$，辅助桥为 $\gamma$。令 $z=\sqrt q(s^1+\mathrm i s^2)$，记
$$
   F_j=\tfrac1{j!}\langle z_i^j \bar z_f^j\rangle_q,\quad
        F_1=h,\qquad J_i=F_2/h^2 .
$$
由[同表时间切口](../traceaxis/active.md#普通链的绝对时间)，将 $\gamma$ 在 $i$ 切开，恰好有三条同起终窗的 $i\to f$ 桥。因而
$$
      \int T_i^\gamma\,d\Pi^q_{if;ff}
                     =F_3\le F_1 F_2 .
$$
最后一步是[一侧非负荷源的逐次抽腿](../reconnect/pin.md)，也可用只有非正实根的 $\langle e^{t z_i+\bar z_f}\rangle_q$ 在零处的连续三阶导数。

设 $m_\eta,m_\gamma$ 分别为这两条路在 $i$ 的停留次数。在给定 $\gamma$ 以后，按剩余表 $p=q-T^\gamma$ 读 $\eta$，其 $m_\eta$ 的条件均值至多固定常数。确实在[实色配对](../traceaxis/active.md#普通链的绝对时间)中，将普通桥从总图标出，每到达一次必在 $i$ 使用一对半腿。因而
$$
     \mathbb E[m_\eta\mid\gamma]\le
         p_i\partial_{p_i}\log\{Z_N(p)V_p(i,f)\}\lesssim1.
$$
这里 $Z_N$ 是方向配分，第一项用星上作用有界，第二项用[双窗导数](drift.md#结论)。
所以有固定常数 $m_0$，在 $\gamma$ 命中 $i$ 的事件上再要求 $m_\eta\le m_0$，总质量至少保留一半。另一方面，只固定两条步列及 $i$ 以外全部停留时，$i$ 上各次时间同余量除以 $q_i$，密度同参数为 $(1,\ldots,1,N/2)$ 的 Dirichlet 分布上下相差固定倍数。确实按实际时间密度只差方向配分对 $i$ 半径的变化，仍只动一颗星。故在 $m_\gamma\ge1,m_\eta\le m_0$ 时 $T_i^\gamma/q_i$ 的条件均值有正底。综得
$$
   \boxed{\qquad
    \frac1h\int\mathbf1_{\{T_i^\gamma>0\}}\,d\Pi^q_{if;ff}
                    \lesssim J_i h\frac h{q_i} .
       \qquad}                                                       \tag{3}
$$
$V_q(f,f)\le K$ 时 $h/q_i\lesssim_K1$，由[起点的一阶界 (4)](freeze.md#一枚弱腿的四阶导数)，加 $f_i\lesssim1$ 即可。

在 $\mathbb P_0$ 下，$V_{q_t}(f,f)$ 全程有固定上界以趋一概率成立。在 $a_t\ge\delta$ 处，[双臂损失 (3)](../spur/barrier.md#任意弱起端桥上的结论)给 $J_{I_t}$ 及 $h_t$ 的上确界依概率趋零，因为这里的 $a_t$ 与该文的首根一致相差小量。
在 $\mathbb P_1$ 下主桥边缘与 $\mathbb P_0$ 的总变差趋零，因为两者只差末图方差权。故可先舍去上述坏事件。每次所引用的局部好条件在入步即知，对满足条件的入步用 (3) 求和，再用 $\sum h_e\le C$ 即得 (1) 首行。

## 响应比的大值

还要避免少数入步的 $Z_e$ 特别大，吃掉整批权重。沿用[同倍关系的反向实场](../largefield/ratio.md#反向实场与密度的对数)，在给定报告处令 $d\mu=d\mu^q_{ff}(\gamma)$，$q'=q-T^\gamma$，$a,a',Z$ 按本页定义。即使不在好事件，$(\text{报告},\gamma)$ 的联合测度也恰为
$d\mathbb P_0(\text{报告})\,Z\,d\mu$。
对 $s>0$，记
$$
    \mathcal P_s=\langle e^{\sqrt{2s}\,X_f}\rangle_q,\qquad
    K_s=\frac{\langle X_i e^{\sqrt{2s}\,X_f}\rangle_q}
                         {\sqrt{2s}\,\mathcal P_s}
$$
及换成 $q'$ 后的 $\mathcal P'_s,K'_s$。有
$$
   \int \frac{\mathcal P'_s}{\mathcal P_s}
           (K'_s/K_s-1)^2\,d\mu\le1/s .
$$
固定 $s\ge1$。在 $a\ge\delta$，$a,a'\le2$，且
$$
    \frac{\mathcal P_s}{e^s(1+as)},\quad
    \frac{K_s(1+as)}h,\quad
    \frac{\mathcal P'_s}{e^s(1+a's)},\quad
    \frac{K'_s(1+a's)}{h'}
                                \quad\in[1/2,2]
$$
的局部好事件 $G_s$ 上，$K'_s/K_s\ge Z(1+a s)/[4(1+a's)]$。取 $B_\delta\ge 24/\delta$，对 $Z>B_\delta$，上式右端至少二。代入得
$$
      \int_{G_s,\ Z>B_\delta} Z^2\,d\mu\lesssim 1/(\delta s).
                                                                    \tag{4}
$$
这项无需对 $s$ 取图上一致的误差。先固定 $s$，按[单根公式](../spur/single.md#证明)，在 $\mathbb P_1$ 下以趋一概率，**全段**同时有 $G_s$。对带撇的一组，先读 $\gamma$，其边缘与单独的 $f\to f$ 概率在总变差中相差小量，且读完 $\gamma$ 后图对 $f$ 的方差趋一、亏损趋零，见[两图的单根比较](../largefield/ratio.md#两图都有单根公式)。此后主桥是余图中的真实桥，故单根公式在该图下同样处理全部前缀。所用 $K_s$ 公式是该页 (2) 的有正底相对形式。

给一个独立均匀于 $[0,C]$ 的数。用各 $h_e$ 在这个区间内依次占一段，在第一次占到该数时停下。正是[同倍关系 (1)](../largefield/ratio.md#图与停法)允许的真停法，因此对任意固定 $\epsilon>0$，
$$
     \int\sum_e h_e\mathbf1_{\{|Z_e-a'_e/a_e|>\epsilon\}}\,
                                      d\mathbb P_1\longrightarrow0 .
$$
而在每一枚入步的 $G_s$ 上，用 (4) 及 $Z\,d\mu$ 这个密度得
$$
     \int\sum_e h_e Z_e\mathbf1_{\{Z_e>B_\delta\}\cap G_s(e)}
                         \,d\mathbb P_1\lesssim C/(\delta s).
$$
在 $Z_e\le B_\delta$ 或 $a'_e/a_e$ 项只用固定截断的上界。先令图趋于极限再送 $s\to\infty,\epsilon\to0$，即证 (1) 第二行。

## 全段变差与下界

由[只付一次响应的导数 (6)](../nullcone/duration.md#只付一份归一化响应的导数)及该文 (4)–(5) 之间的停留内比较，在两张图上 $P,P'$ 全程有固定上界时，
$$
           \operatorname{Var}_{U_e} P \lesssim h_e,\qquad
           \operatorname{Var}_{U_e} P'\lesssim h'_e .
$$
确实第二式中停留内 $|\partial_t P'|\lesssim h'_e/q'_e(I_e)$，而按共同余量该次实际停留不超过 $q'_e(I_e)$。不必用最小余量截断。
令 $r_e=h_e|Z_e-a'_e/a_e|$。则
$$
        \operatorname{Var}_{U_e}a'
              \le C_0 h_e a'_e/\delta+C_0 r_e,
           \quad \sum_e r_e=o_{\Pr}(1),\quad
                        \max_e h_e=o_{\Pr}(1).
$$
在 $u$ 的同倍比较给出 $a'_u$ 依概率有正底，因为 $a_u\ge\delta$ 且 $1/Z_u$ 紧。按入步次序连乘 $1-C_0h_e/\delta$ 可知
$$
              \inf_{t\in U}a'_t
               \ge a'_u e^{-2 C_0 C/\delta}-C_0\sum_e r_e
$$
在趋一概率下成立，故已得所述下界。全段每一入步的 $a'$ 相对振幅因此一致趋零。以 $a'_e/2$ 作为该次停留的下界，有
$$
         \operatorname{Var}_{U_e}\log a'
              \le 2 C_0 h_e/\delta+2 C_0 r_e/\inf_U a'.
$$
对无撇的量直接用 $a\ge\delta$ 即得 (2)。此外 $\sum_e h'_e$ 依概率有界。若只问每次累计的变差而不问对数，上式证明给出
$$
     \sum_e\operatorname{Var}_{U_e} P'
                    \le C_0\sum_e h_e a'_e/a_e+o_{\Pr}(1).         \tag{5}
$$

## 多条辅助桥

给主桥外的前 $j$ 条辅助桥全部读数，先在 $\mathbb P_{j+1}$ 中证明相邻两层的 (1) 第二行。条件下的主桥和第 $j+1$ 条辅助桥是上面一条的试验。给出的 $j$ 条桥的边缘与单独的 $j$ 条共表桥总变差趋零，见[多桥换序 (1)](../overlap/reopen.md#有限图的弱端)，其后方差趋一、亏损趋零。主桥条件图无需初始平方半径全一，只须各点至多一且 $\|f\|_\infty$ 有界，上面所有比较照用。若按这张图的 $f$ 方差再归一，比例趋一，$a$ 只差一致的小量。条件测度的总归一因子无影响，因为单桥质量作了分母，两桥质量与它的比趋一。

用上标 $j$ 记扣掉这批辅助桥的各量。归纳已知全段 $\inf_U a^{(j)}$ 依概率有正底，$\sum_e h_e^{(j)}$ 依概率有界。这两性由 $\mathbb P_j$ 传到 $\mathbb P_{j+1}$，因为多一条辅助桥只给已完成所有路径的末图方差权，该权趋一于一次均值，见[一根弱端的磁矩](../arrival/linear.md#结论)。因此给定前 $j$ 条以后，可给原规则再加 $a^{(j)}$ 的小正下限和入步钟 $\sum h^{(j)}_e$ 的大常数上限，在两限内使用一条辅助桥的证明，然后放开两限。由此得到下一层的两个性质，并有
$$
    \sum_e\left|h^{(j+1)}_e
                   -h^{(j)}_e a^{(j+1)}_e/a^{(j)}_e\right|
                                              \xrightarrow{\Pr}0 .
$$
各相邻比值在全段同时依概率有界，所以望远镜恢复 (1) 第二行。首行也可直接依次将各辅助桥移为第一条。对原表和第 $k$ 层重用全段变差的证明，得 (2)、(5)。

本页没有把 $a'/a$ 证明为一，也没有在 $a$ 回落到零以后延续对数变差估计。
