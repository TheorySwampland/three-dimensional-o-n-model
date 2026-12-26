# 实时间局部磁荷生成单极旋转

**研究推导，待复核。** 在[共同 Gevrey 域](real.md)上，把[Euclidean 水平跃变](monopole.md#局部磁通公式)传成实时间的算子恒等式。取普通 GG 的[点词表示](point.md)，时间生成元 $H$，整数扇区标号算子 $\boldsymbol Q$。用[局域性](causal.md)的同一个 $c_0>0$。磁通流按 $j^0=Q$、$j^i=-i A_{\rm E}^i$ 归一。

## 结论

设 $h\in C_c^\infty(\mathbb R^2;\mathbb R)$，$g$ 是实的、阶数 $1<\beta<2$ 的紧支 Gevrey 时间窗，$\int g=1$。令
$$
                 Q(g,h)=\int g(t) j^0(t,h)\,dt .
$$
若对 $\operatorname{supp}F$ 中任一点 $(s,x)$ 有 $h(x)=1$，且
$$
                 |s-t|<c_0\operatorname{dist}_\infty
                           (x,\operatorname{supp}\nabla h)
                       \quad(t\in\operatorname{supp}g),
\tag{1}
$$
则在 $1/2<\alpha<1/\beta$ 的[共同域 $\mathscr E_\alpha$](real.md#共同的实时间测试域)上有
$$
   \boxed{\quad
      [Q(g,h),\mathcal M_d(F)]=d\,\mathcal M_d(F),\qquad
      e^{iu\overline{Q(g,h)}}\,\mathcal M_d(F)\,e^{-iu\overline{Q(g,h)}}
                          =e^{iud}\mathcal M_d(F).
        \quad}                                                    \tag{2}
$$
第二式也对 $\mathcal M_d(F)$ 的闭包成立。这里 $F$ 是同阶的时间测试，空间可取一固定点或作光滑紧支涂抹。若 $h$ 在相应内区恒为常数 $a$，系数改为 $ad$。这项结论来自真实单位磁通，不是把外荷表的形式标号指定为局部生成元。

## 相对时间的解析延拓

先固定单极 $X=\mathcal M_d(x)$ 在时间零，以 $Y=Q(h)$ 移动时间。两端取[基本词域](monopole.md#改变磁荷的算子)中的 $u,v$，各有一段固定热余量。与[横向反射页](causal.md#将两端都准备在一侧)同记
$$
     F_+(z)=(u,X e^{-zH}Y e^{zH}v),\qquad
     F_-(z)=(u,e^{-zH}Y e^{zH}Xv)
$$
于虚轴右、左的两条窄条带。按 $z$ 求导时，在移动位置把 $Y$ 换成 $-[H,Q(h)]$，即空间磁通 $A_{\rm E}(\nabla h)$。令 $l=c_0\operatorname{dist}_\infty(x,\operatorname{supp}\nabla h)$。于是对 $|t|<l$，$F_+'$ 和 $F_-'$ 在 $z=-it$ 的 Gevrey 边值相同。这是[相对时间局域性](causal.md#实时间的边值)应用于 $X$ 和空间磁通，后者有多个分离的空间小片时逐片使用。这里的两端词无需再限制空间位置。

说明为何可从该边值等式恢复常量的数值。两条导数有跨越每个上述虚轴小段的共同全纯延拓。取实的紧支 Gevrey 近似单位 $\eta_\delta$，沿虚轴卷积两条导数。对任一稍小开段，在 $\delta$ 充分小时卷积后的边值连续且相同；连续性来自[能带公式 (6)](real.md#共同的实时间测试域)，对核的平移在紧集上一致成立。因而两侧卷积后由 Morera 定理拼成全纯函数。还要使界不依赖 $\delta$。在更小紧集内以固定半径的径向 Gevrey 光滑核作复平面平均，积分为一。全纯函数的平均即中心值。先按每条竖线积分，该时间测试是固定核的切片与 $\eta_\delta$ 的卷积，其支撑一致有界，Gevrey 导数常数一致，因导数只须给固定核。用同一能带公式，整个平均有一致上界，包括任意靠近虚轴的两侧。取正常族极限给所述延拓，因在两个开半区分别已有普通全纯极限。

对这个共同导数取原函数，$F_-$ 和 $F_+$ 的延拓之差因而为一个常数。沿实轴从负、正两侧趋零，这个常数由[水平跃变 (7)](endpoint.md#水平切片和-ward-式)给出，
$$
               F_-(0)-F_+(0)=d h(x)\,\mathcal M_d(x)[u,v].
\tag{3}
$$
这里单极在正时间词记号用欧氏荷 $-d$，故下侧减上侧为 $+d h(x)$。在整个 $|t|<l$ 上常数相同。此证明不从分离处的导数等式假定接触系数，也不要求两个点型在相同时间可直接复合。

于实时间按 $g$ 积分 (3)，便得固定单极位置的型等式。先延到 $\mathscr E_\alpha$，再将两时刻一起实平移，并在单极处按 $F$ 积分。由[带差快降](real.md#共同的实时间测试域)得 (2) 第一式。时间核随单极实时间一起作相反方向的平移，支撑条件正是 (1)。最后用[线性场的整向量](real.md#线性场的指数)在共同域内对 $u$ 求导或对级数求和，得到第二式。酉群和其逆保持共同域，故等式传到点场闭包。

## 耗尽到整个空间

取[有隙真空的对数截断](infinity.md#真空的对数截断) $h_j$，每个紧集上最终等于一，$\|\nabla h_j\|\to0$。对任一固定的 $g$ 如上，
$$
   \boxed{\qquad
       \overline{Q(g,h_j)}\ \longrightarrow\ \boldsymbol Q
                    \quad\text{按强预解意义},\qquad
        e^{iu\overline{Q(g,h_j)}}\longrightarrow e^{iu\boldsymbol Q}
                      \quad\text{强且在 }u\text{ 紧段上一致}.
          \qquad}                                                  \tag{4}
$$
证明先在点词域比较未作时间平均的水平磁通。对每一固定的基本词 $v\in\mathcal H_b^{\rm pt}$，
$$
                 \|(Q(h_j)-b)v\|\longrightarrow0 .
\tag{5}
$$
按[无穷远相位的证明](monopole.md#反射空间和无穷远荷)在所有外荷下方只留一个真空水平面，另外的 $\nabla h_j$ 读数分成四份，在各自的横向反射板作二阶估计，得到 $O_v(\|\nabla h_j\|^2)$ 的二阶矩。用 Cauchy–Schwarz 分开各项时先在带纯点表的正积分中取模，测试相位均可去掉。最初真空面的二阶矩在与所有点词配对时只需
$$
                    E_0 Q(h)^4\le C\|\nabla h\|^4 .
$$
事实上由中性间隙及[等时能量型 (4)](tail.md#真空的等时能量型)，
$\operatorname{Var}_0 Q(h)^2\le C\sigma_h E_0 Q(h)^2$，而 $E_0 Q(h)^2\le C\sigma_h$，$\sigma_h=c_e^2\|\nabla h\|^2$。可先将平方光滑截断，固定 $h$ 的矩由切片平均和闭性给出。沿初始真空面反射后，另一端点表的平方有与 $j$ 无关的分离上界。于是 (5) 成立，且可逐词相加。

由[有限能带磁流 (3)–(4)](real.md#从空板撤去到有限能带)，还有
$$
      \|(e^{itH}Q(h)e^{-itH}-Q(h))(1+H)^{-1/2}\|
                       \le C(1+|t|)\|\nabla h\| .
\tag{6}
$$
把 $1+H$ 按 $[2^k,2^{k+1})$ 取投影 $P_k'$。相邻或同一带在共轭中作时间积分，各块未加权的范数至多 $C |t| 2^{k/2}\|\nabla h\|$。若 $k\ge l+2$，则
$$
      P_k' Q(h)P_l'
             =\int_0^\infty P_k'e^{-sH}[H,Q(h)]e^{sH}P_l'\,ds ,
$$
因带间隙至少 $2^{k-1}$，范数至多 $C2^{-k/2}\|\nabla h\|$。相反次序用伴随，共轭后相同。乘输入侧权 $2^{-l/2}$，近带与远带各按行列和即得 (6)。固定每个 $h$ 时 $Q(h)$ 在能量型域有定义，见[时间零磁能界](form.md#任意有限能量向量)。

对 (6) 按 $g$ 积分再用 (5)，说明 $\overline{Q(g,h_j)}v\to bv$。对这样的 $v$ 有
$$
       \|(e^{iu\overline{Q(g,h_j)}}-e^{iub})v\|
                        \le |u|\,\|(\overline{Q(g,h_j)}-b)v\| .
$$
有限个整数扇区的基本词张成稠密，延拓给 (4)，预解收敛由正负两条酉群的 Laplace 积分得到。特别 (2) 的内部局部动作与真实磁荷整体的作用一致。
