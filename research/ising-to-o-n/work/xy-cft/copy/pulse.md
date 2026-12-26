# 两个有界算子之间的范数一传输

**研究推导，待复核。** 三维零场自由 XY 于 $\beta_\chi$，取 [W](../normalization.md) 及[光向复制](pair.md)的
$$
     H=P_u,\quad p=P_v,\quad Q=P_{y^2},\quad
     G_s=e^{isD},\quad T_r=e^{irH}.
$$
不要求角向一次项为算子。令
$$
    H_\pm=e^{\pm i Q} H e^{\mp iQ},\qquad
      W_s=e^{isD}e^{-isH_+/2}e^{isH_-/2},\qquad
                 B_s=\frac{W_s-W_s^*}{2i}.
$$
$B_s$ 是自伴收缩。以下 $\sigma=+1$ 或 $-1$，记 $P_s^\sigma(\delta)=\mathbf1_{(1-\delta,1]}(\sigma B_s)$。

## 结论

取[反向曲率](../weakform/curvature.md#一个开盒中的检验)的物理测试，即 $\xi\in\operatorname{Dom}H^2$，支在正紧 $p$ 段和有界 $Q$ 段，定义
$$
              \mathcal R(\xi)=Q[H\xi]-\Re\langle H^2\xi,Q\xi\rangle .
$$
若有一枚这样的向量满足 $\sigma(H[\xi]-\mathcal R(\xi))>0$，则对任意固定 $r>0,\ 0<\delta<1$，
$$
   \boxed{\qquad
       \lim_{s\downarrow0}
         \|P_s^\sigma(\delta)T_r P_s^{-\sigma}(\delta)\|=1 .
           \qquad}                                                  \tag{1}
$$
特别，若在某列 $s\downarrow0$ 上，该范数有严格小于一的一致上界，则

* $\sigma=+1$ 时，W 即得全阶磁共形，因有 $\mathcal R\ge H$，可用[曲率下界](curvature.md)。
* $\sigma=-1$ 时，再取[二进压强前缀均值有界](../entropy/mean.md)亦得全阶磁共形。此时 $\mathcal R\le H$，用[等距半群恢复满射](../weakform/onto.md)和[逐窗比较](row.md)。

尚未取得所需的严格上界。由于相位可以绕圈，(1) 只是单向推论，末节另给不绕圈的试验。

## 先取得一份均值严格移动的向量

可将见证向量选成 $D$ 的域内，且 $q_\xi(t)=Q[T_t\xi]$ 在整个实轴光滑，$q_\xi''(0)=2\mathcal R(\xi)$。具体先在 $G_s$ 上用小支撑光滑函数平均，在 $H^2$ 图域中趋近原向量，并保持稍大的有界 $Q$ 支撑。再用 $F(\eta\sqrt H)$，$F$ 是偶 Schwartz 函数，Fourier 变换紧支光滑且 $F(0)=1$。该算子保持 $D$ 的域，因其经 $G_s$ 共轭的函数按算子范数可微。由[有限传播和图逼近](../weakform/curvature.md#把下界用在整条平移轨道上)，$q_\xi$ 在上述平滑后有所需正则性，且 $H^2$ 图逼近在共同有界 $Q$ 段内，故严格号保持。以下归一化。

对这些向量和它们的 $T_t$ 平移，令
$$
    A(v)=\langle v,Dv\rangle-\tfrac12(H_+[v]-H_-[v]).
$$
$H_\pm$ 只用形式值，按[相位二次式 (5)](../action/speed.md#抛物线)有
$$
        A(T_t\xi)=\langle\xi,D\xi\rangle+2tH[\xi]-q_\xi'(t).
$$
这里 $G_s H G_{-s}=e^{2s}H$，且相位的一次项是 $2\Im\langle H v,Q v\rangle$ 在共同图域上的延拓。故
$$
       \left.\frac d{dt} A(T_t\xi)\right|_{t=0}
                                =2(H[\xi]-\mathcal R(\xi)).
$$
由严格号，某个 $t>0$ 有 $\sigma(A(T_t\xi)-A(\xi))>0$。因 $A(G_s v)=A(v)$，$T_r G_s=G_s T_{re^{-2s}}$，可将 $\xi$ 换成一枚伸缩后的向量，令
$$
                \sigma(A(T_r\xi)-A(\xi))=\alpha>0
                                                                    \tag{2}
$$
对指定的 $r$ 成立。伸缩不改变所需域条件。

## 镜像配平

令 $J$ 为楔模共轭，有
$$
          JHJ=H,\quad JQJ=Q,\quad JDJ=-D,\quad JH_+J=H_- .
$$
这是[楔反射](../action/horizon.md#取交与取并)及 $G_s$ 保持原楔和真空的结论。于是 $A(Jv)=-A(v)$。在两份上用
$$
     v=\xi\otimes JT_r\xi,\qquad
      (T_r\otimes T_r)v=T_r\xi\otimes J\xi .
$$
把 $A$ 按两份中的算子和读取，其初值、终值恰为 $-\sigma\alpha,\sigma\alpha$。每份 $D,H_+,H_-$ 都有有限绝对一阶矩。这里使用了 $T_r J=J T_{-r}$，只用一枚向量就把两份均值精确配平，无需另调荷或另加小能量因子。

## 传到算子范数

给 $s\downarrow0$，取正整数 $n=n(s)$ 使 $sn\to\pi/(2\alpha)$。在 $2n$ 份上用 $v^{\otimes n}$ 及其在 $T_r^{\otimes 2n}$ 下的像。$D,H_\pm$ 在每个两份向量中的谱测度均有绝对一阶矩，故每种量的 $n$ 份和乘 $s$，在两端向量上都按概率趋于该量的两份均值乘 $\pi/(2\alpha)$。这里只逐个使用普通独立大数律。不同生成元无须交换。

因此 $W_s^{\otimes 2n}$ 在初、终两向量上分别与标量 $-\sigma i,\sigma i$ 相差趋零的范数。确实每个酉因子可在同一输入向量上换成相应标量，乘积误差按因子从右向左逐一相加即可。伴随同样成立。故相应的 $B_s$ 表达式在两端分别集中至 $-\sigma,\sigma$。注意这里对 $W_s$ 取张量幂，之后才取虚部。

取 $0\le\chi\le1$ 连续，支在 $(1-\delta,1]$（以 $[-1,1]$ 为定义域），$\chi(1)=1$。在 $2n$ 份表示中
$$
      \chi(\sigma B_s)\,T_r\,\chi(-\sigma B_s)
$$
的范数趋于一。每个 $s,n$ 都可按[光向复制的范数比较](pair.md#算子词的复制)把这个下界传回单份，因为 $W_s$ 在 $2n$ 份上就是张量幂，$\chi$ 可用多项式一致逼近。单份的该范数又不超过 (1) 中的投影夹积范数，得证。

## 不绕圈的版本

令 $F(x)=\max(-1,\min(x,1))$ 并取自伴算子
$$
       C_s=F(sD)-\tfrac12 F(sH_+)+\tfrac12 F(sH_-).
$$
在同一严格号条件下，对每个 $r>0$ 有某个 $\eta>0$，使
$$
       \lim_{s\downarrow0}
       \|\mathbf1_{(\eta,\infty)}(\sigma C_s)T_r
                            \mathbf1_{(\eta,\infty)}(-\sigma C_s)\|=1 .
                                                                    \tag{3}
$$
事实上改取 $sn\to c$，$c>0$ 取得足够小，使两端全部三份均值乘 $c$ 都在 $(-1,1)$。于是在两端分别有 $\|(C_s\pm\sigma c\alpha)v_{\rm end}\|\to0$，按上一节用连续截断取 $\eta=c\alpha/2$ 即得。这个版本只需三份有界连续函数的和，不以指数乘积表示。
