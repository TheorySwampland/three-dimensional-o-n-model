# 常规占时的尾概率和从坏终点补入的一段

**研究推导，待复核。** 用[常规时间的有序读数](subclock.md#预报与终止)的三维零场最近邻球面、三四分量、偶周期磁化率端点同温周期热力学极限、W、宽二荷纪录、向外幂与合格图。仍读任意归一弱端到 $f$，记 $P\psi=p_{f\psi}/p_f$，$w=f/(\alpha p_f)$，时钟 $t$ 已乘 $w$。$E$ 是共同常规时间集，$H$ 是直到终点前都还能看到常规时间的事件。下面只在联合极限中计算。

## 一份尾概率的等式

给定固定二进时刻 $a$ 的报告 $\omega$，写 $L$ 为终点 $B$ 的条件律，$\mathbb E_a$ 为条件均值，$H_a=H\cap\{T>a\}$。保留全部报告，包括走不到 $a$ 的情形。在报告中用格点是否已结束的极限位，走不到或走到 $a$ 但后面没有时间时把下述 $V$ 置零。取有界非负 Borel 速率 $v$，定义
$$
             V=\int_{E\cap(a,T)} v(X_t)\,dt.
$$
设 $Z$ 为势核 $U=\alpha G$ 的[换时布朗运动](../polar/jordan.md#参考段及相互奇异)，含可能的常数杀死，寿命为 $\partial$。以真实终点所在的区域作测量区，在 $D$ 外速率置零。令
$$
     A_l=\int_0^{l\wedge\partial}(wv)(Z_j)\,dj,\qquad
     J_r=\inf\{l:A_l>r\},\qquad
     d=v/p_f .
$$
对任意有界非负函数 $g$，定义关于 $r\ge0$ 的正测度
$$
   S(dr)g(x)=d(x)\mathbb E_x
       \int_0^\partial\delta_{A_l}(dr)\,
                              \frac{f(Z_l)}\alpha g(Z_l)\,dl .
$$
当 $v$ 在 $D$ 处处严格正，或 $g$ 支于 $\{v>0\}$ 时，连续累加换元给出 $S(dr)g(x)=S_rg(x)\,dr$，其中
$$
      S_r g(x)=d(x)\,
        \mathbb E_x\!\left[\frac{g(Z_{J_r})}{d(Z_{J_r})};
                                             \ J_r<\partial\right] .
$$
零分母时商取零，$d(x)=0$ 时整个值取零。关于 $r$ 只要求几乎处处的值。在上述有密度的情形，对几乎每个 $r>0$，
$$
 \boxed{\quad
      \mathbb E_a[g(B);\,V>r]
       +\mathbb E_a[S_{r-V}g(B);\, H_a^c,\ V<r]
                     =L(S_r g).
       \quad}                                                       \tag{1}
$$
一般情形 (1) 作为 $r\ge0$ 上的测度式使用，第一项乘 $dr$，第二项在 $H_a^c$ 上把 $S(dr)g(B)$ 向右平移 $V$，含可能的零原子，右端取 $L(S(dr)g)$。可同时视为终点测度的等式。第二项非负，故给出了超过每个钟长的终点律上界。被补入的是从实际坏终点出发的参考段。仅用 $\mathbb E_a[V^k g(B)]$ 的逐阶上界本身不能作这一反演。若 $v\equiv1$，则 $S_r1=e^{-r}$，因而 $a=0$ 的总量式就是[一维钟长 (5)](subclock.md#一种指数读数)。

## 逆时钟与正性

以 $K=vP$ 表乘法在左的算子。对 $\lambda\ge0$ 记
$$
          Q_\lambda g=\int_0^\infty e^{-\lambda r}S(dr)g .
$$
由定义，
$$
 Q_\lambda g(x)=d(x)\mathbb E_x\int_0^\partial
      e^{-\lambda A_l}
                           \frac{f(Z_l)}{\alpha}g(Z_l)\,dl .         \tag{2}
$$
故 $Q_0=K$，$Q_\lambda$ 也是有界函数上的有界算子。由在 $0<j<l$ 处的 Markov 性及
$$
    1-e^{-\lambda A_l}
       =\lambda\int_0^l (wv)(Z_j)e^{-\lambda(A_l-A_j)}\,dj
       =\lambda\int_0^l (wv)(Z_j)e^{-\lambda A_j}\,dj
$$
得 $K-Q_\lambda=\lambda K Q_\lambda=\lambda Q_\lambda K$。故
$$
       Q_\lambda=K(I+\lambda K)^{-1},\qquad
             (I+\lambda K)^{-1}=I-\lambda Q_\lambda .              \tag{3}
$$
这里没有声称右边的逆本身保持正性。$v=1$ 时 $K1=1$，由 (3) 及 Laplace 唯一性得 $S_r1=e^{-r}$。

上述算法在 $v$ 可为零时仍成立，因分解所用的中间点 $j$ 上有因子 $wv=df/\alpha$。只用 $J_r$ 而在零分母处略去贡献会丢掉末点落在零速率集的部分，这也是先定义 $S(dr)$ 的原因。

## 从实际终点回到起钟

把累计量限制到 $a$ 以后，取任一 $\mathcal F_a$ 有界读数作乘子，由[任意剂量 (6)](subclock.md#一种指数读数)的同一证明，
$$
       \mathbb E_a[e^{-\lambda V}(I+\lambda K)\psi(B)]
           = L(\psi)+\lambda\mathbb E_a[
                          e^{-\lambda V} K\psi(B);H_a^c].
$$
具体在 $t>a$ 上用 $e^{-\lambda\int_{E\cap(a,t)}v(X_u)du}$，在补偿式两边保留空间乘子 $v$。这一步也适用于给出格点结束位后没有剩余时间的报告，无需另按 $T>a$ 筛选。取 $\psi=(I+\lambda K)^{-1}g$，得
$$
   \mathbb E_a\left[g(B)\frac{1-e^{-\lambda V}}\lambda\right]
       +\mathbb E_a[e^{-\lambda V} Q_\lambda g(B);H_a^c]
                           =L(Q_\lambda g).
$$
各项都是有限正测度的 Laplace 变换，按有理 $\lambda>0$ 同时取条件版本即可。用唯一性得到 (1) 及其测度版本。若 $v$ 在 $D$ 严格正，左右算子按 $dr$ 绝对连续，对生成终点 Borel 族的可数测试再用单调类给出逐 $r$ 结论。

以 $v=1$ 为例，有
$$
    \Pr\{V>r\mid\omega\}
           =e^{-r}\left(1-\mathbb E_a[e^V;H_a^c,\ V\le r]\right)
                               \quad(r\ge0)
$$
由右连续取值。即使早期报告已有活路，仍须保留坏终点项。本页只比较共同常规时间，尚未以同一参考段表示整段奇异时间。
