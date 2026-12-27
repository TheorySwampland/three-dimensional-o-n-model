# 真首达的左接、右接和同点两次翻转

**研究推导，待复核。** 用[首达当前图](likelihood.md#两个方向的首达)的三维最近邻零场单位球面、固定整数 $N\ge3$、偶周期磁化率端点 $\beta_*$ 和原温度周期热力学极限。按[一轴 Walsh 变换](../fock/walsh.md)使用时间无限、横向偶周期的圆柱，先送柱宽，固定格距的前缀按[首达向量](../frame/face.md#保留单轴奇指标)截断再放开。只在磁极限部分假定 W，取 $3/2<\rho<2$ 宽二荷纪录共同子列。

## 一份偶律及两种非负权

固定纵轴 $e$，单色体窗 $X(f)=R^{-3}\sqrt{2/g_R}\sum f(i/R)s_i^e$，$w$ 在开负侧，$h=\theta w$ 在开正侧，均非负非零、光滑紧支。给出首达报告 $\omega$，实际入点 $i$ 本次停留未动，余表为 $q$。裸前缀测度写成 $d\nu$，终窗 $h$ 的桥概率是 $dP_R=r_\omega d\nu/c_R$，其中 $c_R=G_R(w,h)$，并用
$$
      r_\omega=\langle\sqrt2 s_i^e X(h)\rangle_q,\qquad
      \ell(f)=\langle\sqrt2 s_i^e X(f)\rangle_q/r_\omega,\qquad
      a=V_q(h,h)-G_R(h,h).
$$
$V_q,G_R$ 为当前图和原图的磁窗二点，腿含实际半径。

在切面固定横向真值，纵轴取 Walsh 指标。偶指标 $S$ 与奇指标 $T$ 总按 $T=S\triangle\{i\}$ 对应，写 $b_i=\sqrt2|s_i^e|$，$d\lambda$ 是横向先验乘指标计数。正半柱和负半柱各记
$$
 \begin{array}{ll}
    Z=[1],& M=[X(h)],\\
    Z_q=[1]_q^{\rm L},& M_q=[X(w)]_q^{\rm L}.
 \end{array}
$$
左侧使用前缀扣量后的表。$Z$ 为非负单位向量，左侧两个向量按同一常数归一，使 $\langle Z_q,Z\rangle=1$，这个常数须与裸前缀的单位一致。置
$$
 \begin{aligned}
    d\sigma_\omega(S)&=Z_q(S)Z(S)\,d\lambda,\\
    \rho_{\rm R}(S)&=b_i\,M(T)/Z(S),&
    \rho_{\rm L}(S)&=b_i\,M_q(T)/Z_q(S).
 \end{aligned}
$$
这是概率及两份非负权，除数只需在正处使用。由切面一次翻转，
$$
        \sigma_\omega(\rho_{\rm R})=r_\omega,\qquad
        \sigma_\omega(\rho_{\rm L})=r_\omega\ell(w).
$$

对全部前缀有两份边缘比较，
$$
 \boxed{\begin{aligned}
   \int d\nu\,\rho_{\rm R}\,d\sigma_\omega
                 &= M(T)^2\,d\lambda &&\text{按 }T\text{ 送出},\\
   \int d\nu\,\rho_{\rm L}\,d\sigma_\omega
                 &\le Z(S)[X(h)^2]_S\,d\lambda
                                     &&\text{按 }S\text{ 送出}.
 \end{aligned}}                                                     \tag{1}
$$
右接的边缘在完整半柱展开时取等，有前缀截断时改为小于等于。左接的右端相对 $Z^2 d\lambda$ 有一致二阶界，因为其二阶矩正是 $\langle X(w)^2X(h)^2\rangle$。因此在左接的测度上可直接使用[偶指标的横向条件高斯](../fock/even.md#横向条件律)，不需要[首尾同点费用](likelihood.md)。

证明第一式时，$M(T)$ 从左侧展开至第一次入点，给
$\int b_i Z_q(T\triangle\{i\})\,d\nu$。第二式从左侧 $[X(w)^2]_S$ 出发，指定其中一根 $w$ 腿，只保留在和另一根相接以前先入切面的项。沿内部球矩配对走到入步，余下的 $w$ 腿仍在左侧，用当前半径。故所得向量为
$\int b_i M_q(S\triangle\{i\})\,d\nu$。另一些项在开左侧就接完指定的两根腿，剩余面配分有非负的偶系数。可先固定横向真值再展开所有内部键和一层入边，纵向符号权的 Walsh 系数非负。按[首达展开的截断](../frame/face.md#保留单轴奇指标)取限，左接截断还可直接用原来 $w\to w$ 桥的尾界。这里不把给定 $S$ 后的左、右两条臂当成同一条完整的路。

## 两侧固定窗的当前图

下面 $o_P(1)$ 在 $P_R$ 下读取。取固定有限组实光滑磁窗 $f_j$，可在任一侧，允许与已走位置重合。用实向量系数 $u_j$ 组成全部颜色的线性读数 $U=\sum_j u_j\cdot X(f_j)$，把
$$
              E(U)=\exp\left(\tfrac12\sum_{jk}
                     (u_j\cdot u_k)G_R(f_j,f_k)\right),\qquad
              L(U)=\sum_j u_j\ell(f_j)
$$
按双线性延拓。则在复紧集上有
$$
 \begin{aligned}
   \langle \sqrt2 s_i^e e^U\rangle_q/r_\omega
             &= E(U)L(U)_e+o_P(1),\\
   \langle e^U\rangle_q
             &= E(U)\big(1+\tfrac a2 L(U)\cdot L(U)\big)+o_P(1).
 \end{aligned}                                                      \tag{2}
$$
这里是固定窗版本。对开正侧格点的任意平方和收缩已有[全部颜色的强式](../fock/cap.md)。

将窗拆成非负窗的线性组合并添入 $h,w$。每个 $\ell(f_j)$ 紧，因为非负窗时 $c_R E_{P_R}\ell(f_j)$ 至多是原图 $w\to f_j$ 的质量。用[任意前缀的秩一方向](../spur/direction.md#结论)于终窗 $h+w+\sum_j f_j$。相应桥测度在首达处支配原来的未归一测度，停在读完以前的那部分即可。改回 $h$ 归一时只付上述紧的比值。得所有当前图二点为
$G_R(f_j,f_k)+a\ell(f_j)\ell(f_k)+o_P(1)$。确定秩一系数只须代入 $h,h$。

任意固定磁词有活动端时，逐个选择一枚同色腿接活动端，余下各腿在接完的末图读取。乘 $dP_R$ 后每项是 $w\to f_j$ 桥在触面部分的末图矩除以 $c_R$。故[完整道路的末图集中](../saturation/center.md#结论)给 (2) 第一式的逐项系数。这一步对 $w$ 这种左窗同样适用。与已走位置重合时，插入使用余图的实际半径，正好是先走完整路再读末图的单位。

为见局部一致及第二式，取确定性候选违例报告列，所有上述有限参数有界并收敛，逐阶误差趋零。普通磁矩按配对非负，取绝对值后可用一色的共同非负罩窗放大。无外腿由该窗的方差界和单轴 Wick 上界给整函数的局部界。有外腿再用[单腿交错](../traceaxis/tilt.md#与普通源相同的交错)将除以 $r_\omega$ 的量上控为普通配分乘该窗的 $\ell$ 及系数半径。于是可取局部一致收敛子列。

为确定无外腿的极限，取严格正锥的一组颜色参数，即每枚窗取 $u_j=(p_j,\mathrm i v_j)$，$p_j>|v_j|$。沿这组参数同时乘 $z$。无外腿母式与有外腿母式之比在 $\Re z>0$ 有非负实部，理由同[相邻指标的正实部](ellipse.md#正实部)，直接在入点作一次截取即可。极限分母为 $zL(U)_e E(zU)$，其中 $L(U)_e>0$。商为奇函数，正实轴取实值，除零处简单极点外在全平面全纯，虚轴其它位置取纯虚值。因此 Herglotz 表示只有零处原子和线性项。无外腿极限除以 $E(zU)$ 沿该线至多二次，常数和二次系数已定。在开锥内逐个次数作多项式唯一延拓，即得 (2)。

## 读横向磁场的四张表

取仅含横向的固定 $U$，把它切到两侧为 $U_{\rm L},U_{\rm R}$，此处只需使用分别在开侧的窗。作 $2\times2$ 的表
$$
     \mathcal M(U)=\int
       \binom{[e^{U_{\rm L}}]^{\rm L}_{q,S}}
             {b_i[X(w)e^{U_{\rm L}}]^{\rm L}_{q,T}}
       \begin{pmatrix}
         [e^{U_{\rm R}}]_S & b_i[X(h)e^{U_{\rm R}}]_T
       \end{pmatrix}d\lambda .
$$
零剂量四项就是 $1,\rho_{\rm R},\rho_{\rm L},\rho_{\rm L}\rho_{\rm R}$ 对 $\sigma_\omega$ 的积分。前面三项的磁极限由 (2) 得到。记 $B_R=G_R(w,h)$。在任一固定 $\epsilon>0$ 的事件 $\{a\ge\epsilon\}$ 上，复紧集内有
$$
 \boxed{\quad
 \mathcal M(U)=E(U)
 \begin{pmatrix}
    1+aL(U)\cdot L(U)/2 & r_\omega\\
    r_\omega\ell(w) &
      \tfrac2N\big[B_R(1+aL(U)\cdot L(U)/2)+a\ell(w)\big]
 \end{pmatrix}
       +\begin{pmatrix}o_P(1)&r_\omega o_P(1)\\
                        r_\omega o_P(1)&o_P(1)\end{pmatrix}.
        \quad}                                                      \tag{3}
$$
前三项可去掉 $a$ 的门槛。因此右接、左接一份时只剩高斯。左接的误差按 $r_\omega$ 给出，若再除 $\ell(w)$ 需限制其有正底或在左接实际测度上使用。

末项按 Walsh 内积等于 $\langle 2(s_i^e)^2 X(w)X(h)e^U\rangle_q$。在门槛事件上，[上冲时的活动点界 (3)](../spur/barrier.md#任意弱起端桥上的结论)使 $r_\omega=o_P(1)$。将 $2(s_i^e)^2$ 换成 $2/N$ 的误差为 $O_P(r_\omega^2)$。事实上相接的两根 $i$ 腿在无迹差中全消，外接的两根腿都带一份小响应。具体将其余磁腿的模统一放大到固定非负罩窗 $k$ 和同一实轴，删去两根 $i$ 腿自配的项。把两根 $i$ 腿染成同号复腿，其余 $2n+2$ 根罩窗腿中 $n$ 根同号、$n+2$ 根反号。每一种将 $i$ 两腿都外接的指定配对质量都相同，因罩窗腿可以任意重排。指定其中一份相容配对后，用[同号起腿到同一终窗 (2)](../traceaxis/exchange.md#全部负腿取真实终点窗)依次抽取，指定配对至多 $V_q(k,k)^n V_q(i,k)^2$，其中 $i$ 端按 $\sqrt2$ 单位。确实 $(n+2)!$ 种相容配对的等权正好消去该文的阶乘分母，复内积的二也逐边消去。全部可能的外接配对数至多 $(2n+3)!!$。于是各复紧集可求和，且 $V_q(i,k)=r_\omega\ell(k)$。换完以后对 (2) 的第二式在纵轴 $w,h$ 各取一次导数，即得 (3)。

特别 $\sigma_\omega(\rho_{\rm L}\rho_{\rm R})$ 在上冲时有正底，而 $\sigma_\omega(\rho_{\rm R}),\sigma_\omega(\rho_{\rm L})$ 都趋零。两项中的任一权固定截断时，乘积的积分至多是截断值乘另一项的一次矩，趋于零。所以双权的全部质量发生在两权同时趋大的部分。这个结论没有说明两种单权的归一概率彼此接近。
