# Q1　中层磁化比的联合极限与有限尺度损失

采用[平板变温](slab.md)的圆柱、两份原温度图律与 $B_{n,L}$，仍取 $m_*(\alpha)>0$、$\theta>\alpha$。允许把 $h_L=L^{-1/2}$ 换为任意 $h_L>0$，满足
$$
                         h_L\to0,\qquad Lh_L\to\infty .
$$
记 $R_{n,L}=R_{n,L,\lfloor n/2\rfloor}$。以下不需要沿横截面选择共同聚点。

**结论。** 对任意同时趋于无穷的 $L,n$，
$$
 \boxed{\quad
       \limsup R_{n,L}\le\frac{m_*(\theta)}{m_*(\alpha)},\qquad
       \lim R_{n,L}=\frac{m_*(\theta)}{m_*(\alpha)}
                           \quad\text{若 }nh_L\to\infty .
       \quad}                                                       \tag{1}
$$
特别地，目标无序时，即使厚度比横截面增长慢得任意多，带标签配分比仍必趋零。目标有序时，取 $n=L$ 和 $h_L=L^{-1/2}$ 就能恢复准确的比例。

还有两个不依赖极限次序的界。若 $\chi_\theta<\infty$，则对充分大的 $L$ 和所有 $n\ge2$，
$$
 \boxed{\qquad c h_L\le R_{n,L}\le C(h_L+e^{-c n}).\qquad}          \tag{2}
$$
更精确地，对每个 $0<\lambda<\kappa_\theta$ 和每个充分大的 $L$，在 $n=2^j,\ j\ge1$ 中至多删去 $C_\lambda$ 个厚度，所有其余厚度都满足
$$
                   R_{n,L}\le C_\lambda(h_L+e^{-\lambda n/2}).        \tag{3}
$$
常数可依赖固定的 $\alpha,\theta,N$。当 $n/\log(1/h_L)\to\infty$ 时还有
$$
        \lim \frac{R_{n,L}}{h_L}
              =\frac{\chi_\theta}{N m_*(\alpha)} .                   \tag{4}
$$

## 一　只需测一个转移步

记 $p_L(h)=L^{-2}\log\|T_{\theta,h}\|$，$h=h_L$。用[平板式 (3)](slab.md)，$M_L R_{n,L}$ 为中层磁化。用该页 $c_{j,L}$，由谱测度矩的对数凸性，
$$
           0\le c_{j-1,L}-c_{j,L}\le C/j\qquad(j\ge1).
$$
确实这些非负差不增，总和至多 $C$。常数在 $h\le1$ 一致。

若 $n$ 为奇数，只把正中一步的 $T_{\theta,h}$ 换成 $T_{\theta,h+t}$。该步的场读数是两个相邻层磁化之和的一半，由镜面相等，其均值恰为中层磁化。若 $n$ 为偶数，改紧靠中层的一步，所得是中层及旁层均值。为单独读中层，以下对偶数改用两个半权乘子。设 $n=2l$，$X$ 是一层的分量和，$V(t)$ 为乘以 $e^{tX/2}$ 的算子。则
$$
 \left\langle e^{t X_{\rm middle}}\right\rangle
    =\frac{\|V(t)T^l f_L\|^2}{Z_n}
    \le \frac{\|V(t)T^{1/2}\|^2 Z_{n-1}}{Z_n}
    = \frac{\|T_{\theta,h+t}\| Z_{n-1}}{Z_n}.
$$
最后用 $V(t) T V(t)=T_{\theta,h+t}$。奇数情形前后向量相同，直接用算子范数也给相同上界。对任意实 $t$，Jensen 给出
$$
        t M_L R_{n,L}\le p_L(h+t)-p_L(h)+c_{n-1,L}-c_{n,L}.          \tag{5}
$$
正的固定 $t$ 下先取联合极限，再取 $t\downarrow0$，即得 (1) 上界。取 $t=-h$，有
$$
 M_L R_{n,L}\ge
 \frac{p_\theta(h)-p_\theta(0)}h
       -O\!\left(\frac1{Lh}+\frac1{nh}\right).
$$
这里使用横截面拼接误差 $O(1/L)$。由 $M_L\to m_*(\alpha)$ 得 (1) 等式。若只要求 $R_{n,L}$ 有正的下极限，在 $m_*(\theta)>0$ 时 $nh$ 取充分大的常数也足够。

## 二　中间一段上的切面收缩

先记录一个统一版本的局部收敛。给定有限多个固定相对位置 $x$ 和 $\epsilon>0$，存在 $\eta>0$、整数 $k$ 及 $L_0$。以第 $i$ 层上一点 $z$ 为中心，若
$$
 L\ge L_0,\qquad d_i\ge k,\qquad
 c_{2d_i-2k,L}-c_{n,L}\le\eta ,
$$
则
$$
          |\langle s_z\cdot s_{z+x}\rangle_{n,L}-g_\theta(x)|
                               \le\epsilon .                        \tag{6}
$$
这是[平板式 (4)–(5)](slab.md)的直接有限误差形式。选取中心左右各 $k$ 步的块包住测试，对每个读数及其相反数先选固定的充分小正 $t$，使极限扰动压强的割线误差小于 $\epsilon/3$，因所有零场平移不变态对点积有相同均值。再取 $\eta<t\epsilon/3$，最后取 $L_0$ 使算子范数项收敛误差除以 $t$ 后小于 $\epsilon/3$。端面误差至多为上式的差。这个证明适用于任意固定有限支撑、连续且在所有平移不变零场 Gibbs 态下均值相同的读数。

设 $\chi_\theta<\infty$。对固定 $0<\lambda'<\kappa_\theta$，如[平板切面](slab.md)先取固定 $r$ 使收缩系数有严格余量，再对该割上的全部相对位置取足够小的 $\epsilon$。以下加大 $k$ 使 $k>r+1$。在满足 (6) 条件的每一层，令 $m_i=M_{n,L,i}$，正场额外边贡献保留为 $C_r h$，于是
$$
 m_i\le C_r h + e^{-\lambda'(r+1)}
                  \max_{|j-i|\le r+1}m_j .                           \tag{7}
$$
当 $|i-n/2|\le\delta n$ 时，
$$
 c_{2d_i-2k,L}-c_{n,L}\le
              C(2\delta n+2k)/[(1-2\delta)n-2k]
$$
只要分母为正。故固定充分小的 $\delta>0$、再取 $n$ 充分大，整段均适用 (7)。从中层迭代到段边即得 (2) 上界，有限多个小厚度可增大常数。下界直接用给定纵向绝对值和其余坐标后的符号 Ising，条件磁化至少 $|X_i|\tanh(h|X_i|)$，再用单点条件密度相对先验的一致正下界和 $M_L\le1$。

为证明 (3)，取 $\lambda<\lambda'<\kappa_\theta$ 并固定充分小的 $\xi>0$，使 $\lambda'(1/2-\xi)>\lambda/2$。考虑从 $\xi n$ 到 $(1-\xi)n$ 的层。除有限个小厚度外，所需的端面误差至多 $c_{\lfloor\xi n\rfloor,L}-c_{n,L}$。当 $n$ 取二的幂，每个相邻差 $c_{j-1,L}-c_{j,L}$ 至多出现 $C_\xi$ 次，故所有这些误差之和至多 $C_\xi C$。超过 $\eta$ 的厚度数一致有界，其余厚度在整段迭代 (7) 即得 (3)。

## 三　读出可和区的确切斜率

在有限正场图由旋转有 $m_z=h\sum_y\langle Y_zY_y\rangle$，$Y$ 为任一横轴。按额外纵标签最终到达的场腿分组也给出同一等式，因为固定路径上的颜色可由 $X$ 换为 $Y$，其余权不变。对其中终点在 $Q_r(z)$ 外的各链，在首次出盒的格边切开。放宽终点限制后正是[带公共球面点的切面上界](slab.md#四逐层切开通往纵场的路径)的格边项，无须支付盒内直连场腿的代价。因此在无限长圆柱取极限后有
$$
 0\le m_z-h\sum_{y\in Q_r(z)}\langle Y_zY_y\rangle
 \le C_0\sum_{x\in Q_r(z),\,y\notin Q_r(z),\,x\sim y}
                        \langle s_z\cdot s_x\rangle m_{y_3} .          \tag{8}
$$
$C_0$ 与 $r$ 无关，先固定 $r$ 并令 $L,n$ 充分大。

取 $z$ 为中层点。上节中间一段的迭代说明，所有 $|i-n/2|\le\delta n/2$ 同时有 $m_i\le C(h+e^{-c' n})$。故在 (4) 的增长条件下，(8) 右端的 $m_{y_3}/h$ 最终被不依赖 $r$ 的常数控制。此时 $m_*(\theta)=0$，全平移不变零场态唯一，所以 (6) 的证明也给出固定相对位置的横向二点趋于 $g_\theta/N$。把 (8) 除以 $h$，先取联合极限，右端上极限至多
$$
                   C(2r+1)^2\max_{|x|_\infty=r}g_\theta(x).
$$
再送 $r\to\infty$ 即得 (4)。这里不需对整个圆柱的横向相关另证一致可和。

## 四　留给 Q1 的比较

将[平板式 (8)](slab.md)的中层积分记为 $\mathcal D_{n,L}(\alpha,\theta)$。对 $n=L,\ h_L=L^{-1/2}$，有扩展实数等式
$$
 \lim_{L\to\infty}\mathcal D_{L,L}(\alpha,\theta)
         =\log\frac{m_*(\alpha)}{m_*(\theta)} .
$$
特别地，若 $\chi_\theta<\infty$，则
$$
 \mathcal D_{L,L}(\alpha,\theta)
             =\tfrac12\log L+\log\frac{N m_*(\alpha)}{\chi_\theta}+o(1).
$$
要证目标有序则可反过来利用 (1) 的上界。只需在**任意一列**共同趋于无穷的 $L,n$ 上把 $\mathcal D_{n,L}$ 从上方控制在常数以内。这里允许 $nh_L\to0$，并不要求掌握大厚度下磁化恢复到体值的速率。(2)–(4) 不能代替这个比较，尤其在 $\chi_\theta=\infty$ 而 $m_*(\theta)=0$ 时不能据此推断对数亏损的增长速度。
