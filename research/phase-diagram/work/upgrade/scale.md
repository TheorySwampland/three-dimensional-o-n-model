# 比任意固定逆幂的指数还小的右邻磁化

研究推导，待复核。取[三、四分量真实平面](../loading/plane.md)的记号。三维最近邻，$M(\gamma,K,h)$ 是实际体压强的活动场右导数。假定
$$
                   M(\beta,\beta-q_*,0)=0,\qquad 0<q_*<\beta .
                                                                    \tag{A}
$$
不另要求 $\beta$ 在发散集。对任意固定 $0\le q<q_*$，有正常数 $C,c,\rho$ 使充分小的 $h,b>0$ 满足
$$
 \boxed{\begin{aligned}
   W&=\log\log(1/h),\qquad D=\log(1/b),\\
   M\big(\beta+\exp[-C\sqrt{W\log W}],\,\beta-q,\,h\big)
                                       &\le h^\rho ,\\
   M(\beta+b,\beta-q,0)
                         &\le \exp\!\left[-\exp(c D^2/\log D)\right].
 \end{aligned}}                                                       \tag{1}
$$
原各向同性的 $m_*(\beta+b)$，以及冻结在 $(\beta,\beta-q,0)$ 的原半径后测 $\beta+b$ 的自由圆周自发磁化平均，均有第二个上界。特别右端比每个固定的 $\exp(-b^{-p})$ 都小。此处未得到与 $h$ 无关的固定右区间。

## 传递

取 $q<q_1<q_*$，$K_0=\beta-q$，$K_1=\beta-q_1$。在边长最接近 $h^{-4}$ 的偶周期上用[活动边 (2)](growth.md#一条活动键)，场为 $2h$，取
$$
        L=\lceil (C_1\log(1/h))^{1/3}\rceil,\qquad
        k=\lceil \exp(C_2\sqrt{W\log W})\rceil .
$$
$C_1,C_2$ 依次取足够大，则 $k^{1/8}\le L\le\mathcal R(k)$。确实
$\log\mathcal R(k)=(2\epsilon C_2^2+o(1))W$，而 $\log L=W/3+O(1)$。取 $a=64$ 时两份绝对余项在乘周期体积后仍至多 $h^{12}$。由[被动键支付](../enhancement/passive.md#不动活动平面的上尾比较)或[三分量版本](../loading/sign.md#结论)，
$$
       \partial_\gamma M_\Lambda
            \le C k(-\partial_K M_\Lambda)+ h^{12}.
$$
这只在齐次普通键强的参数上用，沿直线把 $\gamma$ 从 $\beta$ 增至 $\beta+b_h$，$K$ 从 $K_1$ 增至 $K_0$，其中 $b_h=\exp[-C\sqrt{W\log W}]$，$C>C_2$ 足够大。由此
$$
      M_\Lambda(\beta+b_h,K_0,2h)
                         \le M_\Lambda(\beta,K_1,2h)+h^{11}.
$$
有限周期每点压强与体压强差至多 $O(h^4)$。在左端用 $[h,2h]$、右端用 $[2h,3h]$ 的割线，得
$$
       M(\beta+b_h,K_0,h)\le M(\beta,K_1,3h)+O(h^3).
$$
在右侧只使用[原上盖 (1)](../loading/plane.md#结论)中的未增加活动强度的正幂界，减小 $\rho$ 即得第一行结论。无需在变大的球上证明场的逆矩。

取 $h=\exp[-\exp(c_1 D^2/\log D)]$，$c_1$ 充分小，则 $b\le b_h$。用活动键和场的单调性，最后把 $c_1$ 缩成 $c$ 就得到 (1)。原模型与冻结上界沿用[两种真实模型的比较](../loading/plane.md#真实上盖及冻结)。

因此若给定 $N=3,4$ 的某个 $\beta$，有 $b_j\downarrow0$，$m_*(\beta+b_j)>0$ 且
$$
    \log\!\big(2+\log(1/m_*(\beta+b_j))\big)
          =o\!\left(\frac{\log^2(1/b_j)}{\log\log(1/b_j)}\right),
$$
则在原 $\beta$ 的任一严格被动减键已使活动平面自发磁化正。证明仍缺这种量级的右邻下界，不能只凭有序温度任意靠近直接使用。
