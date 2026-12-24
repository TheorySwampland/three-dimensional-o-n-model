# 给定平面振幅后的大平方事件

**研究推导，待复核。** 取[平面自旋经验分布](empirical.md#量词)中的三维最近邻零场球面、固定有限 $N\ge3$、偶周期磁化率端点、W 和可积二荷牛顿尺度表。以下从少量磁窗异常大的格胞里取一枚，取得[非线性下解](rigid.md#结论)所需的四个数。选择只用平面振幅，实际筛选可发生在选中桥的终层。

## 结论

取任意非零非负光滑 $F$ 支在 $Q_{1/8}$ 内，令
$$
      G(F,F)=1,\qquad  v=\frac F{G*F},\qquad
            W=W(F),\quad Q=Q(v),\qquad \alpha=1/\sqrt2 .
$$
沿用[格胞中的读数](empirical.md)，每胞都用同样的母窗。$v$ 光滑非负紧支。令 $a$ 为全图真实平面平方振幅表，帽号或 $\langle\ \rangle_a$ 表零场条件 XY 平均，磁窗及二荷均含实际半径。对参数 $B>1$ 记
$$
     W'=W/\sqrt B,\quad Q'=Q/(\alpha B),\qquad
     \mathcal C(a)=
       \big(\langle |W'|^2\rangle_a,\langle |W'|^4\rangle_a,
                   \langle Q'\bar W'^{\,2}\rangle_a,
                   \langle |Q'|^2\rangle_a\big).
$$
第三项为非负实数。

给定任意 $\eta>0$，可先选固定的 $B$ 及 $\pi>0$，使任给 $\theta,M>0$ 时，按所引页安放每尺度 $K$ 个格胞，有
$$
     \Pr\left\{\#\left\{s:
        \#\{i\in s:\|\mathcal C_i(a)-\mathbf1\|_\infty\le\eta\}
                                    <\pi K\right\}>\theta n\right\}
                                        \le O_M(2^{-Mn}) .           \tag{1}
$$
更强地，在[主动臂的共同构造](../replica/between.md#结论)的同一尺度条件下，给定任意 $\epsilon,\theta>0$，可在选好格胞后再取远层间隔充分大，除概率 $\epsilon$ 及至多 $\theta n$ 个尺度外，至少 $\pi K/2$ 个格胞同时有
$$
        \boxed{\qquad
             \sup_{p_-\le p\le a_+}
                   \|\mathcal C_i(p)-\mathbf1\|_\infty\le\eta .
            \qquad}                                                 \tag{2}
$$
用稍小的 $\eta$ 选取 (1) 中的参数即可。$p_-,a_+$ 同[前缀图](projection.md#结论)，都是逐点平方半径。特别在这些格胞上选任一张前缀角图，都可以在其上同时对**所有**非负弱端取[一访下界 (4)](rigid.md#结论)，按 $Q'$ 的速率，常数可固定为 $1/5$。那里的新终窗可以依赖前缀图。尚未把新终窗换成主动臂实际携带的终窗。

## 极限场的一枚大读数

写 $P=G*F$。在 $L^2(v\,dx)$ 上考虑紧算子
$$
                A h=G*(v h).
$$

它半正定且平方可和，因为 $G^2$ 局部可积。$A P=P$，$\|P\|^2_{L^2(v)}=1$。以 $P$ 共轭得相对于 $vP^2\,dx$ 可逆的概率核，在 $v$ 的正区乘自身上有严格正密度。由 Jensen 及其等号，最大特征值为一且单重。设其余特征值为 $0\le\lambda_j\le\lambda_*<1$。在实正交特征基上读平面复高斯场 $\mathcal Z$，可写
$$
 \begin{aligned}
   W&=\mathcal Z(F)=Z_0,\\
   S:=\int v{:}|\mathcal Z|^2{:}
      &=|Z_0|^2-1+U,\qquad U=\sum_{j\ge1}\lambda_j(|Z_j|^2-1),\\
   Q/\alpha&= Z_0^2+J_*,\qquad J_*=\sum_{j\ge1}\lambda_j Z_j^2 .
 \end{aligned}                                                       \tag{3}
$$
$Z_j$ 独立标准圆对称复高斯，模平方的均值为一。确实 $\mathcal Z(v e_j)$ 的方差为 $\lambda_j$。平方展开在二阶均方下成立，由点分裂到对角的二阶积分极限，或截到有限维后以 $G$ 的加权 Hilbert–Schmidt 逼近去截断即可。$\mathbb E e^{(1+c)U}<\infty$ 对某个 $c>0$ 成立，因为每项的对数矩母函数在尾段为 $O(\lambda_j^2)$。$U,J_*$ 还有各固定高矩。

选连续 $0\le \chi\le1$ 支在 $[0,1]$ 内且有正积分，$\chi_B(u)=\chi(u-B)$。令 $p_B=\mathbb E\chi_B(S)$。则
$$
      p_B\asymp e^{-B},\qquad
    \mathbb E\big[\chi_B(S) d(W,Q)\big]=O(p_B/B^2),\qquad
    d(W,Q)=(|W'|^2-1)^2+|Q'-(W')^2|^2.                               \tag{4}
$$
确实给定余项后对均值一的指数变量 $|Z_0|^2$ 积分，窗质量至多 $C e^{-B}e^U$，在 $|U|$ 有固定上界的正概率集合有相应下界。窗内 $B^2d\le C(1+U^2+|J_*|^2)$，按 Hölder 积掉余项即可。以下 $\chi$ 取 Lipschitz。

## 同一振幅下两次角度取样

在格点上取[平滑二次式](empirical.md#量词)中用到的同一份正求积。对每一根实轴 $j$，以 $X_j(h_a)$ 表该轴乘 $\sqrt2$ 以后的格胞磁窗。取 $A=\{1,2\}$，$A^c$ 为其余颜色，$\lambda=2/N,\ c=1-\lambda$。令
$$
    S_I^\circ=\tfrac12\sum_a d_a
        \sum_{j\in I}\left(X_j(h_a)^2-G(h_a,h_a)\right),\qquad
     D_A=\frac1{r^3 b_r}\sum_x v(x/r)(a_x-\lambda).
$$
$S_A^\circ$ 用普通平面磁窗即可读出。在单胞极限上求积变细、平滑度趋零时它在均方下逼近 (3) 的 $S$。

在有界误差 $\min(1,|\cdot|^2)$ 的经验平均中，可以将
$$
                  D_A-\alpha(c S_A^\circ-\lambda S_{A^c}^\circ)
$$
压到任意小。确实该差是 $j\in A,\ k\in A^c$ 各个 $(j,k)$ 平面上 $Q(v)-Q^\circ$ 实部之和除以 $N$，用到了真点总长度为一。按[逐平面的经验误差](empirical.md#先分组再取平滑误差)，也可以给定全部 $a$ 后读这个有界误差的条件期望。给定 $a$ 后两块角图独立，令两次独立的平面样本共用同一份余色样本，两式相减后余色完全消去。因为 $c>0$，得到
$$
        \frac1K\sum_s\sum_{i\in s}
                 \operatorname{Var}_{a}\chi_B(S_A^\circ(i))
                        \le \delta n                                 \tag{5}
$$
除去 (1) 的指数小例外，$\delta$ 可任意小。这里使用
$|\chi_B(u)-\chi_B(v)|^2\le C\min(1,|u-v|^2)$。估计在原图振幅边缘上给出，随后只用条件平面读数，故以后无须在实际余图上另有给定补块的平移公式。

## 由截断转到条件矩

固定 $B$。以下每次要求的误差都可以依赖 $B$ 及 $p_B$。在原图振幅边缘上记
$$
         Y_1=|W'|^2,\quad Y_2=|W'|^4,\quad Y_3=|Q'|^2,\qquad
                       Y_4=\Re(Q'\bar W'^{\,2}).
$$
对任意小的 $\delta>0$ 可选大常数 $L_0$，除指数小例外，在全部格胞中丢掉至多 $\delta Kn$ 枚以后同时成立
$$
    \widehat Y_j\le L_0\ (1\le j\le3),\qquad
         \sum_{i\text{ 保留}}\sum_{j\le3}
                       \widehat{(Y_j-L_0)_+}(i)\le\delta Kn .       \tag{6}
$$
具体地，对每个 $j\le3$ 可将
$$
          \sum_s\left(\frac1K\sum_{i\in s}\min(\widehat Y_j(i),L_0)
                              -\mathbb E_{\rm G}Y_j\right)_+
$$
压到 $\delta' n$，$\delta'$ 任意小。对普通矩用[给定振幅时的乘积界](projection.md#条件角图上两个分母的乘积)，或用条件 Ginibre 后的原图多盘，取到所需任意小的单胞上差。具体在 (2) 的多盘证明中可按任给 $\varepsilon'$ 使归一化生成函数的模上界改成 $e^{\varepsilon' k}$。逐胞取给定单项系数时，将每胞操作写成只取归一化生成函数的常数项乘高斯矩，加上范数 $O(1/\text{盘半径})$ 的余项。选足够大的固定盘再取 $\varepsilon'$ 小，得到所需乘积上界。对二荷用[真二荷截断](empirical.md#真二荷的截断上界)，在其 (4) 左端用 $\widehat{|Q_i|^2}$ 只会更小，因条件角度 Ginibre。再用经验分布的有界条件均值版，$\widehat{\min(Y_j,L_0)}$ 的平均可精确到相应高斯截断值。两者之差非负。先取 $L_0$ 充分大，使高斯尾积分充分小，超限位置按第一个平均计数。再取 $\delta'$ 小，剩余位置的差就是 (6) 的尾项。

还可同时使四个 $\min(\widehat Y_j,L_0)$ 在 (1) 式经验计数的意义下接近各自的 $\mathbb E_{\rm G}Y_j$，包括 $j=4$。这里经验计数指允许取每个尺度的平均与目标之差的绝对值，再对尺度求和。前三个已经证明。第四个先用相同高度截到 $[-L_0,L_0]$，再给定 $a$ 取期望。与 $\min(\widehat Y_4,L_0)$ 相差的绝对值至多 $\widehat{(|Y_4|-L_0)_+}$，由 $|Y_4|\le(Y_2+Y_3)/2$ 控制。在前三项超限的胞也要控制这个误差，为此先对 $\widehat Y_2,\widehat Y_3$ 使用更高的截点 $L_1$。在它们不超过 $L_1$ 的胞上，截在 $L_0$ 的尾项总和至多
$$
     \sum_i\sum_{j=2,3}\big(\min(\widehat Y_j(i),L_1)-
                                         \widehat{\min(Y_j,L_0)}(i)\big) ,
$$
其中对 $i$ 遍历全表。此和小只要求 $L_0$ 足够大。其余胞直接付 $2L_0$ 乘超出 $L_1$ 的胞数，取 $L_1$ 大即可。四个 $\widehat Y_j$ 均非负且逐坐标不减，这是 XY 的角度 Ginibre 和实际半径的单调性。

## 稳定的角图选择

设 $\widehat d\le\zeta$ 时 $\|\mathcal C-\mathbf1\|_\infty\le\eta/3$，可按 Cauchy 取充分小的 $\zeta>0$。先由 (4) 取 $B$ 大到
$\mathbb E_{\rm G}\chi_B(S)d\le\zeta p_B/100$。固定此 $B$。写 $b_i=\widehat{\chi_B(S_A^\circ(i))}$。

取 (6) 的精度足够高，再固定截断 $d_*=\min(d,C(1+L_0))$，其中绝对常数充分大，使
$$
               0\le d-d_*\le C\sum_{j=1}^3 (Y_j-L_0)_+ .
$$
可使 (5) 的 $\delta$ 小到足以补偿 $L_0$。有界经验分布用于 $\chi_B(S_A^\circ)$ 和 $\chi_B(S_A^\circ)d_*$，在取足够细的固定求积后，除至多 $\theta n/4$ 个尺度外，
$$
     \frac1K\sum_{i\in s} b_i\ge 3p_B/4,\qquad
     \frac1K\sum_{i\in s}\widehat{\chi_B(S_A^\circ)d_*}(i)
                                     \le\zeta p_B/50 .
$$
确实单胞极限可先按 (3)–(4) 估计，再按有界连续测试逼近。由 (5) 和 Cauchy，后一式改成 $b_i\widehat d_*(i)$ 时，总平均误差至多 $C(1+L_0)\sqrt\delta$。再用 (6)，除去总数任意小比例的格胞并再允许 $\theta n/4$ 个尺度例外，可在余下格胞上将第一式右边换成 $p_B/2$，第二式的读数换成 $b_i\widehat d(i)$、上界换成 $\zeta p_B/8$。分母仍是 $K$。因 $0\le b_i\le1$，有至少 $p_B K/4$ 枚格胞使 $\widehat d\le\zeta$。这证明 (1)，并可取 $\pi=p_B/4$。这里所有精度均先按固定的 $\zeta,p_B,\theta$ 选，格胞半径充分大即可，不要求单胞收敛有幂速。

## 同时保留全部前缀

用[按终层轨迹取图](../replica/packet.md#以完整路径为条件的反向构造)的假设。$a_*$ 和 $a_+$ 两份边缘各自受原振幅律乘固定幂控制。因此先取足够大的 $M$，在 $a_*$ 上用上面的选择，并在两张表上同时用条件矩的截断平均。由于 $a_*\le a_+$，上一节的 $\widehat Y_2,\widehat Y_3$ 在两表间的截断增量均非负。各自对全部格胞求和，至多是两张表的经验误差之和，可以任意小。用 (6) 再去掉超限的格胞，任意小比例的例外之外，在所选格胞都能要求
$$
                 \mathcal C_2(a_+),\mathcal C_4(a_+)\le 1+\eta_0
$$
及 $\mathcal C_1(a_*),\mathcal C_3(a_*)\ge1-\eta_0$，$\eta_0>0$ 可先代替原来的精度取小。这里四个下标按 $\mathcal C$ 的顺序。

在同一批格胞，另取一份在 $Q_{3/4}$ 有正底的普通窗 $W_0$，逐点支配 $W$。按[同胞的矩界](projection.md#同一尺度内的上界与下界)，再去掉任意小比例的例外，可以要求在 $a_+$ 上 $\langle |Q|^2 |W_0|^4\rangle_{a_+}$ 有固定上界。且 $W_0$ 方差由 $a_*$ 上 $W$ 的方差从下控制。故 $a_*$ 上由 $W$ 两端选的桥对 $v$ 的实际时间二阶矩有上界，直接用[前缀的二访](../replica/between.md#同一小胞的可积上界)及条件角度 Ginibre。常数允许依赖已经固定的 $B$、母窗及误差。

最后固定全部模板，按[旧势贡献](../replica/remote.md#结论)取足够长的固定间隔。在选中的格胞上，条件于 $(\alpha_{\rm path},\beta_{\rm path},a_*)$，从 $a_*$ 到 $p_-$ 的 $\mathcal C_1$ 损失均值可压到任给的 $\xi>0$，$\mathcal C_3$ 的损失均值至多 $C\sqrt\xi$，如[给全部前缀的转移](projection.md#传到所有前缀)。此处 $\alpha_{\rm path},\beta_{\rm path}$ 表两条实际臂，区别于磁链系数。两项分别是按 $W'$ 两端普通桥积分的
$$
                         1-e^{-T^\gamma(U)},\qquad
            2(v'T^\gamma)(1-e^{-T^\gamma(U)}) ,
$$
其中 $U$ 为该层以前的远势表，$v'$ 为 $Q'$ 的实际格点权。第二式只需上段的二阶界。对于给定格胞列表，旧势的例外尺度可以事先压到任意小比例。对其余格胞的非负损失求和，用 Markov，不必要求各格胞的删圈独立。取 $\xi$ 足够小即可用总概率 $\epsilon$、例外尺度 $\theta n$ 及至多一半候选格胞的余量，保证 $\mathcal C_1(p_-),\mathcal C_3(p_-)\ge1-2\eta_0$。

由逐点单调性，对所有中间表同时有相同的四个单边界。再用
$\mathcal C_1^2\le\mathcal C_2$ 和 $\mathcal C_3^2\le\mathcal C_2\mathcal C_4$，取 $\eta_0$ 充分小得 (2)。最后引用[定长窗的结论](rigid.md#结论)时，任意预定精度都有一个固定的四矩门槛，否则可取违背该结论的图列。
