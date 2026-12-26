# 分裂平移后去掉剩余质量的正振子

**条件定理，研究推导待复核。** 在三维零场自由 XY 于 $\beta_\chi$ 采用[两份正平移](../copy/remainder.md)的条件。具体包括 W、二进压强前缀均值有界、一次项的算子核心及[反向曲率的上界](return.md#等价条件) $\mathcal R\le P_u$。下文不设严格正下界。记
$$
    P_u=H_\infty+H_{\rm r},\qquad
    Z_t P_u Z_{-t}=H_\infty+e^{-2t}H_{\rm r}.
$$
两个非负平移强交换。$Z_t$ 为[楔自同构群](../modulus/criterion.md#同一个楔自同构群)。令 $H=\mathsf M^2/4,\ Q=R^2,\ R=\widehat R$，$S_t$ 为质量重数空间上的物理伸缩。

## 结论

在 $p=P_v>0$ 的表示中有
$$
        pH_\infty=k^2/4+H_a,\qquad pH_{\rm r}=H_b,\qquad
        H=H_a+H_b,\qquad H_a,H_b\ge0 ,
$$
两份 $H_a,H_b$ 只在质量重数空间作用，强交换，$H_b$ 还与 $Q$ 强交换。取
$$
            U_s=S_s Z_s,\qquad K_a=H_a+Q,\qquad K=H+Q,
$$
两个和都按闭形式相加。则对 $t>0$，
$$
 \boxed{\begin{aligned}
            q=\tanh t,\quad r=-\log\cosh t,\qquad
            e^{-tK_a}&=e^{-q H_a}U_r e^{-qQ},\\
            e^{-tK}&=e^{-tH_b-q H_a}U_r e^{-qQ}.
 \end{aligned}}                                                     \tag{1}
$$
并且
$$
          \boxed{\qquad
              \ker H_a\ \subset\ \ker Q\ \subset\ \ker H .
                   \qquad}                                         \tag{2}
$$
因此在 $H>0$ 部分，$H_b/H$ 在比值 $1$ 处没有原子。以下推导包含 $R=0$ 的边界。未排除 $H_b$ 的非零连续谱。

## 质量空间的两份伸缩

$H_b=pH_{\rm r}$ 与 $p,k$ 强交换，因为 $P_u$ 及 $Z_t$ 都与这两个平移交换。由[两份正平移](../copy/remainder.md#两份正平移)，$H_{\rm r}$ 与每份光面测度的生成元强交换，特别与 $pY$ 及 $p(Y^2+R^2)$ 强交换。故 $H_b$ 与 $Y$ 强交换，去掉 $k,Y$ 的 Weyl 对。又由 $Z_t$ 与楔推进交换及 $p,P_u$ 的相反权，$H_b$ 与推进交换，因而也不作用于 $p$。这些结论都可先在预解式上取得。由 $H_\infty,H_{\rm r}$ 强交换，$H_b$ 与 $\mathsf M^2$ 强交换。于是定义 $H_a=H-H_b$，用 $pH_\infty\ge0$ 并令 $k$ 的波包支撑趋于零，即得 $H_a\ge0$。还有 $H_b$ 与 $Q$ 强交换，故约化 $K_a$，且 $K=K_a+H_b$。

物理伸缩使 $H_a,H_b$ 按 $S_s^*(\cdot)S_s$ 都乘 $e^{-2s}$。由平移分裂中的第二式，$Z_s^*H_a Z_s=H_a$，$Z_s^*H_b Z_s=e^{2s}H_b$。所以
$$
       U_s^*H_aU_s=e^{-2s}H_a,\qquad
       U_s^*H_bU_s=H_b,\qquad
       U_s^*QU_s=e^{2s}Q .                                         \tag{3}
$$
以上是真实酉群的作用，包含负时间。

## 两个热算子的交换

以下先在 $H_b\le N$ 上工作，令 $V=\operatorname{Dom}\sqrt{H_a}\cap\operatorname{Dom}R$。这里 $\sqrt{H_a}$ 的图域就是 $\sqrt H$ 的图域。$L=i[Q,H]$ 按[半径一次项](../copy/harmonic.md#半径截断的基本式)取形式。在有界 $R$ 段上 $L=i[Q,H_a]$，因为 $H_b$ 与 $Q$ 强交换。对 $v,w\in V$，
$$
              \frac d{ds}\langle v,U_s w\rangle=iL(v,U_s w).
$$
可用[径向一次项的弱导数](../copy/drift.md#径向一次项)。所需图域保持和局部有界性由 (3) 立即得到，弱导数的证明不需要 $H$ 有严格正的收缩率。在 $H_b\le N$ 上可先对原空间两槽作该配对，再限制到谱段。

写 $B=H_a,\ E(q)=e^{-q B}$。$E(q)$ 保持 $V$ 并在此强连续，因在本谱段它等于 $e^{qH_b}e^{-qH}$。后因子的 $R$ 图连续性由[余弦传播的一次交换子界](../copy/harmonic.md#用预解式保留曲率符号)及高斯积分，前因子与 $R$ 强交换。$q>0$ 时 $B^j E(q)$ 对每个固定 $j$ 有同样的保持性，由高斯乘多项式的余弦积分即可。由 (3) 对 $U_s E(q) U_{-s}$ 求导，得
$$
      L(v,E(q)w)= L(E(q)v,w)+2i q\langle v,B E(q)w\rangle .          \tag{4}
$$
再对 $Q(E(q-s)v,E(s)w)$ 在 $0<s<q$ 微分，导数为 $iL(E(q-s)v,E(s)w)$，故
$$
 \begin{aligned}
   Q(v,E(q)w)-Q(E(q)v,w)
       &=i q L(E(q)v,w)-q^2\langle v,B E(q)w\rangle .
 \end{aligned}                                                       \tag{5}
$$
这里 $Q$ 作形式。在微分的两个输入 $u,z$ 上有 $u,Bu,z,Bz\in V$，所以用 $iL(u,z)=Q(Bu,z)-Q(u,Bz)$ 合法。具体可如[曲率配对的图逼近](../copy/harmonic.md#用预解式保留曲率符号)同时按两槽逼近，先以 $H$ 的有界半径光滑测试，最后减掉与 $Q$ 交换的 $H_b$。所用截断可保持 $H_b\le N$，因该投影与 $H,R$ 都交换。导数的 $L$ 表达连续到两端。

## 高斯分解

令 $W(t)=E(q)U_r e^{-qQ}$。$e^{-qQ}$ 为半径高斯乘子，保持 $V$，$q>0$ 时其 $q$ 导数也保持 $V$，在 $q\downarrow0$ 按 $V$ 强趋恒等。对质量图域可按[有界径向相位](../modular/pencil.md#局部相位的精确系数)对固定高斯作伸缩 Fourier 积分，得范数上极限不增，再由图弱连续性得到强连续。$U_r$ 在 $V$ 图域由 (3) 强连续。

固定 $v,w\in V$，记 $z=U_r e^{-qQ}w$。用 $q'=1-q^2=e^{2r},\ r'=-q$，得
$$
 \begin{aligned}
       \partial_t\langle v,W(t)w\rangle
          &=-q'\langle v,BE(q)z\rangle
              +ir'L(E(q)v,z)-q'e^{-2r}Q(E(q)v,z)\\
          &=-B(v,E(q)z)-Q(v,E(q)z) .
 \end{aligned}
$$
最后一步用 (5)。在每个紧正时间段，$W(t)w$ 在 $V$ 连续。取 $v$ 为 $K_a$ 的有界谱段向量，便可解对应的有界算子热方程。由 $W(0)w=w$ 得 $W(t)w=e^{-tK_a}w$，再用稠密性和 $H_b\le N$ 段穷尽全空间。第二行 (1) 由 $H_b$ 的强交换得到。

最后把 (1) 的第一行写成
$$
                 e^{-tK_a}=U_r e^{-q e^{-2r}H_a}e^{-qQ}.
$$
$t\to\infty$ 时 $q e^{-2r}\to\infty$，故对任意 $w$ 有
$$
          \|\mathbf1_{\ker K_a}w\|
                      =\|\mathbf1_{\ker H_a} e^{-Q} w\|.
$$
在 $\ker K_a=\ker H_a\cap\ker Q$ 的正交补上，$e^{-Q}$ 的像在该补空间稠密，故 $\ker H_a=\ker K_a$。而 $\ker R\subset\ker\mathsf M$ 用[二进压强条件消去正质量单点](../modular/density.md#伸缩轨道)。这就给出 (2)。
