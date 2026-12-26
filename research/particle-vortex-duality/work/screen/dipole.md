# 用同背景两磁腿读取几何流的一点函数

**条件定理，研究推导待复核。** 取[同背景真空归一](ratio.md)的非零全格距磁极限、磁共形、标准柱界和磁应力 $B>0$。不要求原格流的应力零能量部分已消失。取复磁单位 $Z$，$E Z(x)\bar Z(y)=|x-y|^{-q}$，$q=2\Delta$。记 $B_J>0$ 为[反对称双磁模板](../radial/template.md)的平方。$A$ 是光滑紧支实一形式，$|n|=1$，$x_\pm=x\pm\epsilon n/2$。定义
$$
 L_\epsilon(A;x,n)=
    \frac{\epsilon^{q-2}}{4\pi B_J}\,
       \Im\left(e^{i\int_{[x_-,x_+]} A}
                      F_{(-1,1)}(x_-,x_+;A)\right).
                                                                    \tag{1}
$$
虚部在复参数下按两个相反荷表及相反线积分之差除以 $2i$ 延拓，**不反转**两项的背景。线积分沿直线。这里 $F$ 的分母也在 $A$ 下取值。

则存在连续的实向量函数 $J(A;x)$ 及 $\tau>0$，使
$$
           \boxed{\quad
          L_\epsilon(A;x,n)=n\cdot J(A;x)+O(\epsilon^\tau).
                     \quad}                                       \tag{2}
$$
误差对 $n$、中心所在紧集及固定紧支的 $C^2$ 有界实背景一致。对有限实窗族，在实参数紧集的某个复邻域内有局部一致全纯收敛，允许任意次源导数。极限满足
$$
 \begin{aligned}
       J(A+d\xi;x)&=J(A;x),\qquad J(-A;x)=-J(A;x),\\
       J(g^*A;x)&=\lambda_g(x)^2 R_g(x)^{\mathsf T}J(A;gx).
 \end{aligned}                                                      \tag{3}
$$
这里 $Dg=\lambda_g R_g$，图和测试如[同背景的变换律](ratio.md#结论)。在完全互离处，$J$ 的各次背景导数为规范流的截断核，详见[有效作用](action.md)。尤其 (1) 在背景有非零旋度的点也适用。尚未将它等同于原格真空负对数配分的全导数。

## 实角乘子和无场小球

先在原格用格距 $1/N$。用 $U(B)$ 表[角积分的实扭转乘子](square.md#外部扭转下的壳预测)，令 $V_N(B)=E U(B)$。在以格点为中心的对称点对上取
$$
       W_{\epsilon,N}=
       \frac{\epsilon^{q-2}}{4\pi B_J u_1(N)^2}
                   \Im(\bar z_{x_{-,N}}z_{x_{+,N}}).
$$
两端取整满足关于所选格中心的准确反演，分离极限不受影响。实角背景下去掉 (1) 中直线相位所给的读数就是
$\lim_N E[W_{\epsilon,N} U(B)]/V_N(B)$。按[实角二次界](ratio.md#分母及互离核)，若 $B$ 是固定数目的实窗之和，各窗在自己的尺度 $r$ 上有界，即 $r^{-1}u((\cdot-z)/r)$ 且 $u$ 在固定盒的 $C^{0,\gamma}$ 有界，$1/2<\gamma<1$，则 $\liminf_N V_N(B)\ge c>0$，与这些固定正尺度无关。用各尺度 $rN$ 的真空矩及三角不等式即可。下文都先固定所有这些尺度送格距。

设实 $B$ 避开距 $x$ 小于 $r$ 的球，$\epsilon\le c r$，常数 $c$ 充分小。则
$$
 \begin{aligned}
   \limsup_N |E W_{\epsilon,N} U(B)|&\le C r^{-2},\\
   \limsup_N |E(W_{\epsilon,N}-W_{\epsilon',N}) U(B)|
            &\le C r^{-2}(\epsilon/r)^\sigma
                          \qquad(\epsilon/2\le\epsilon'\le\epsilon).
 \end{aligned}                                                       \tag{4}
$$
同向同心，$\sigma>0$。亦可换成几种方向的固定线性组合，只要维二向量投影相消。事实上 $W_{\epsilon,N}$ 在半径 $c' r$ 的壳预测一阶绝对矩有第一行上界，差有第二行上界。证明同[式 (2) 的单镜传递](square.md#外部扭转下的壳预测)。在起始半径 $C_0\epsilon$ 时先把两磁腿各用互离小盒预测，付 $C\epsilon^{-2}$。在更远的单镜处，用[径向式 (5)](../radial/template.md#两磁腿在能量二以下的消去)和有限带秩，最低层是 $n\cdot\mathcal J$，更高层隔开 $\sigma$。这给所述两项的单镜界。用[任意幂整壳估计 (11)](../../../ising-to-o-n/work/xy-cft/screen/crossbox.md#任意幂的传递)，再切出四倍自由盒，剩余图上 $E U(B)\le1$。这证明 (4)，常数与外部实 $B$ 的大小和形状无关。由连续极限先取每个固定宽度，(4) 可作二进求和。

以下记 $T_\epsilon(B)$ 为 $E W_{\epsilon,N}U(B)$ 在给定共同聚点的极限，仍未除以 $V(B)$。凡用到有限组测试，可按[逐荷指数上盖](../current/exponential.md#结论)共同提取，所有估计对提取一致。也可用 $T_\epsilon(B)=V(B)$ 乘已知全列的磁商处理所有宽度。

## 环上微分

若 $B$ 及若干微分方向均避开半径 $r$，各方向为上述有界形状的实窗，尺度分别为 $s_j\ge c' r$，则对任意固定阶 $k$ 有
$$
               |\partial_1\cdots\partial_k T_\epsilon(B)|
                                      \le C_k r^{-2}.               \tag{5}
$$
第一步，令 $\epsilon\le C_0 r$，暂不要求避开小球。只对实参数取值，用净流表示在取模时去掉实相位。各槽在 $s_j N$ 用[带荷矩 (2)](../current/exponential.md#结论)，由两磁腿最近距离为 $\epsilon$，正规变化给归一上盖 $C_k\epsilon^{-2}$。实际付出 $\epsilon^{q-2}\min(s_j,\epsilon)^{-q}$，因 $s_j\ge c'\epsilon/C_0$ 足够。此步也适用于一切高阶。

第二步，在避开小球且 $\epsilon\le c r$ 时，对 (4) 第二行的差作一维实参数插值。若 $|f|\le a,\ |f^{(p)}|\le b$，则在实轴上 $|f^{(k)}|\le C_p a^{1-k/p} b^{k/p}$，$p>k$。在长 $l$ 的一段取 $p$ 个等距值，Taylor 插值给 $C_p(a l^{-k}+b l^{p-k})$，选 $l=(a/b)^{1/p}$ 即得。取各方向的有号和再极化，用第一步作高阶上界，$p$ 充分大即给
$$
    |\partial_1\cdots\partial_k(T_\epsilon-T_{\epsilon'})(B)|
                   \le C_k r^{-2}(\epsilon/r)^{\sigma/2}.
$$
从宽度 $c r$ 逐次二分并加最后一个可比步得 (5)。当 $c r<\epsilon\le C_0 r$ 时即使微分窗压在中心也由第一步给同阶上界。

## 反演奇的局部读数

取支于 $x$ 附近半径 $C_1 r$ 的实背景 $tD_r$，$D_r$ 是尺度 $r$ 的有界形状。设以 $x$ 为心的中心反演保持 $D_r$ 这枚一形式，即
$$
                  D_r(x+z)=-D_r(x-z).
$$
考虑以下两种情形。

* $\epsilon\le c r$ 且 $D_r$ 避开半径 $r$ 的球。
* $c r<\epsilon\le C_0 r$，此时 $D_r$ 可压住点对。

在原格以取整后的中心为准，按线积分给出相同反演律。令 $H=W_{\epsilon,N}U(tD_r)$，则任意实 $t$ 均有 $E H=0$。其在距中心 $C_2 r$ 的六个近反射范数、同半径的自由盒预测一阶绝对矩，上极限均至多 $C r^{-2}$，$C_2$ 为充分大常数。第一种情形用 (4) 的切盒证明，外部允许任意模一壳测试，反射平方时把两处点对各自切出，真实相位乘子在余图上期望至多一。第二种情形，对壳外测试先按实相位改权，再给定两磁腿各自半径 $c_3\epsilon$ 的互离小盒边界。由[任意实相位的全对齐比较 (3)](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#任意角度与全对齐比较)，条件下每腿仍只付 $C u_1(\epsilon N)$，留下的改权总质量至多一。反射平方同用四小盒。这两种估计对 $t$ 一致。

令 $L\gg r$，$B$ 为任意支在半径 $L$ 外的实扭转。按[六向远反射 (1)](../../../ising-to-o-n/work/continuity/prediction.md#结论)，在距离 $h\ge C_2r$ 的反射范数至多 $C r^{-2}\sqrt{r/h}$。由整壳估计 (11) 取幂大于一，送至 $c_4 L$，切盒后即有
$$
                  |T_\epsilon(B+tD_r)|\le C r^{-2}\sqrt{r/L}.
$$
这里用到两组扭转边不交。用 (5) 及其第一步给二阶界，实轴插值给
$$
               |\partial_{D_r}T_\epsilon(B)|
                         \le C r^{-2}(r/L)^{1/4}.                  \tag{6}
$$
此处若不用局部反演，仅靠 (5) 会在下面逐环付一个常数。

## 完整背景及相位

在 $x$ 附近作径向规范。可加一枚紧支梯度，其势在一固定小球中取
$$
            -\int_0^1 A(x+t z)\cdot z\,dt\qquad(y=x+z).
$$
由 (1) 的规范不变性不改读数。以下仍记新场为 $A$。小球中有 $A(x+z)\cdot z=0$，特别直线相位为零，且 $A(x+z)=F z+O(|z|^2)$，$F$ 为反对称矩阵。余项的一阶导数是 $O(|z|)$，由原场的 $C^2$ 上界直接微分径向规范公式即可。

取光滑偶截断 $\chi$，单位球内为一、二倍球外为零。置 $A^r=(1-\chi((\cdot-x)/r)) A$。对于 $\epsilon\le C_0 r$，
$$
     A^r-A^{2r}=r^2 D_r + r^3 E_r ,
$$
其中 $D_r$ 由 $F z$ 项给出，满足 (6) 所需反演律，$E_r$ 也有尺度 $r$ 的有界形状。取 $L$ 在 $2r$ 的二进倍数中且 $L\asymp r^{1/9}$。由 (5) 的一次和二次界，
$$
 \begin{aligned}
 T_\epsilon(A^r)-T_\epsilon(A^{2r})
     &= r^2\partial_{D_r}T_\epsilon(A^{2r})+O(r)\\
     &= r^2\partial_{D_r}T_\epsilon(A^L)+O(r+L^2)
       =O(r^{2/9}).
 \end{aligned}                                                       \tag{7}
$$
第二步沿各级 $A^{2s}\leftrightarrow A^s$ 积分混合二阶导，方向费用是 $O(s^2)$，故合计至多 $C L^2$。末步用 (6)。最内一级 $A-A^r$，取 $r\asymp\epsilon$，同样分成 $r^2D_r+r^3E_r$，改用允许压住中心的情形。于是 $T_\epsilon(A)$ 换成 $T_\epsilon(A^r)$ 在 $\epsilon\le c r$ 时误差 $O(r^{2/9})$。在此操作中分母始终保留原 $V(A)$。

比较两份可比的 $\epsilon,\epsilon'$，取 $r=\epsilon^\lambda$ 且 $0<\lambda<\sigma/(2+\sigma)$。由 (4)、(7)，两份 (1) 之差为
$$
                 O\big(r^{2/9}+r^{-2}(\epsilon/r)^\sigma\big).
$$
对所有方向的线性关系也有同一估计。用实分母下界及二进求和得 (2)，对每个背景只用一份实际磁商，故不依赖提取。常数仅需控制 $x$ 附近的原场 $C^2$ 范数及 $V(A)$ 的正下界，不依赖远处实角的精细形状。连续性随即成立。

复邻域的结论可用实轴上的速率。对有限族或固定紧支、$C^2$ 有界的有限个方向，由逐荷指数矩，两份相邻宽度之差在实紧集的共同复邻域至多 $C\epsilon^{-C'}$。沿任一实方向作一元延拓，在固定半盘上对模的对数用最大值原理。直径中段有 $O(\epsilon^\tau)$，在靠近中段的较小邻域，半圆弧的调和测度可任意小，故上界仍为 $\epsilon$ 的正幂乘常数。方向可取任意有界实线性组合，复参数逐个写成实部加一条这样的纯虚方向，得共同复邻域内的局部一致收敛。导数由 Cauchy 公式取得。

最后对 (1) 作 Möbius 变换。两端像点的中点趋于 $gx$，间距与 $\lambda_g(x)\epsilon$ 之比趋一，方向趋于 $R_g(x)n$。弧与弦的闭合面积 $O(\epsilon^3)$，故相位差乘上最大 $O(\epsilon^{-2})$ 的读数仍趋零。由[同背景磁核的权](ratio.md#结论)得 (3)。反号律直接由交换两个荷号得到。
