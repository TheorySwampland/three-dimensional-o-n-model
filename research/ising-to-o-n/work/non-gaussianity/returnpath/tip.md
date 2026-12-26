# 辅助桥的真实终点与最后一段可见时间

**研究推导，待复核。** 在[中途切口](two.md)保留辅助桥终端标签。若主桥的根尚未消失，辅助桥的真实终点越可能出现在一枚小窗中，而主桥预报中此窗越轻，中途的根就越接近读完辅助桥以后的根。在三维将此条件用于最后一段时间，得到带幂次的平均恢复。

## 按辅助桥终点测试

沿用[两桥的条件与单位](two.md#顺序与记号)。在 $\{j\notin\mathcal C,\ a_0>0\}$，以 $i$ 记主桥活动点，$j$ 记辅助桥活动点。$T=1/d$，$T_1=1/a_1$，$h$ 表两点直接接合比，$\mathcal H$ 为联合前缀的极限报告。取 $0\le g\le F$，$L(g),M(g)$ 为两条桥各自对本桥终点 $g/F$ 的预报，按所用联合聚点读。写 $b$ 为辅助桥的真实终点，$\varphi$ 为 $g_b/F_b$ 的联合极限。对任意固定的可数族格点窗可同时使用，$\mathbb E[\varphi\mid\mathcal H]=M(g)$，由[全程比较](../largefield/uniform.md#有限图结论)。则对 $s>0$，
$$
 \boxed{\begin{aligned}
      0 &\le\mathbb E[\varphi(T_1-T)\mid\mathcal H]\le h L(g),\\
      \mathbb E\left[\frac{\varphi}{T_1+s}
                       \ \biggm|\ \mathcal H\right]
        &\le\frac{M(g)}{T+s}+\frac{T h L(g)}{s(T+s)^2},\\
      \mathbb E\left[\varphi(\sqrt{T_1}-\sqrt{T})^2
                         \mid\mathcal H\right]&\le 2h L(g).
 \end{aligned}}                                                      \tag{1}
$$
这给出条件均值的**测度序**。若在一类真终点的预报极限中，主桥赋零质量而辅助桥赋正质量，则在该类终点上两枚根相等。

先取 $g\ge cF$，$c>0$。给定格点前缀，在 $q$ 图上记
$$
       dU_g=\frac{W_i}{W_{ij}}\,d\mu^q_{jg},\qquad
          z=W^1/W_i,\qquad Y=1/z .
$$
仍用两条桥的公共终窗 $F$ 计算全部 $W$。$z\,dU_g$ 是辅助桥余段条件概率乘 $g_b/F_b$。在磁窗 $g$ 上加纵场 $\sqrt{2u}\,g$，$u>0$，记相对配分为 $P_u$、横向二点为 $K_u$。置
$$
    \lambda=L(g),\quad D=d\lambda^2,\quad B=G(g,g),\qquad
                J_u=(W_i/W_{ij})K_u(j,g).
$$
这里 $G$ 为初图磁二点的极限。
按[双活动腿一根公式](../largefield/two.md#两臂试验)，在报告上
$$
 \begin{aligned}
       P_u&\to e^{Bu}(1+D u),\\
       J_u&\to M(g)+d h\lambda/(1+D u).
 \end{aligned}
$$
具体地，将活动腿 $j$ 的单插入式取到磁窗 $g$，转动后横向二点除以 $W_j$ 的分子多项式为
$$
              \frac{M(g)+d h L(g)+u\,d L(g)^2 M(g)}{1+d h} .
$$
乘回 $R=1+d h$ 并除以 $1+D u$ 即得。以上收敛可同取 $u$ 的导数。沿真实共表，辅助桥读完以后，主桥单独的终点预报不变，由[完整桥的比值律](../largefield/ratio.md#终窗预报)可知。因 $a_1=zd$，故其配分 $P_u^1\to e^{Bu}(1+zD u)$。

由 $Y$ 乘回条件终点权测度、在非负项取下极限，即有
$$
       \mathbb E[\varphi Y\mid\mathcal H]\le M(g)+d h\lambda .
$$
右侧取 $J_0$。再按[倒数的反向实场式 (5)](density.md#反向实场)用 $U_g$、$J_u$ 及共同常数 $B$，得到
$$
  \mathbb E\left[\frac{\varphi}{Y+x}
                             \ \biggm|\ \mathcal H\right]
        \le\frac{M(g)}{1+x}+\frac{d h\lambda}{x(1+x)^2},
                 \qquad x=D u>0.
$$
用 $Y=T_1/T$、$x=s/T$ 得 (1) 第二行，$s\uparrow\infty$ 得第一行下界。取 $s=T$，配合第一行即得
$$
    \mathbb E\left[\varphi\frac{(T_1-T)^2}{T_1+T}
                              \ \biggm|\ \mathcal H\right]\le2h L(g),
$$
故有末行。可数稠密正参数和连续性已允许以报告选择 $s$。最后对 $(g+\epsilon F)/(1+\epsilon)$ 送 $\epsilon\downarrow0$，放开 $g$ 的下界。用可数族窗时可在极限中由报告选取其一，或按相应测度序推广到同一紧度量标签空间的 Borel 集。

## 最后一段时间

在[两活动点的三维应用](two.md#结论)中取光滑非负非零体窗，两个起窗都由共同终窗 $F$ 支配且初图磁响应有正底。按三维零场最近邻单位球面、固定有限整数 $N\ge3$，偶周期磁化率端点的周期热力学极限，W、宽二荷纪录及磁链共同子列，先热力学后格距。磁窗含 $R^{-3}/\sqrt{g_R}$，$F$ 再规范到初图方差一，仍用 $F$ 记极限体窗。时间除以 $R^3 b_R$。主桥先单独停下，仍只计成功且未完的部分。令 $\zeta$ 为辅助桥的定标寿命，$q^{[t]}$ 为扣掉主桥已走段、再扣掉辅助桥至 $t$ 以前的表，定义
$$
            d_R(t)=(V_{q^{[t]}}(F,F)-1)_+,
                \qquad 0\le t\le\zeta .
$$
取固定 $0<\delta,\ M<\infty$，任一 $0<\epsilon<1$。在共表概率下，
$$
 \boxed{\quad
   \limsup_R \frac1\epsilon\,\mathbb E\left[
        \mathbf1_{\{d_R(0)\ge\delta\}}
        \int_{(\zeta-\epsilon)_+}^{\zeta\wedge M}
           \big[(d_R(t)\wedge1)-(d_R(\zeta)\wedge1)\big]^2\,dt\right]
                                      \lesssim_{\delta,M}\epsilon^{1/5}.
     \quad}                                                         \tag{2}
$$
上式约定下限较大时积分为零，括号内是两次分别截断后作差。也可将两处截断数都换成同一有界 Lipschitz 函数 $\psi(d_R^{-1/2})$ 的值，其中要求 $\psi(+\infty)$ 存在。式中的 $t$ 可在见到寿命后再作积分；没有把倒数第二个入步等视为正向停法。

在格点上先取 $[0,M]$ 内独立均匀时刻 $t$，在 $t<\zeta$ 时停下辅助桥。这样在主桥成功以后的联合前缀上可用上节。取联合聚点，记 $X_t$ 为辅助桥可见轨迹，$b=X_\zeta$ 为极限终点。由[全程参考律](../duplicate/visible.md#结论)及共表的单桥边缘，几乎处处 $t$ 不是辅助桥的跳跃。其在 $t$ 的左点可由已走占用读出，所以 $X_t$ 可加入前缀报告。仅在 $F(X_t)>0$ 时使用 $j\notin\mathcal C$。若只固定 $t$ 而不用均匀积分，下面的短余时事件需要另外考查时间边界。

先记
$$
               \mathbb E h\le C .
$$
确实在格点上乘 $h$，两份已走臂之间只需另接一根直接桥。由[换接](../overlap/meeting.md#把两根已读臂接成一条)，积分至多是两起窗二点除以双桥总质量。该分母有正底，取下极限得到所用上界。

当 $a_0\ge\delta$，对任意 $0<r<1$，主桥对真实终点落在半径 $r$ 球的预报至多 $C_\delta r^3$。这是[两个辅助角 (8)](phase.md#可后选窗口的尺度)对 $v=F\chi,w=F$ 的应用，$\chi$ 为该球的光滑放大。末图预测可换成 $G(F\chi,F)$，由[弱腿末图](../arrival/linear.md#结论)。它是对 $F\chi$ 积分有界函数 $G*F$，故有此上界。固定 $r$ 时取有限张窗覆盖所有可能的球心即可，远离 $F$ 支撑的球可忽略。于是 (1) 末行给出
$$
  \mathbb E\left[\mathbf1_{\{a_0\ge\delta,\ F(X_t)>0,\ |b-X_t|\le r\}}
                       (\sqrt{T_1}-\sqrt T)^2\right]
                       \lesssim_\delta r^3\mathbb E h
                       \lesssim_\delta r^3.
$$
这里以 $X_t$ 选择覆盖用窗，先验可把有限窗表全部收入报告。截断的 $d$ 是 $\sqrt T$ 的有界 Lipschitz 函数，所以同一上界控制 (2) 对应的平方差。

在其余部分，只须给辅助桥的无筛选极限。对 $0<\zeta-t<\epsilon$，若 $|b-X_t|\le r$ 却有 $F(X_t)=0$，则 $F(b)\le C r$。终点密度为 $F$ 乘有界的起窗势，再除以固定正常数，故此事件以 $dt$ 积分后至多 $C\epsilon r$。

另一方面，
$$
     \mathbb E\int_{(\zeta-\epsilon)_+}^{\zeta}
                  \mathbf1_{\{|X_t-b|>r\}}\,dt
                                       \lesssim \epsilon^2/r^2 .
$$
事实上用[换时布朗参考律](../duplicate/visible.md#结论)，对辅助桥起窗 $w_2$，先积分至 $X_t=x$ 的全部可能过去，得到 $G*w_2$ 的有界因子。再对 $b$ 及余时 $0<u<\epsilon$ 积分，所得上界为
$$
       C\|G*w_2\|_\infty\|F\|_1
                    \int_0^\epsilon P_u(0,B_r^c)\,du ,
$$
其中 $P_u$ 是含死亡的对称半群。由[换时上界](../passage/budget.md)，$P_u(0,B_r^c)\lesssim u/r^2$。具体地，用布朗尾控制为换时量 $S_u$ 的 $C(1\wedge S_u/r^2)$ 再取均值，按 Laplace 指数 $\Psi$ 这是 $O(1-e^{-u\Psi(r^{-2})})$，用 Bernstein 函数在 $[1,\infty)$ 至多线性即可。

取聚点时前段的成功和筛选都可单独保留。$t$ 独立均匀，$\zeta-t=0,\epsilon$ 的边界无质量，故可在极限中作上述划分。合计并除回 $\epsilon$ 得
$C_{\delta,M}(r^3/\epsilon+r+\epsilon/r^2)$，取 $r=\epsilon^{2/5}$ 即为 (2)。
