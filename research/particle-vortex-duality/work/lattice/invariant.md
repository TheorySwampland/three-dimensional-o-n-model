# 单极平台决定整数磁荷的表示等价

**研究定理，推导待复核。** 在[单侧真空的局部换荷](shifter.md#结论)及[中性等式](../wallfield/neutral.md#结论)第一条等号的前提下工作。$t$ 为任意实物理质量平方增量，采用可微点或指定单侧真空。记 $\mathcal H_b$ 为整数磁荷 $b$ 的点词扇区。以[连续有序判据](../match/phase.md#点荷的有序判据)定义
$$
           a_d^2=\lim_{r\to\infty}S_d(r),\qquad
                 \mathcal P=\{d\in\mathbb Z:a_d>0\}.
$$
$S_d$ 只读定标点单极的二点，不扣 Maxwell 交叉项。$\mathcal P$ 是子群。以 $\pi_b$ 表原中性线性场酉群网的扇区表示，或它在[双锥对偶网](chargefield.md#中性部分)上的延拓。$\boldsymbol Q$ 为总荷标号。

## 结论

每个 $\pi_b$ 不可约，且
$$
 \boxed{\quad
   \pi_b\simeq\pi_c
     \quad\Longleftrightarrow\quad b-c\in\mathcal P
     \quad\Longleftrightarrow\quad
          \dim\ker (H|_{\mathcal H_{b-c}})=1 .
       \quad}                                                      \tag{1}
$$
不等价时上式的核为零。等价时可以同时交织平移。故这族局域自同构的等价类按 $\mathbb Z/\mathcal P$ 相加。这里只分类由已构造的定标点单极得到的表示。

令 $\mathfrak A_\infty,\mathfrak F_\infty$ 分别由所有双锥的原中性代数与局部场代数在整个直和上生成，取 von Neumann 闭包。则
$$
    e^{i\theta\boldsymbol Q}\in\mathfrak A_\infty
          \quad\Longleftrightarrow\quad
                  e^{i\theta d}=1\quad(d\in\mathcal P).              \tag{2}
$$
若 $\mathcal P=\{0\}$，$\mathfrak F_\infty=B(\mathcal H)$。若 $\mathcal P=l\mathbb Z$，$l\ge1$，则
$$
    \mathfrak F_\infty'=\mathcal Z(\mathfrak F_\infty)
                =\{Z_l\}''\simeq L^\infty(S^1),                    \tag{3}
$$
其中 $Z_l$ 是一枚与平移交换、升荷 $l$ 的中心酉元，属于每只双锥的[完成场代数](chargefield.md#完成带荷的局部代数)。在全直和上它的圆周相位正是剩余的零能简并。未在单个双锥中把原场代数与完成场代数认同。

例如 Maxwell 留数 $w=0$ 时，[平台上界 (1)](../match/phase.md#点荷的有序判据)给 $\mathcal P=\{0\}$，故全部整数荷可区分。充分大正质量时已有 $\mathcal P=\mathbb Z$，全部等价。这里未从 $w>0$ 推出任一非零荷有平台。

## 零能量的可见性

记 $P_0^H=\mathbf1_{\{0\}}(H)$。以 $\xi_{d,s}=B_d(s,0)\Omega$ 表正时间 $s$ 的一枚荷向量。则
$$
 \|P_0^H \xi_{d,s}\|^2
      =\lim_{u\to\infty}(\xi_{d,s},e^{-uH}\xi_{d,s})
      =\lim_{u\to\infty}S_d(2s+u)=a_d^2 .                          \tag{4}
$$
反之，若 $a_d=0$，则 $P_0^H$ 在 $\mathcal H_d$ 上为零。用[原格端点截断 (2)–(3)](../current/visible.md#局部截断与距离无关)取 $q$ 为一枚荷 $-d$ 的表，$p$ 为任意总荷 $-d$ 的正端点，额外乘局部热磁相位 $F$。先共同向正侧推至满足截断几何，零能投影不变。设 $A>0$ 是该处的推进步长，$s$ 是推后的单点高度。对任意固定的大整数 $k$ 先去格距，用其 (2) 在**半程**推进后估计向量差，再用 (3) 控制剩余的范数，得
$$
   \|P_0^H[F M(p)]\|\le
    \|e^{-k A H/2}[F M(p)]\|
               \le\delta_h+C_h^{1/2}\sqrt{S_d(2s+kA)} .
$$
可以只取偶数 $k$。固定 $h$ 送 $k$ 到无穷，再送 $h$ 到无穷，由端点词稠密得结论。这里不从谱底相等推断原子可见性。

## 表示及平移

原中性网和双锥对偶网在直和上生成同一个 $\mathfrak A_\infty$。确实每个双锥对偶观测的像都在某个包含楔的原线性场代数中，由[中性归属 (1)](chargefield.md#中性部分)及开集的内置双锥生成性。故表示间的交织对这两种网相同。

$\pi_0$ 不可约。若 $X$ 与所有中性观测交换，$A$ 为任一中性观测，真空上有
$$
             (\Omega,X e^{iuH}A\Omega)=(\Omega,A e^{-iuH}X\Omega).
$$
两边频谱只可能在零交叠，而[中性时间混合](../mass/addition.md#中性表聚类)给唯一真空。于是 $(\Omega,X A\Omega)=(\Omega,X\Omega)(\Omega,A\Omega)$，循环性给出常量。取一只定位锥 $D$，所有 $\pi_b$ 均由 $\pi_0$ 复合[局域自同构 (2)–(3)](chargefield.md#对偶网上真正的荷加法)得到，故不可约且
$$
          \pi_b\simeq\pi_c\quad\Longleftrightarrow\quad
                              \pi_{b-c}\simeq \pi_0.                \tag{5}
$$

若 $\pi_d\simeq\pi_0$，记 $T:\mathcal H_0\to\mathcal H_d$ 为交织酉元。$T^*U_d(y)T$ 和 $U_0(y)$ 实现同一平移，故只差一个连续特征标，两份能动量谱相差一个固定向量 $(m,p_0)$。
时间谱下端给 $m=m_d$，由[相对论下边界 (1)](../mass/addition.md#结论)及 $T\Omega$ 的能动量，$p_0=0$。若 $m_d>0$，同一结论使真空谱包含
$$
              (\sqrt{m_d^2+|p|^2}-m_d,p)
$$
对每个 $p\ne0$，违反正谱锥。于是特征标恒为一，$T$ 交织平移且 $\ker(H|_{\mathcal H_d})$ 只有一维。

反向若 $\mathcal H_d$ 有零能单位向量 $\xi$，则它由正谱锥为空间平移不变向量。对任一双锥中性观测 $A$，在真空上有
$$
      \pi_0(\alpha_x A)
                 \ \rightharpoonup\ (\Omega,A\Omega) I
                          \qquad (|x|\to\infty,\ x\text{ 纯空间}).
$$
确实每个弱聚点与任一固定双锥代数交换，故为常量，由真空不变性取值。用定位在 $D$ 的外部交织酉元，$|x|$ 足够大后 $\pi_d(\alpha_x A)$ 是该列的同一酉共轭。故 $(\xi,\pi_d(A)\xi)=(\Omega,A\Omega)$。两边都是不可约表示上的循环向量，映 $A\Omega\mapsto\pi_d(A)\xi$ 即为酉等价。结合 (4)–(5) 证明 (1)。

## 中心和剩余的旋转

$\mathfrak A_\infty'$ 的 $(b,c)$ 块就是 $\pi_c\to\pi_b$ 的交织空间，由 (1) 及不可约性，$b-c\in\mathcal P$ 时一维，否则为零。每一个这样的分块单独放入直和仍给有界交织算子。故 $e^{i\theta\boldsymbol Q}$ 与全部这些块交换恰等价于 (2) 右端，双交换子定理即得 (2)。

设 $l$ 为 $\mathcal P$ 中的最小正元。因 $\rho_{l,D}$ 在真空表示中与恒等表示等价，有酉元 $T$ 使 $\rho_{l,D}(A)=T A T^*$。它固定 $D'$ 的观测，故 $T\in\mathfrak B(D)$。以 $\pi$ 表各扇区的直和，$V_D$ 为任意[局部换荷酉](shifter.md#结论)，令
$$
                       Z_l=V_D^l\,\pi(T).
$$
由 $\pi(\rho_{l,D}(A))=V_D^{-l}\pi(A)V_D^l$，$Z_l$ 与全体 $\mathfrak A_\infty$ 交换。它在[完成场代数](chargefield.md#完成带荷的局部代数) $\mathfrak C(D)$ 内，因而也在 $\mathfrak F_\infty$ 内。事实上 $\mathfrak C(D)$ 由 $\pi(\mathfrak B(D))$ 及 $V_D$ 生成，前一代数已在 $\mathfrak A_\infty$。

取 $P$ 与 $D$ 严格类空，则 $Z_l$ 与 $V_P$ 交换。对任一有界局部齐荷元 $Y$，荷为 $c$，$YV_P^{-c}$ 属于包住两定位的一个双锥的中性完成代数，故在 $\mathfrak A_\infty$ 内。于是 $Z_l$ 与 $Y$ 交换，给出中心性。由 $\mathfrak C(Q)=\mathfrak F(Q')'$ 知它属于每个 $\mathfrak C(Q)$。它的各个扇区块都交织平移，证明如下。对相差 $l$ 的两扇区，任一交织酉元使两份平移只差特征标。其时间分量是两质量之差，由 $m_l=0$ 和[谱加法 (2)](../mass/addition.md#结论)为零。空间分量也为零，因为在最低能量处的唯一谱动量为零，包括两质量均零时。

最后对 $\mathfrak F_\infty'$ 中任一 $X$ 按总荷旋转取 Fourier 分量。非零分量的次数必须在 $\mathcal P$ 内，由 $\mathfrak F_\infty'\subset\mathfrak A_\infty'$。次数 $nl$ 的分量乘 $Z_l^{-n}$ 后保荷，故由各扇区不可约性，逐扇区为标量。与 $V_D$ 的交换使各标量相同。Fejér 和强收敛即得 (3) 首个等号及生成性。逐余类用 $Z_l^n$ 识别 $\mathcal H_r$ 和 $\mathcal H_{r+nl}$，$0\le r<l$，则 $Z_l$ 成为 $\ell^2(\mathbb Z)$ 上的双边移位，Fourier 变换给 Haar 圆周。$\{Z_l^n\Omega:n\in\mathbb Z\}$ 是全部零能向量空间的正交基。若 $\mathcal P=\{0\}$，上述交换子只有保荷分量，故为标量。

特别当 $w=0$ 时，(2) 给出总荷的全部酉群属于全局线性场代数。可在增长的有界区中取强逼近。直接以线性磁通窗的指数逼近，见[多尺度测试](sumcharge.md)及[仅用零原子消失的最优读法](causalcharge.md)。
