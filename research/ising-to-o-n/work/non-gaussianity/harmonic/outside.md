# 在单弱腿的磁根响应中消去非线性项

**研究推导，待复核。** 沿用[外壳窗](halo.md#归一化)的三维最近邻零场球面、固定有限 $N\ge3$、偶周期磁化率端点的周期热力学极限、W、内尺度 $r$ 的宽二荷纪录和 $\zeta,K,B,\mathscr E_r$ 的单位。另假设内核有[向外正则半径](../blocktilt/horizon.md#结论)。弱腿 $W$ 只需非负且在每个固定内盒有[常数行 (4)](halo.md#外壳的选取)。例如外尺度 $s$ 的平滑轴窗，$s/r\to\infty$ 且 $s$ 为宽纪录，按与原点的二点归一即满足此条件。

## 结论

对任意固定 $C_0$，允许 $f,g,h$ 为逐格有号权，各支在 $Q_{C_0 r}$，逐点模至多 $C_0/r^3$。则
$$
            \boxed{\qquad
               B(W,f;g,h)=o(\sqrt{\mathscr E_r}) .
                   \qquad}                                         \tag{1}
$$
特别对非负概率窗 $b$，$K(b,b)\asymp1$，$K(W,b)\to1$，故
$$
          \frac{d_{W|b}}{V_b}
           =\frac{B(W,b;b,b)}{K(W,b)K(b,b)}
                                      =o(\sqrt{\mathscr E_r}) .    \tag{2}
$$
若 $\mathscr E_r=O(\Delta_r)$，右边为 $o(\sqrt{\Delta_r})$。这里用三枚内窗和一枚远腿。按两份实际单腿亏损使用[相对根谱 (1)](bilateral.md#结论)时，它与三枚外窗和一枚内腿的估计分别进入乘积。

还有对内窗实轴的谱结论。设 $b$ 为上述非负概率窗，定义正测度
$$
       \frac{\pi_{2t\,\Re\zeta_b}[\Re\zeta_W]}{t K(W,b)}
                  =\int \frac{d\nu_{W|b}(x)}{1+t^2 x}.
$$
它是[单腿根测度](../../../../phase-diagram/work/fieldpower/pole.md#窗的比较)除以总质量。则
$$
       \boxed{\qquad
           \int\frac{x}{\sqrt{\mathscr E_r}}\,d\nu_{W|b}(x)\to0 .
              \qquad}                                               \tag{3}
$$
因此任意 $c>0$ 以上的 $x/\sqrt{\mathscr E_r}$ 区间所含响应质量趋零。$|t|\le C\mathscr E_r^{-1/4}$ 的真实场下，单腿磁化相对于线性预报一致趋一，零点处用连续延拓。只说响应的谱质量，对内窗自身的根数没有作消失断言。

## 两列内源和一枚外标记

记 $\mathcal G$ 为 $\zeta$ 的磁核极限，按 $K=G/g_r$ 取单位。它是[正 Yukawa 混合](../slow/ball.md#结论)。在固定的 $r$ 倍盒内看两列实窗 $x,y$，密度即格点权乘 $r^3$，一致有界。若两列能经[逐点的报告锥](../frame/dual.md#不用选报告的判别式)送至闭未来锥，则
$$
 \boxed{\quad
      \frac{B(W,x;y,y)}{\sqrt{\mathscr E_r}}
       \le \big(K(W,y)+o(1)\big)
             \sqrt{\frac{2B(x,x;y,y)}{\mathscr E_r}+o(1)}+o(1).
       \quad}                                                       \tag{4}
$$
根号内可取非负的误差上界。这里的 $x,y$ 分别是两种荷源。适用的具体报告将在下文构造。

事实上令
$$
       V=-\mathrm i(\zeta_x+\bar\zeta_y),\qquad
                      X=-\mathrm i\zeta_W .
$$
于是
$$
       -\kappa_2(X,V)=K(W,y),\quad
       -\kappa_4(X,V,V,V)/6=B(W,x;y,y),\quad
       -\kappa_4(V)/6=2B(x,x;y,y).
$$
在该固定倍数盒取主特征值单位和亏损四次根 $\eta$。$\eta^4\lesssim_{\rm box}\mathscr E_r$，由[大盒的单位说明](halo.md#两条腿都在外部)。$V$ 的列逐点模至多 $C_{\rm box}/\sqrt n$，$n=r^3$，$X$ 符合[弱单腿条件 (1)](weak.md#设定及结论)。确实主特征值 $\lambda$ 按原始 $G$ 计 $\asymp_{\rm box}n g_r$，故 $X$ 的列为 $\sqrt{\lambda/(2g_r)}W$ 乘一根零方向，盒内协方差为 $G/\lambda$。所需逐行界正由 $K(W,i)=1+o(1)$ 得到。

对 $V$ 改用校正后的列，保持 $X$ 不动。由[弱腿的有号报告 (1)](weakpost.md#记号与结论)在零位取对数导数及一枚外腿，以上三量在同一份报告后与原图的差分别为 $o(1),o(\eta^2),o(\eta^4)$。第一项的校正没有二次扣除，因为只对内窗的配分取了匹配指数，外腿导数用商读出。后验的实稳定性给
$$
     0\le-\kappa_4(X,V,V,V)/6
              \le(-\kappa_2(X,V))\sqrt{-\kappa_4(V)/6}
$$
在校正后的列上成立。确实额外单腿商的留数非负，每个倒根平方至多全部倒根四次和开根，见[单腿交错](../forecast/factor.md#一张有限表)。选一份满足所述误差的有号记录即可。恢复单位得到 (4)。

## 需要的两列

先证明 $B(W,a;b,b)$ 的结论，其中 $a,b$ 均为非负内概率窗，允许密度随格距变化。固定原内盒，把两窗密度延到外面为零。取共同子列，使[外壳结论 (5)](halo.md#外壳的选取)可用，两密度弱星收敛到非负概率密度，仍记为 $a,b$。

取小固定 $\delta>0$，下文只按向外正则常数选择。固定整数 $l\ge1$。用[外壳窗](halo.md#外壳的选取)在 $K_i=2^{k_i}$ 上放概率密度 $h_i$，$i=1,\ldots,l$。要求每个 $[K_i,2K_i]$ 含一枚向外正则半径，$K_1$ 和各相邻比充分大。写
$$
 \begin{gathered}
      P_i=(1-\delta)^{i-1},\quad p_i=\delta P_i,\qquad
      Q_i=(1+8\delta)^{i-1},\quad q_i=8\delta Q_i,\\
      y=b-\sum_{i=1}^l p_i h_i,\qquad
      x=a+\sum_{i=1}^l q_i h_i .
 \end{gathered}
$$
那么 $\int y=(1-\delta)^l$。下面说明可以用于 (4)，即便两个内窗并不重合。

在第 $i$ 壳的支撑上，$G_*=\mathcal G(|z|_2)$，$z$ 为当前位置。各个较小窗及 $a,b$ 的势都为 $(1+o(1))G_*$，此处 $o(1)$ 随 $K_1$ 及各相邻比趋于无穷。事实上正则半径给 $\mathcal G(|z|/2)\lesssim G_*$，对 Yukawa 混合逐项微分得相对一阶界 $C/|z|$。本壳的势为 $O(G_*)$，由[向外正则 (1)](../blocktilt/horizon.md#结论)的指数小于三及体积求和。外壳的势为 $o(G_*)$，由[逐点向外比较](../../continuity/prediction.md#逐点的尺度比较)。先取 $\delta$ 充分小，再按已固定的 $l$ 选择各半径，于是各负壳上
$$
        \mathcal G y\ge\tfrac12 P_i G_*,
          \qquad \mathcal G x\le 2 Q_i G_*,
           \qquad q_i\mathcal G y-p_i\mathcal G x>0 .              \tag{5}
$$
$\mathcal G y$ 在包含支撑的整个固定盒上也有正底。确实取 $v=\sum_i p_i h_i/(\mathcal G y)$ 在负壳上，其余处取零。则 $v$ 连续有界非负，
$$
                    \mathcal G y=(I+\mathcal G v)^{-1}\mathcal G b .
$$
这是[加杀死率的正势](../frame/dual.md#加常数杀死率)，按 Feynman–Kac 下界可用将 $v$ 换为 $\|v\|_\infty$ 时的势。每处有正值，因为无杀死的势为正，且势连续。$\mathcal G x$ 同样有正底。因此
$$
                    x\mathcal G y+y\mathcal G x\ge0
$$
几乎处处，负壳上用 (5)，其余位置两列非负。又 $x+y\ge0$。在所取闭盒上给两列各加常数密度 $\tau>0$，内积不等式就有严格一致余量，两势也都严格正。

## 报告只需放在负壳

用[两行构造](../frame/dual.md#逐点只需两行)，取时间色与第一横色为
$(x+y,x-y)$，此处先已加 $\tau$。其势严格未来，和势的 Lorentz 内积是上节严格不等式的两倍。选连续截断，在所有负壳上等于一，支持远离原内盒且在开盒内。因此报告行只用 $x,y$ 在这些壳附近的值及两份势，连续有界。其余位置原场已经严格未来。可直接用连续报告行。该文[报告正底的证明](../frame/dual.md#锥内解与报告的正底)对这里同样适用，因为势连续且校正后的原像有一致内锥余量。若校正后的列只可测，证明中 $G_{\lambda+b}n$ 仍连续，统一余量由 $n$ 在时间色至少可扣去正常数得到。磁核的单位相差固定正倍数时，只须反向调整精度。

恢复到格点，报告所在的大盒先固定。由[格胞核收敛](../forecast/divisor.md#初始极限)，格胞积分算子在二阶空间按算子范数收敛。对弱星收敛的有界密度，其势还一致收敛，先截去对角附近可积小项，剩下的行在一次空间中相对紧即可。故所选报告的正底和锥内余量均保留。对没有放报告的位置直接用非负性。因此 (4) 适用于实际两列加 $\tau$ 的格点版本。先取格距极限再退 $\tau\downarrow0$。此时固定大盒上，$B$ 的四枚体窗除以 $\mathscr E_r$ 一致有界；带一枚 $W$ 的三窗除以 $\sqrt{\mathscr E_r}$ 亦如此，见[壳窗证明 (5)](halo.md#外壳的选取)末尾的 Cauchy。因此退 $\tau$ 只需一致范数逼近。

## 先去壳，再增加壳数

对固定 $l$，在 (4) 中先送 $r$，再让 $K_1$ 及各相邻比趋于无穷。尽管 $q_i$ 可能随 $l$ 增大，此次取限它们只是固定数。[壳窗的消失 (5)](halo.md#外壳的选取)使左端可把 $x,y$ 换回 $a,b$，根号内也可如此。由 $K(W,y)\to(1-\delta)^l$ 得
$$
     0\le \limsup_r\frac{B(W,a;b,b)}{\sqrt{\mathscr E_r}}
                                         \le C_{C_0}(1-\delta)^l .
$$
根号内换回两内窗后，常数不再依赖 $l$。令 $l\to\infty$ 即得结论。原子列任意，上界对所有允许的两内窗一致。

一般非负内窗第二对先按质量归一。其质量趋零时，用 $B(W,W;b,b)\le K(W,b)^2$ 和 $B(a,a;b,b)\lesssim\mathscr E_r$ 直接估计。因 $B(W,a;b,b)\ge0$，第一枚非负内窗可直接用固定光滑正包络替换。对第二对用半正定 Cauchy，最后各槽拆正负即得 (1)。单腿测度的一次矩为 $B(W,b;b,b)/K(W,b)$，这证明了 (3)。
