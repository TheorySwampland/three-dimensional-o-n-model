# 每个聚点各有两份近光切分的实空间

**研究推导，待复核。** 三维自由 XY 在 $\beta_\chi$。将[近光切分的两个实空间](../modular/envelope.md)改成每个磁场聚点上各一对。保持同一场上的高度正齐次、半侧模包含及谱序。横向长度变化时才换到同一轨道内的另一份场。下述构造不需要压强或全格距唯一性 W。它未认同强实现与弱投影两份实空间。

## 格距变化的酉

对[方差单位的任意聚点](past.md#整段取等与纯不动场) $P$，记其真磁 Hilbert 空间为 $\mathcal H(P)$，真空为 $\Omega_P$。记 $P_s=S_sP$，各处 $s$ 为对数伸缩参数。对 $\lambda>0$ 有自然酉
$$
     D_\lambda^P:\mathcal H(P)\longrightarrow\mathcal H(P_{-\log\lambda}),
                 \qquad z\longmapsto\lambda z                         \tag{1}
$$
右端只表示时空支撑的变换。确实 $P_{-\log\lambda}(f)$ 与 $P(B_\lambda f)/c$ 同律，其中 $c=\|P^1(B_\lambda p)\|_2$，$p$ 为归一化探针，$B_r f=r^3 f(r\,\cdot)$。所以在磁词上每个测试变为 $cB_{1/\lambda} f$，真空送到真空。这在欧氏正时刻的准备上保持全部内积，反向按逆换元。由严格留白的延拓，同样作用于实时间磁词。复合规律为
$$
             D_\mu^{P_{-\log\lambda}}D_\lambda^P=D_{\mu\lambda}^P .
$$
它将平移参数乘以 $\lambda$，保持 Lorentz 变换参数。沿真实格距 $a$ 上得到 $P$ 时，改为 $\lambda a$ 所得为 $P_{-\log\lambda}$，在同一真转移 Hilbert 空间中两份嵌入由 (1) 逐槽识别。只须[精确换元 (2)](../normalization.md#标度和指数)得到归一化比值收敛，再对严格分离的正时间准备取 Gram 极限。特别不要求该比值与 $P$ 无关。

沿用 $u=x+t,v=x-t$，$V_s$ 表沿 $x$ 的快度 $s$ 推进，$T(a)$ 表 $v$ 增加 $a$，$Y(b)$ 表横向平移。记
$$
          G_N^P=D_{1/N}^P V_{\log N}^P:
                   \mathcal H(P)\to\mathcal H(P_{\log N}).
$$
其坐标作用仍是 $(u,v,y)\mapsto(u,v/N^2,y/N)$。它与 (1) 一样不要求同一空间上的伸缩群。

## 两份实空间

固定 $P$，取任意 $N_j\to\infty$。对每个 $j$ 取一列格距，要求其磁极限**恰为 $P_{\log N_j}$**。这样的列总存在，可将原先实现 $P$ 的格距除以 $N_j$。允许格胞原点在格距内任意放置。对每个 $j$ 先取一次格距超积，沿 $j$ 再取超积，均可任取自由超滤。全部选择记为试验 $\gamma$。在第 $j$ 列磁嵌入以前先施 $G_{N_j}^P$，所得为 $\mathcal H(P)$ 到两层超积的等距 $J_\gamma$。

取有界实剖面 $h$，切分仍取
$$
          C_N(h,L)=\{(x,y):N^{-2}h(Ny)<x<L,\ |y|<L\}.
$$
记 $E_{\gamma,h}$ 为真实切分的自伴真空实空间两层超积再对正整数 $L$ 取递增并和实闭包。定义
$$
 \begin{aligned}
    E_{P,h}^-&=\bigcap_\gamma J_\gamma^{-1}(E_{\gamma,h}),\\
    E_{P,h}^+&=\overline{\operatorname{span}_{\mathbb R}
                           \bigcup_\gamma J_\gamma^*E_{\gamma,h}}.
 \end{aligned}
$$
在 $W_a=\{u>0,v>a\}$ 上取该场全磁词的实闭空间 $E_P(W_a)$。则
$$
            E_P(W_M)\subset E_{P,h}^-
                      \subset E_{P,h}^+\subset E_P(W_m)
                       \qquad(m\le h\le M).                           \tag{2}
$$
确实[局域酉的原格实现](entire.md#闭场与原格代表)对每个 $P_{\log N_j}$ 都可用。紧内测试经 $G_{N_j}^P$ 后有 $x-|t|>M/N_j^2$，横向及远端取足够大固定 $L$，自伴有界磁测试在切分内实现。反楔紧内测试在切分外实现。由[楔实对偶](../action/pair.md#有序词的实闭包)和辛正交即得 (2)。此处每个 $N_j$ 内都先取格距极限，局域实现的格距门槛无须对 $j$ 一致。两份实空间均标准。若 $P$ 为纯白噪声，实空间均为实真空线，下文真空正交补为零空间。

## 高度变化保持同一磁场

两份实空间各自关于 $h$ 反单调。略去相同的上下标 $\pm$，有
$$
 \begin{aligned}
     E_{P,h+a}&=T^P(a)E_{P,h},\qquad
     E_{P,h(\cdot-b)}=Y^P(b)E_{P,h},\\
     E_{P,ch}&=V_{-\log c}^P E_{P,h},\\
     E_{P,\lambda^2h(\cdot/\lambda)}
                     &=(G_\lambda^P)^{-1}E_{P_{\log\lambda},h}
                              \qquad(c,\lambda>0).
 \end{aligned}                                                       \tag{3}
$$
第一行按[格胞平移](../modular/envelope.md#换算单位)在物理位置各平移 $a/N^2,b/N$，允许换格胞原点。撤去推进后仅多 $u$ 方向的 $a/N^2$，在固定 $\mathcal H(P)$ 上强趋零位移。此处及其它外框误差都可先把固定 $L$ 略增大，再用反向夹逼。

第二行将 $N$ 换成 $cN$，格距除以 $c$。此时真实磁极限恰从 $P_{\log N}$ 变成 $P_{\log(cN)}$，仍在试验族内。新单位的 $C_{cN}(ch,L)$ 放大 $c$ 倍恰成 $C_N(h,cL)$。而由 (1)
$$
                 D_c^{P_{\log(cN)}}G_{cN}^P=G_N^P V_{\log c}^P .
$$
这是同一源场 $P$ 的两份试验之间的对应。最后一行只将 $N$ 换成 $N/\lambda$，不改格距，故新源场是 $P_{\log\lambda}$，
$$
        G_{N/\lambda}^{P_{\log\lambda}}G_\lambda^P=G_N^P,\qquad
        C_{N/\lambda}(h,L)=C_N(\lambda^2h(\cdot/\lambda),L).
$$
各对应都可双向使用。

## 每个聚点上的谱序

按[一个横向算子](../modular/envelope.md#一个横向算子)在 $\mathcal H(P)\ominus\mathbb C\Omega_P$ 用光向动量 $p$ 和推进的共同坐标 $L^2(\mathbb R_+,dp/p)\otimes\mathcal K_P$，每个符号分别给出
$$
 \begin{aligned}
      E_{P,h}&=e^{-ip A_{P,h}}E_P(W_0),\\
      V_t^{P,h}&=e^{-i(1-e^{-t})p A_{P,h}}V_t^P .
 \end{aligned}
$$
真空上酉取恒等，$V_t^{P,h}$ 是相应 $\delta^{-it/(2\pi)}$。所引证明只用 (2)、(3) 的前三个等式，正能谱和真空唯一性。具体地在 $h\ge0$ 时，$V_t^P E_{P,h}\subset E_{P,h}$ 对 $t\le0$ 成立，两份模群对 $T^P$ 的作用相同。故半侧模包含给出的正生成元与光向动量强对易，并对推进有相同齐次性，因而是 $p A_{P,h}$。一般 $h$ 加常数平移。再由[半轴投影的谱序](../modular/envelope.md#谱序)，
$$
   h\le k\ \Longrightarrow\,
   \mathbf1_{(-\infty,r]}(A_{P,k})\le
   \mathbf1_{(-\infty,r]}(A_{P,h})\qquad(r\in\mathbb R).
$$
相同剖面时 $A_{P,h}^+$ 在这个谱序下不大于 $A_{P,h}^-$。常数剖面给精确的平移楔。因此 $\inf h\le A_{P,h}\le\sup h$，高度正齐次、加常数平移且一致范数一 Lipschitz。此处的高度关系完全在同一份 $P$ 上。没有把 (3) 的最后一式换成该空间的时空伸缩律，也未证明一般剖面的模生成元可加。
