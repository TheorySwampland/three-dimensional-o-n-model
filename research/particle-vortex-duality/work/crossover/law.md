# 以临界单键协方差定标的全格距热律

**条件定理，研究推导待复核。** 取[最近邻能量的最低分量](active.md)的单盒 (P) 版本。尤其要有非零全格距共形磁场、标准柱曲率一致有界、单盒恢复，且磁场内部单态的最低非真空能量 $d<2$。在 $1/R$ 格距上一律用
$$
\begin{aligned}
      p_R^2&=\operatorname{Cov}_c(E_{(0,e_1)},E_{(Re_2,Re_2+e_1)}),
         & T_R&=R^3 p_R, & b_R(t)&=\beta_\chi-t/T_R,\\
      y&=3-d,& v_R^2&=X_R/R^3,& y_h&=3-\Delta .
\end{aligned}
$$
$t\ge0$ 是每个方向的剂量。实际磁窗 $\Phi_{R,t}(f)=(R^3 v_R)^{-1}\sum_x f(x/R)s_x$ 始终按临界单位读。净流窗 $\mathcal I_{R,t}(A)$ 用正向键上的线积分与真整数流配对。磁点与净流的联合符号按[外荷生成函数](../current/harmonic.md)解释，允许重叠，未将两者放在一个经典概率空间。

## 结论

沿**全部整数 $R$**，无须另假设任何升温极限，有以下结论。

1. 标量真空收缩后的紧支温表及整空间有界非正温表，均有完整的普通磁窗和光滑净流窗联合响应。真实改变的耦合为 $\beta_\chi+f_R(e)/T_R$，热表按[体元弱收敛](../thermal/volume.md#尺度与输入)传递。包括所有流接触和任意固定阶的紧支热导数。齐次 $b_R(t)$ 的磁律、流律记为 $\Phi_t,\mathcal I_t$。对 $L>0$，记 $f_L=L^{-3}f(\cdot/L)$，$A_L=L^{-1}A(\cdot/L)$，有
   $$
       \big(\Phi_t(f_L),\mathcal I_t(A_L)\big)
         \ \simeq\
       \big(L^{-\Delta}\Phi_{tL^y}(f),\mathcal I_{tL^y}(A)\big).    \tag{1}
   $$
   $\simeq$ 表全部联合响应相同，允许多窗。
2. 这是真形变。存在 $c_\Phi>0$ 使
   $$
       \langle Y(z)\Phi_0^a(x)\Phi_0^b(w)\rangle
          =c_\Phi\,\delta_{ab}
             \frac{|x-w|^{d-2\Delta}}{|x-z|^d|w-z|^d} .
   $$
   对每一对非负非零普通同色磁窗和每一枚实有旋流窗，二点或净流方差在每个紧剂量段的减量均至少为某个正常数乘剂量差。临界磁维数满足 $1/2<\Delta<3/4$。这里未对 $c_\Phi$ 求具体数值。
3. 记 $\Psi_t(H)$ 为真实齐次纵场 $H/(R^3 v_R)$ 的增压乘 $R^3$ 的极限，$\mathcal A_t$ 为其在零处的解析半径，$\chi_t$ 为极限点积磁化率。存在 $0\le M<\infty$，使
   $$
   \boxed{\begin{aligned}
      \lim_R Rm_{\rm ax}(b_R(t))&=M t^{1/y},\\
      \Psi_t(H)&=t^{3/y}\Psi_1(H t^{-y_h/y}),\\
      \lim_R R^3 v_R\alpha_{b_R(t)}&=\mathcal A_t=t^{y_h/y}\mathcal A_1,\\
      \lim_R X_R/\chi(b_R(t))&=\chi_t^{-1}
                    =t^{(3-2\Delta)/y}\chi_1^{-1}.
   \end{aligned}}                                                   \tag{2}
   $$
   幂式取 $t>0$。在 $t=0$，首行和末两行的极限为零，$\Psi_0(H)=\Psi_0(1)|H|^{3/y_h}$。$\alpha_b$ 是原格热力学李杨边，$\chi(b)$ 取点积。收敛对移动参数成立。每个 $t$ 的可见磁谱底为 $M t^{1/y}$，两种分离流的谱底均为其两倍。$M>0$、$\mathcal A_1>0$ 及 $\chi_1<\infty$ 三项等价。于是要么一切正剂量都开隙，要么整条剂量轴质量为零。**尚未排除第二种情形。**

## 为何温表不再需要抽列

[真实单键](active.md)给出 $p_R$ 的正规变化和整壳预测上盖。二倍区间的一致性迭代后，[积分热对的尺度条件](../thermal/block.md)在任意 $d<d_0<2$ 成立。磁尺度条件由[全列磁场](../../../ising-to-o-n/work/xy-cft/normalization.md)给出。所有临界互离热磁核已唯一。磁碰撞窗的传递及配对真空减除按[积分热对的截断](../thermal/block.md#恢复任意剂量与磁窗)，故紧支磁响应有唯一极限。再用[整空间热表截断](../thermal/hot.md)，即得实际升温磁律全列收敛。

说明带相位时的唯一性。先在[普通标签分离处](../thermal/partition.md#共同传极限)取任意进一步的共同聚点。用该处的局部规范变换和正幂余量，可把所有流窗从有限多个普通标签的邻域中截走，截去的附加相位为已知端荷因子。每个固定截断把流窗分成若干小盒，每个流组带全部同键接触，组与普通标签之间有相对空隙。此时将热标 $\varepsilon_e/p_R$ 换成[最低标量的缓缩磁模板](active.md#单态模板的一维主项)。差在任何固定比例的隔离壳上的自由盒预测都趋零，其余标签和流组各在自己的小盒上付一次有界预测，仍由[流窗分组](../thermal/partition.md#光滑分块及联合预测)给出。所以逐个换完所有热标不改变极限。

更具体地，若两份聚点不同，把各自缓缩速度再放慢至同一列模板宽度 $\epsilon_j\downarrow0$，每个宽度先取足够细的格距。可在两列都保留固定分离位置下的预测上界和交叉反射平方极限，因为这些只需原热标与普通磁点的固定宽度读数。在每个固定宽度，模板只含有限项互离磁点及真空，与重叠流窗有[全列临界响应](../current/harmonic.md#结论)。两列各取足够细的一步，使读数都与该临界响应相差至多 $1/j$，即得矛盾。最后按[与积分热对相容的截断](../thermal/blend.md#取极限)去掉流截断与普通标签窄对角，传递到全部固定阶和紧支实热参数，整空间用[真实背景](../thermal/background.md)。这个论证保留相位微分中的同键块。

临界 $Y$ 与磁词 $A$ 有正配对，故有一热标对一组互离磁窗的正响应。由[一阶刚性](../radial/rigidity.md)得到一热两磁三点不全为零，再用单一维数 $d$ 的初级律和 Ginibre 得 $c_\Phi>0$。由[真实流投影取等](../../../ising-to-o-n/work/xy-cft/stress/singlebox.md)及[热信号互推](../radial/screen.md)，热流也有见证。[全剂量严格性](../radial/monotonicity.md)给第二项，原文参数 $q=3t$。

## 原温度及同一长度单位

(1) 只需把格距分母改成 $S=\lfloor LR\rfloor$。以 $S$ 计的剂量为 $tT_S/T_R\to tL^y$，磁因子为 $v_S/v_R\to L^{-\Delta}$，流窗本身已按线积分换元。在移动的光滑窗上同一证明成立。对固定 $t$，真实缩放质量的任何聚点由[两流谱底](../thermal/edge.md)唯一决定，紧性用[整格短距磁窗](../thermal/hot.md#同一原列的结论)。也可由[热磁空间内的流](../radial/purity.md#热磁场在原格质量尺度上可见)得可见磁质量等于该聚点。故不再抽列，且对任意 $t_R\to t\ge0$ 收敛。重写同一原格质量即有
$$
              \mathfrak m(tL^y)=L\mathfrak m(t) .
$$
取 $M=\mathfrak m(1)$。连续回零与全正剂量的二分都随之成立。增压及李杨边、磁化率直接由[同列热力学](../thermal/bulk.md)和[李杨边与磁化率](../mass/radius.md)按刚证的全列条件取得。临界热核为 $|x|^{-2d}$，故[零场真空压强](../thermal/scale.md)的三种形式亦适用。

若 $M>0$，令 $\tau=\beta_\chi-b\downarrow0$，$\xi=1/m_{\rm ax}(b)$，则不必先指定子列就有
$$
  \boxed{\quad
        \tau T_{\lfloor\xi\rfloor}\longrightarrow M^{-y},\qquad
        \frac{-\tau m_{\rm ax}'(b)}{m_{\rm ax}(b)}
                       \longrightarrow\frac1y .
        \quad}                                                      \tag{3}
$$
第二式包括每个单侧导数。取 $R=\lfloor\xi\rfloor$。先以两个固定正剂量把缩放质量一严格夹住，由原格单调性得 $\tau T_R$ 落在正紧段。(2) 对所有移动参数的唯一性给第一式。[正质量点的移动导数 (7)](../thermal/lipschitz.md#单侧导数)给第二式。特别 $m_{\rm ax}(\beta_c-\tau)$ 正规变化指数为 $1/y$。取 $a>0$，只需在相同 $R$ 用剂量 $a\tau T_R$ 即得比值极限。磁化率与李杨边在同一半径的振幅为
$$
     \chi(b)/X_R\longrightarrow M^{3-2\Delta}\chi_1,\qquad
     R^3 v_R\alpha_b\longrightarrow M^{-y_h}\mathcal A_1 .
$$
若 $M=0$，相同夹逼的一侧对任意固定 $t$ 都给 $\tau T_{\lfloor\xi\rfloor}\to\infty$。故原格只须在任一趋临界的温度列上控制这份无量纲乘积的上界，就足以使 (3) 成立于所有趋临界温度。
