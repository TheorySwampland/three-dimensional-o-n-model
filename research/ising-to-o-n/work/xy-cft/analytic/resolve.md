# 当前原格的点磁矩和磁窗割线

**研究推导，待复核。** 三维临界零场自由 XY。在[任意磁秩的实际速度段](../precision/speed.md)上，$Q$ 为不含非磁三次正底的参照磁聚点，真格边长 $S=e^t$ 沿[同一条等比轴](cover.md#沿真实原格选步)，$p_0$ 为当前字母律，$q$ 为固定不动字母律，$d=d_0$ 为强距离。用[共同距离](../precision/speed.md#同一参照的距离)和[有限柱的检测](../precision/tangent.md#由有限柱检出同参距离)，特别有
$$
             z\in E_Q,\quad d\asymp |z|,\qquad
                w(t)\le C d^\gamma,\quad 1<\gamma<\rho .
$$
$z$ 是[整盒配对](../equator/reverse.md#结论)在零层的三次系数。考虑 $d>0$ 趋零的序列，$\mathscr L=\log(e/d)$。只使用 $d_j\lesssim d$ 于所需的任意固定倍 $\mathscr L$ 步、[多项式远距的字母乘积](word.md)的上游条件以及 $\mathscr L=o(\min(t^\xi,h_U(t)))$。后一点由[双向余量 (1)](../precision/depth.md#任意磁重数时的双向时间余量)及 $w\le C d^\gamma$。不要求一份已知的磁不动场弧。

## 结论

令 $G_S(x)$ 为[实际尺度的点磁矩](../copy/speed.md#实际磁坐标)，$G_Q(x)$ 为参照磁矩，均以单色单位距二点为一。给定有界位置盒、固定点数 $n$、任意固定 $L>0$。写
$$
          r_i=\min(1,\min_{l\ne i}|x_l-x_i|),\qquad
                              \omega=\min_i r_i .
$$
则对某个 $\epsilon>0$ 有
$$
 \boxed{\quad
   \left|G_S(x)-G_Q(x)-\mathcal V_Q(z)G_Q(x)\right|
                       \le C_n d^{1+\epsilon}\prod_i r_i^{-h},
                  \qquad \omega\ge d^L,\qquad h=\Delta(Q).
         \quad}                                                     \tag{1}
$$
同一式对单色二点以精确格点锚定的真自旋矩仍然成立，位置可取最近格点，远小于误差。任意固定阶的有界紧支磁窗乘积，允许各窗重叠，也有
$$
        G_S(f)-G_Q(f)=\mathcal V_Q(z)G_Q(f)
                       +O(d^{1+\epsilon_1})\prod_i\|f_i\|_\infty .
                                                                    \tag{2}
$$
可固定一组 $r=\dim E_Q$ 的磁点矩 $x_0$ 或光滑磁窗矩，在充分晚的这些时刻有
$$
                 d\asymp |x_0(S)-x_0(Q)| .                          \tag{3}
$$
因此单个固定的 $Q$ 处已经可以按磁矩代替原距离。这里的 $S$ 是实际场，不要求其本身伸缩不动。

## 同一张细表

取固定充分大的 $A$，$k=\lceil A\log_b(1/d)\rceil$，$N=b^k$，$s=S/N$，在 $-k$ 层读原来的单色标记 $m^a$。以任一 $|x_i|\le C$、$\omega\ge d^L$，取 $v_i$ 为 $N x_i$ 最近整点，$\widetilde x_i=v_i/N$。令
$$
          F=\prod_i\tau_{v_i}m^{a_i},\qquad
       B_N=\frac{N^{nh}}{l^n},\qquad
              b_N=c_z-h'_z\log N .
$$
$l>0$ 为 $Q$ 的同色标记最低磁系数，后两个实线性常数取[远标记公式](mark.md#远字母首项的三个系数)。这里 $A>L+1$，可在 $n,L$ 之后加大。各步都有同一通道。由[近点合并 (1)](merge.md)，
$$
    |B_N(p_{-k}-q-D_z)F|\le C_n d^{1+\epsilon}\prod_i r_i^{-h}.     \tag{4}
$$
因为该处的 $d_i^+$ 与 $N r_i$ 可比。$A$ 只影响时间窗的倍数和常数。

在 $q$ 上，用[首磁预测 (4)](mark.md#一枚标记附近)将各腿分别换成磁点，有
$$
 \begin{aligned}
     B_N q(F)&=G_Q(\widetilde x)+O_n(N^{-\eta}\omega^{-C_n}),\\
     B_N D_z F&=\mathcal V_Q(z)G_Q(\widetilde x)
                   +n b_N G_Q(\widetilde x)
                               +O_n(d N^{-\eta}\omega^{-C_n}).
 \end{aligned}                                                      \tag{5}
$$
第一式在 $c\omega$ 半径逐腿预测再用足够高的固定矩，第二式是同一远标记公式。此处能够把 $N$ 取成任意高的固定负幂，故无需在实际场上对高层作谱消项。


## 在实际壁还原每一腿

用 $\sigma_x^a$ 表原格第 $a$ 色自旋，$a_r^2=E[\sigma_0\cdot\sigma_{\lfloor r\rfloor e_1}]$。$M_s^a$ 是当前细层标记给定本格真角后的均值。它反号奇，且空间及内部带号置换等变。故[一荷余项 (1)](../extended/contact.md#一荷的自由壁余项)有同一实标量 $c_s$ 乘 $\sigma_0^a$，且[首磁系数的严格正性](gain.md#标记的首项与余项)给 $0<c\le a_s c_s\le C$。这里 $s$ 指真实历史的格长。逐档核的有限标记可取[接近本色磁窗的版本](../interior/ladder.md#理想字母与用作标记的读数)，同一正性只用其在全格磁窗二阶中的接近及[有界首项](../aperture/principal.md#两种真实预测)。

对每处选独立的小壁半宽 $D_i=\lfloor c r_i S\rfloor$，$c$ 足够小使四倍盒互离。由[同一一荷余项](../extended/contact.md#一荷的自由壁余项)，
$$
        m_{D_i}(M_s^a-c_s\sigma_0^a)
                \le C (a_{D_i}/a_s)(s/D_i)^\alpha,\qquad
        m_{D_i}(c_s\sigma_0^a)\le C a_{D_i}/a_s .                  \tag{6}
$$
私有数各自平均后没有交叉项。于是按[多盒同时切开](../transmission/finite.md#一份真场上的多盒)，每个同时替换的误差项至少多一份 $(N\omega)^{-\alpha}$。由[全尺度增长](../aperture/kernel.md)和当前整个对数窗的收敛，
$$
           a_{D_i}/a_S\le C r_i^{-3/4},\qquad
                   a_S/a_s=N^{-h+o(1)}.
$$
第二式只需 $N^{o(1)}$ 的误差。对 $k$ 个相邻格长，各自的 $\log(a_{b r}/a_r)$ 由[固定倍率的单位比](../column/choice.md#单位随倍率的变化)在本窗口一致趋于 $-h\log b$。没有将 $a_r$ 在全轴设为同一份幂函数。

写 $n_S=\sqrt{N_S}$，其中 $N_S$ 为原格动窗的单色二点常数。由[实际撤窗](../copy/speed.md#实际磁坐标)和 (6)，置
$$
                     a_N=N^h c_s n_S/l >0 .
$$
则
$$
    B_N p_{-k}(F)=a_N^n G_S(\widetilde x)
              +O_n\left(N^{-\alpha+o(1)}\omega^{-C_n}
                                   +d^{10}\right).                 \tag{7}
$$
实际位置为 $s v_i=S\widetilde x_i$。在这些位置从原自旋转到动窗时，每次只动一枚磁腿，用[完整外部差分 (3)](../aperture/kernel.md#完整外部预测)及其它腿的小壁上确界。归一后代价至多 $C e^{-ct^\xi}\omega^{-C_n}$，足以支付任意固定 $d$ 幂。二点分母同理，$n_S=a_S(1+O(e^{-ct^\xi}))/\sqrt2$。

## 两点校准与磁窗

先按 $L,n$ 取 $A$ 足够大使 (5)、(7) 的所有余项不超过 $d^3$，所需时连同下文的移位误差一并计入。对 $0,e_1$ 的同色二点，三个式子合起来给
$$
                  a_N^2=1+2 b_N+O(d^{1+\epsilon}),\qquad
                           a_N=1+b_N+O(d^{1+\epsilon}).
$$
这里可将 $\epsilon$ 限在 $0<\epsilon<1/2$，因 $|b_N|\le C d\mathscr L$。从每个 $n$ 点的 (7) 除去 $a_N^n$，[逐腿球孔减项](fisher.md#球孔插入可按格胞分配)给出 $\mathcal V_Q(z)G_Q$ 的上盖 $C_n d(1+\log(1/\omega))^{C_n}\prod_i r_i^{-h}$。普通 $G_Q$ 亦有无对数的同一位置权上盖。于是主项中所有 $b_N$ 一次项准确相消，得到 (1) 在 $\widetilde x$ 的结论。将 $\widetilde x$ 换回 $x$，普通磁矩由真格差分及其极限支付 $C_n N^{-1}\omega^{-C_n}$，响应由[小孔的连续性](extract.md#从格点到连续位置)支付 $C_n d N^{-\eta'}\omega^{-C'_n}$，只需 $A$ 预先足够大。实际动窗在一格以下的移动也可直接计入撤窗误差。

对 (2) 取 $L$ 充分大。在 $\omega<d^L$，两份普通磁矩的绝对值均由 $C_n\prod_i r_i^{-h_*}$ 控制，某个固定 $h_*<3/4$。实际一侧用[增长 (1)](../aperture/kernel.md)的严格余量及同色 Wick，混色可按逐色配对。具体地，原格两点在对应坐标处以同一单位读时上界为 $C(|x_i-x_j|+S^{-1})^{-2h_*}$，对动窗抹点依然有 $C|x_i-x_j|^{-2h_*}$ 的上界，因 $2h_*<3$ 且动窗为共同光滑轮廓。各同色配对中每边可按两端各自最近点距离计费。也可在原格直接用各腿最近点的小壁预测，再对动窗的积分按 Cauchy。响应多出固定次对数。由[近点积分](collision.md#积分)，该区域的总费用至多 $C_n d^{3L/2}$。其余用 (1)，得 (2)。在原格用未抹点的格胞常值延伸积分时，碰到同一微观格位用有界自旋与 $a_S^{-1}\le C S^{h_*}$ 即可。

最后用[有限个磁检测坐标](flow.md#由有限个磁读数的路径解析地恢复整张表)，选取在 $Q$ 对 $z$ 单射的固定矩。若改用光滑窗，先在这些分离处缩窗，单射仍保持。由 $d\asymp |z|$、(1)–(2) 得 (3)。因而强距离、有限字母柱距及有限磁矩距三者在这些实际样本上等价。
