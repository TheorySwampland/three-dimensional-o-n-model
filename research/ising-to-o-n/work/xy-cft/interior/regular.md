# 任意弱外根到完整盒的全阶格差

**原格推导，待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$，假设[非零全格距磁极限 W](../normalization.md)及[标准柱曲率界 H](../../os/vector/twist.md)。延用[一荷硬端费用](../pruning/field.md#一荷硬端的费用)的 $M_1(s)$。记 $Q_s(y)=y+[-s,s]^3\cap\mathbb Z^3$，$Q_s=Q_s(0)$，$f_s$ 为 $Q_s$ 上的均匀概率，$a_s^2=G_\infty(0,se_1)$。

## 单点和差分

固定充分大的 $B$。有限自由图在 $Q_{Bs}$ 内完整，外部允许任意原格删弱格边和振幅，$w$ 在 $Q_{Bs}$ 外。读数含各自振幅，$G$ 是当前图复二点，记
$$
                 A_y=G(w,y),\qquad a(s)=G(w,f_s).
$$
对任意固定多指标 $\nu$、$k=|\nu|$ 及 $\epsilon>0$，用单位前向格差，有
$$
 \boxed{\qquad
       \sup_{y\in Q_s}s^k|\partial^\nu A_y|
          \le C_{k,\epsilon}\, M_1(s)^\epsilon a(s).
       \qquad}                                                     \tag{1}
$$
取 $s$ 充分大以容纳这些格差。$k=0$ 时所有 $s\ge1$ 都可用。$w$ 可换成同域的任意非负端权，也可给定此前只在完整盒外行走的普通桥前缀，在其真实余图上用 (1)。若 $a(s)>0$，由[单点下界 (2)](../arm/point.md#固定起点只增加一个三点项)，有
$$
        \frac{\max_{Q_s} A}{\min_{Q_s} A}
            \le C_\epsilon M_1(s)^\epsilon
            \le C'_\epsilon(\log(2+s))^\epsilon .                  \tag{2}
$$
最后一步可先减小前一式中的 $\epsilon$，用[分层选阶 (2)](../marked/layers.md#结论)和[普通桥命中的对数幂界](../fractal/series.md#小盒接触及两阶接线)。若有[正场固定剂量检验](../screening/single.md#单根条件)，则 $M_1$ 一致有界，(1) 的全部固定阶均无损失。

特别地，若 $M\ge M_1(s)$，取任意固定 $\delta>0$、$K\ge M^\delta$，(1) 的费用可以改成 $C_{k,\delta,\epsilon}K^\epsilon$。用 $M\ge\max_{l\le s}\Lambda_L(l)$ 也可，由分层选阶取 $\theta=1$ 即可。这里 $K$ 可以比 $s$ 的任意固定正幂小很多。

## 先保留一份硬端

对 $y\in Q_{2s}$ 取 $S=\partial Q_s(y)$。给出 $S$ 的真实角表后，内外独立。由[任意角与全对齐比较 (3)](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)和 $M_1$ 的定义，
$$
 \begin{split}
       |E[z_w\mid\theta_S]|
          &\le m_{Q_s(y)}(w)
           \le M_1(s)\operatorname{Av}_{j\in Q_{3s}(y)} A_j/a_s\\
          &\le C M_1(s)a(s)/a_s .
 \end{split}                                                        \tag{3}
$$
末步用在 $Q_{5s}$ 中每点的响应至少是该盒平均的固定正倍，再在 $Q_s$ 上平均。$S$ 上全正与 $Q_s(y)$ 上全正对 $w$ 给出相同读数。

对内点有
$$
             \|E[\partial^\nu z_y\mid\theta_S]\|_1
                                  \le C_k s^{-k}a_s .               \tag{4}
$$
确实先在 $Q_{4s}(y)$ 的自由参考用[单镜至壳 (3)](../witten/propagate.md#条件与结论)，取初始半径一，$F=z_0$，$u(l)=a_l/a_1$。全格单镜范数为 $a_{2h}$，$u$ 满足该文 (2)，因正规变化指数 $-\Delta$ 且 $\Delta<3/4$。各差分的条件内核只依赖 $S$ 上角表。在当前图，$S$ 边缘由该自由参考边缘乘固定常数上盖，见[固定比例删边 (9)](../../ising-ii/annulus/twist.md#任意记录与删边集合)及 H。于是 (4) 成立。对每个 $y$ 在作整个差分前选好同一张 $S$，无须对 $S$ 的位置求差。

由条件独立及 (3)、(4)，对任意固定 $k$ 有
$$
          \sup_{Q_{2s}}|\partial^\nu A_y|
                 \le C_k s^{-k}M_1(s)a(s).                         \tag{5}
$$
没有对外端贡献取任何负矩。

## 消矩时只使用一次平均

写 $M=M_1(s)$。对整数 $l\ge1$，令 $U_l$ 为用 $\{0,\ldots,l-1\}^3$ 上均匀概率作前向平移平均的算子，$V=U_l^{k+1}$。对任意固定正整数 $m$ 分成
$$
  \partial^\nu A
    =\partial^\nu[1-(1-V)^m]A+(1-V)^m\partial^\nu A.
$$
取 $l\le s/[4m(k+1)]$。方括号中只含 $V^j$，$1\le j\le m$。$k$ 次差分各移到一份 $U_l$，每份所得核的绝对和至多 $2/l$，还剩一份概率核上确界为 $l^{-3}$。因此第一项在 $Q_s$ 上由
$$
                       C_{k,m} l^{-k}(s/l)^3 a(s)
$$
上盖，用了 $A\ge0$ 和 $Q_{2s}$ 上的平均至多为 $C a(s)$。第二项中每个 $1-V$ 沿坐标望远镜展开，费用至多 $3(k+1)l$ 乘一阶差分。对 $k+m$ 阶用 (5)，得到
$$
       \sup_{Q_s}s^k|\partial^\nu A|
           \le C_{k,m}\big[(s/l)^{k+3}+M(l/s)^m\big]a(s).           \tag{6}
$$
取 $0<\eta<\epsilon/(k+3)$，$m\eta\ge1$，$l=\lfloor s M^{-\eta}/[4m(k+1)]\rfloor$。若 $l\ge1$，代入即得 (1)。若 $l=0$，则 $s<4m(k+1)M^\eta$，用体积比和差分绝对系数得同一结论。有界小尺度的零阶版本直接由体积比得到。

同一证明在 (5) 中可改用
$$
     M_{\rm loc}=1\vee
       \max_{y\in Q_{2s}}\frac{a_s m_{Q_s(y)}(w)}{a(s)}
$$
替代 $M_1(s)$，只要求 $a(s)>0$。从而 (1) 也可保留本图本根的实际费用。若 $\nu=0$，(6) 第一项还可直接写作 $C_m a_y(ml)$，其中 $a_y(u)$ 为 $Q_u(y)$ 上的平均。于是按[尺度比](../saddle/average.md)定义的 $M(K)$，在以零为心、$K\ge 4m$、$s\ge2K$ 时，取 $l=\lfloor s/K\rfloor$ 有
$$
      A_0/a(s)\le C_m[M(2K)+K^{-m}M_{\rm loc}] .                   \tag{7}
$$
这里 $m$ 可任意固定，但 (7) 仍要支付实际硬端。仅凭 (2) 不能控制遍历所有格距的 $M(K)$。
